This folder holds data files required for local development or disposable files generated during testing.

The metadata database files are

```
./db/duckdb/a0ea5cb06b0ea74d0a56eac5f3efaed6/desdecade_lite_metadata.duckdb
./db/duckdb/des_metadata.duckdb
```

For the initial coordinate list

```csv
RA,DEC,XSIZE,YSIZE
49.9208333333, -19.4166666667, 3.3, 3.3
```

the following data files are required in order to generate "coadd" and "finalcut" cutouts for Y6A2 and DR3 data releases:

```
./files/des_archive/multiepoch/Y6A1/r4931/DES0318-1915/p02/coadd/DES0318-1915_r4931p02_g.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0318-1915/p02/coadd/DES0318-1915_r4931p02_z.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0318-1915/p02/coadd/DES0318-1915_r4931p02_r.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0318-1915/p02/coadd/DES0318-1915_r4931p02_Y.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0318-1915/p02/coadd/DES0318-1915_r4931p02_i.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0247-2958/p01/coadd/DES0247-2958_r4931p01_g.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0247-2958/p01/coadd/DES0247-2958_r4931p01_i.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0247-2958/p01/coadd/DES0247-2958_r4931p01_r.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0247-2958/p01/coadd/DES0247-2958_r4931p01_Y.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0247-2958/p01/coadd/DES0247-2958_r4931p01_z.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0337-2623/p01/coadd/DES0337-2623_r4931p01_g.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0337-2623/p01/coadd/DES0337-2623_r4931p01_r.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0337-2623/p01/coadd/DES0337-2623_r4931p01_i.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0337-2623/p01/coadd/DES0337-2623_r4931p01_z.fits.fz
./files/des_archive/multiepoch/Y6A1/r4931/DES0337-2623/p01/coadd/DES0337-2623_r4931p01_Y.fits.fz
./files/des_archive/finalcut/Y6A1/20181114-r4056/D00794196/p01/red/immask/D00794196_r_c34_r4056p01_immasked.fits.fz
./files/des_archive/finalcut/Y6A1/20181114-r4056/D00794195/p01/red/immask/D00794195_i_c34_r4056p01_immasked.fits.fz
./files/des_archive/finalcut/Y6A1/20181114-r4056/D00794197/p01/red/immask/D00794197_g_c34_r4056p01_immasked.fits.fz
./files/des_archive/finalcut/Y6A1/20180914-r4055/D00773857/p01/red/immask/D00773857_z_c34_r4055p01_immasked.fits.fz
./files/des_archive/finalcut/Y6A1/r4474/20151114/D00493264/p01/red/immask/D00493264_g_c52_r4474p01_immasked.fits.fz
./files/des_archive/finalcut/Y6A1/r4474/20151114/D00493263/p01/red/immask/D00493263_r_c52_r4474p01_immasked.fits.fz
./files/des_archive/finalcut/Y6A1/r4474/20151114/D00493262/p01/red/immask/D00493262_i_c52_r4474p01_immasked.fits.fz
./files/des_archive/finalcut/Y6A1/r4474/20151122/D00496161/p01/red/immask/D00496161_Y_c52_r4474p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3631/20170103/D00606317/p01/red/immask/D00606317_z_c42_r3631p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3631/20170103/D00606314/p01/red/immask/D00606314_Y_c42_r3631p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3631/20170129/D00614438/p01/red/immask/D00614438_g_c03_r3631p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3631/20170129/D00614437/p01/red/immask/D00614437_r_c03_r3631p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3631/20170129/D00614436/p01/red/immask/D00614436_i_c03_r3631p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3631/20170109/D00608198/p01/red/immask/D00608198_Y_c03_r3631p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3631/20170205/D00617125/p01/red/immask/D00617125_z_c03_r3631p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3567/20141221/D00390172/p02/red/immask/D00390172_r_c43_r3567p02_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3567/20141219/D00389543/p02/red/immask/D00389543_r_c20_r3567p02_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3567/20141223/D00390958/p01/red/immask/D00390958_g_c62_r3567p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3567/20141215/D00388223/p02/red/immask/D00388223_g_c43_r3567p02_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3567/20141215/D00388226/p02/red/immask/D00388226_i_c20_r3567p02_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3567/20141215/D00388224/p02/red/immask/D00388224_r_c62_r3567p02_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3567/20141214/D00387841/p01/red/immask/D00387841_z_c62_r3567p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3517/20171122/D00698896/p01/red/immask/D00698896_r_c15_r3517p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3517/20171122/D00698897/p01/red/immask/D00698897_i_c15_r3517p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3517/20171122/D00698898/p01/red/immask/D00698898_g_c15_r3517p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3625/20160925/D00577426/p01/red/immask/D00577426_g_c34_r3625p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3539/20141027/D00372243/p03/red/immask/D00372243_i_c62_r3539p03_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3539/20141103/D00375088/p01/red/immask/D00375088_g_c20_r3539p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3539/20141103/D00375084/p01/red/immask/D00375084_i_c43_r3539p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3539/20141103/D00375075/p01/red/immask/D00375075_Y_c62_r3539p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3525/20151220/D00504521/p01/red/immask/D00504521_z_c34_r3525p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3525/20151220/D00504522/p01/red/immask/D00504522_Y_c34_r3525p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3626/20161121/D00595113/p01/red/immask/D00595113_g_c42_r3626p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3626/20161121/D00595112/p01/red/immask/D00595112_i_c42_r3626p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3626/20161121/D00595111/p01/red/immask/D00595111_r_c42_r3626p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3547/20141210/D00386362/p01/red/immask/D00386362_z_c20_r3547p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3547/20141210/D00386375/p01/red/immask/D00386375_Y_c20_r3547p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3679/20140112/D00273714/p01/red/immask/D00273714_Y_c43_r3679p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3679/20140112/D00273713/p01/red/immask/D00273713_z_c43_r3679p01_immasked.fits.fz
./files/des_archive/finalcut/Y5A1/r3518/20171205/D00702095/p01/red/immask/D00702095_z_c15_r3518p01_immasked.fits.fz
./files/deca_archive/DEC/finalcut/Y5A1_taiga/20160115-r5898/D00511763/p01/red/immask/D00511763_i_c34_r5898p01_immasked.fits.fz
./files/deca_archive/DEC/finalcut/Y5A1_taiga/20151114-r5903/D00493262/p01/red/immask/D00493262_i_c52_r5903p01_immasked.fits.fz
```

An example bash script to download these files from an SSH endpoint `spt3g01` might look like:

```bash
#!/bin/bash
files=(
    /deca_archive/DEC/finalcut/Y5A1_taiga/20151114-r5903/D00493262/p01/red/immask/D00493262_i_c52_r5903p01_immasked.fits.fz
    /des_archive/finalcut/Y5A1/r3518/20171205/D00702095/p01/red/immask/D00702095_z_c15_r3518p01_immasked.fits.fz
    # ...
)
localbase="/path/to/git/clone/cutout_service/data/files"
for filepath in "${files[@]}"
do
    echo "$filepath"
    mkdir -p ${localbase}$(dirname ${filepath})
    rsync -va spt3g01:$filepath ${localbase}${filepath}

done
```
