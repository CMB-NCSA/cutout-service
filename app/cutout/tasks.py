from celery import shared_task
from dotmap import DotMap
import numpy as np
import pandas
import os
import math
from des_cutter import makeDESthumbslib
import json
import io
from .object_store import ObjectStore
from .models import Job, JobFile, JobMetric, FileMetric
from .models import update_job_state
from django.conf import settings
from celery.signals import task_failure
# from celery.signals import task_postrun
# from celery.signals import task_revoked
from .log import get_logger
logger = get_logger(__name__)

s3 = ObjectStore()


def create_job_file_objects(job_id):
    # logger.debug('Creating JobFile database records...')
    s3_basepath = os.path.join(settings.S3_BASE_DIR, f'''jobs/{job_id}''')
    paths = s3.list_directory(s3_basepath)
    for path in paths:
        file_size = s3.object_info(path).size
        if not JobFile.objects.filter(
            job=Job.objects.get(uuid__exact=job_id),
            path=path.replace(s3_basepath, '', 1),
        ):
            job = Job.objects.get(uuid__exact=job_id)
            JobFile.objects.create(
                job=job,
                path=path.replace(s3_basepath, '', 1),
                size=file_size,
            )
            # Record the job file metadata for metrics collection
            FileMetric.objects.create(
                size=file_size,
                owner=job.owner,
                file_type=FileMetric.FileType.JOB,
            )


def upload_job_files(job_id):
    # Upload all job output files
    s3_basepath = os.path.join(settings.S3_BASE_DIR, f'''jobs/{job_id}''')
    src_dir = os.path.join('/scratch', job_id)
    s3.store_folder(
        src_dir=src_dir,
        bucket_root_path=s3_basepath,
    )


def validate_cutout_size_from_table(df):
    '''Determine if the cutout size spec, if present, in the input DataFrame is valid.'''
    err_msg = ''
    try:
        # If cutout size is not specified in table, it is valid
        if 'XSIZE' not in df or 'YSIZE' not in df:
            return 'no size spec'
        if ('XSIZE' in df and 'YSIZE' not in df) or ('YSIZE' in df and 'XSIZE' not in df):
            return 'only one size spec'
        xsizes = df.XSIZE.values
        ysizes = df.YSIZE.values
        err_msg = 'Unequal number of cutout size values'
        assert len(xsizes) == len(ysizes)
        err_msg = 'Non-numeric value'
        assert np.issubdtype(xsizes.dtype, np.number)
        assert np.issubdtype(ysizes.dtype, np.number)
        for val in np.concatenate((xsizes, ysizes)):
            err_msg = 'NaN detected'
            assert not math.isnan(val)
            err_msg = 'Value must be greater than zero'
            assert val > 0
        err_msg = ''
    except Exception as err:
        logger.warning(f'Invalid cutout size specification: {err}, {err_msg}')
    return err_msg


def validate_config(config):
    '''Validate configuration. Return empty string if valid; return error message if not.'''
    try:
        assert config['input_csv']
    except Exception:
        return 'Coordinate table cannot be empty'
    try:
        df = pandas.read_csv(io.StringIO(config['input_csv']), comment='#', skipinitialspace=True)
        df.to_csv(index=False)
        logger.debug(df)
    except Exception as err:
        return f'Coordinate table parsing error: {err}'
    try:
        logger.debug(df.RA)
        logger.debug(df.DEC)
        assert len(df.RA.values)
        assert len(df.DEC.values)
    except Exception as err:
        return f'Coordinate table must have one or more RA and DEC values: {err}'
    try:
        assert len(df.RA.values) == len(df.DEC.values)
    except Exception as err:
        return f'Coordinate table must have the same number of RA and DEC values: {err}'
    try:
        for val in df.RA.values + df.DEC.values:
            assert isinstance(val, float)
            assert not math.isnan(val)
    except Exception as err:
        return f'Coordinate table RA and DEC values must be numeric values: {err}'
    for param in ['xsize', 'ysize']:
        if param in config:
            try:
                assert isinstance(config[param], int)
            except Exception:
                return f'{param} must be an integer'
            try:
                assert config[param] > 0
            except Exception:
                return f'{param} must be greater than zero'
    err_msg = validate_cutout_size_from_table(df)
    if err_msg and err_msg != 'no size spec':
        return f'Invalid cutout size specification in coordinate table: {err_msg}'
    # TODO: Complete the validation logic for other config parameters.
    return ''


def process_config(config):
    # Initialize config with des_cutter defaults
    processed_config = makeDESthumbslib.cmdline({'inputList': ''}).__dict__
    logger.debug(processed_config)
    # Override des_cutter options with input config
    for key, value in processed_config.items():
        if key in config:
            processed_config[key] = config[key]
        else:
            processed_config[key] = value
    # Preprocess the CSV text input from web form
    processed_config['input_csv'] = config['input_csv']
    if processed_config['input_csv']:
        df = pandas.read_csv(io.StringIO(processed_config['input_csv']), comment='#', skipinitialspace=True)
        processed_config['coords'] = df.to_csv(index=False)
    else:
        logger.warning('No input coordinates provided.')
        return processed_config
    logger.debug(processed_config)
    # If the cutout size parameters are provided per-coordinate in the CSV text,
    # validate the values and ignore the global values.
    err_msg = validate_cutout_size_from_table(df)
    if not err_msg or err_msg == 'no size spec':
        # Remove the size overrides
        processed_config.pop('xsize')
        processed_config.pop('ysize')
        # If the user also specified global values, ignore them.
        if 'xsize' in config or 'ysize' in config:
            logger.info('Ignoring global cutout size parameters because per-coordinate sizes are specified.')
    else:
        logger.info('Using global cutout size parameters.')
    err_msg = validate_config(processed_config)
    if err_msg:
        logger.error(f'Invalid config: {err_msg}')
    return processed_config, err_msg


@shared_task(name="Generate cutouts")
def generate_cutouts(job_id, config={}):

    outdir = f'/scratch/{job_id}'
    # Update config with service and user request customizations
    config.update({
        # NOT USER CUSTOMIZABLE: 'coadd': '',
        # NOT USER CUSTOMIZABLE: 'finalcut': '',
        # ALREADY SET: 'xsize': config.xsize,
        # ALREADY SET: 'ysize': config.ysize,
        'dbname': settings.CUTOUT_DATA_DB_PATH_DECA,
        # ALREADY SET: 'bands': config.bands,
        # NOT USER CUSTOMIZABLE: 'prefix': config.prefix,
        # ALREADY SET: 'tag': config.tag,
        # NOT USER CUSTOMIZABLE: 'date_start': '',
        # NOT USER CUSTOMIZABLE: 'date_end': '',
        # NOT USER CUSTOMIZABLE: 'colorset': config.colorset,
        # NOT USER CUSTOMIZABLE: 'np': config.np,
        'outdir': outdir,
        'loglevel': settings.CUTOUT_LOG_LEVEL,
        # NOT USER CUSTOMIZABLE: 'log_format': '',
        # NOT USER CUSTOMIZABLE: 'log_format_date': '',
        'logfile': os.path.join(outdir, 'cutout.log'),
    })

    # Make sure that outdir exists
    os.makedirs(config['outdir'], exist_ok=True)

    # Dump the input CSV table to a file
    csv_file_path = os.path.join(config['outdir'], 'inputList.csv')
    with open(csv_file_path, 'w') as csv_file:
        csv_file.write(config['input_csv'])
    config['inputList'] = csv_file_path

    # Print processed config
    logger.debug(f'''Processed config: {json.dumps(config, indent=2)}''')

    try:
        makeDESthumbslib.run(DotMap(config))
    except Exception as err:
        logger.error(err)
        raise

    # Upload all job files to the object store
    upload_job_files(job_id)
    # Update the known job files in the database
    create_job_file_objects(job_id)


@task_failure.connect()
def task_failed(task_id=None, exception=None, args=None, traceback=None, einfo=None, **kwargs):
    logger.error("from task_failed ==> task_id: " + str(task_id))
    logger.error("from task_failed ==> args: " + str(args))
    logger.error("from task_failed ==> exception: " + str(exception))
    logger.error("from task_failed ==> einfo: " + str(einfo))
    try:
        job_id = kwargs['kwargs']['job_id']
        job = Job.objects.get(uuid__exact=job_id)
        # Record the job metadata for metrics collection
        JobMetric.objects.create(
            status=Job.JobStatus.FAILURE,
            owner=job.owner,
            config=job.config,
        )
        if not job.error_info:
            err_msg = f"System Error: {str(einfo)}"
            update_job_state(job_id, Job.JobStatus.FAILURE, error_info=err_msg)
        else:
            logger.error("from task_failed ==> job.error_info: " + str(job.error_info))
    except KeyError:
        logger.info(f"From task_failed ==> KeyError: {kwargs['kwargs']}")
        pass
