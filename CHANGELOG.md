# Changelog

All notable changes to this application will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project (mostly) adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

- `Added` for new features.
- `Changed` for changes in existing functionality.
- `Deprecated` for soon-to-be removed features.
- `Removed` for now removed features.
- `Fixed` for any bug fixes.
- `Security` in case of vulnerabilities.

## [0.3.2]

### Changed

- Updated the object storage URL to the Open Storage Network pod replacing the original.

## [0.3.1]

### Added

- Added webpage and footer text acknowledging NSF support.

## [0.3.0]

### Added

- Added new options to cutout form:
  - Users can select data releases Y6A2 or DR3.
  - "coadd" and "finalcut" images can be requested.

### Fixed

- Replaced initial, redundant cutout functions with direct des_cutter function calls to enhance modularity.

### Changed

- Using des_cutter v1.0.5 for cutout generation.
