# Changelog

All notable changes to this project. Format: Keep a Changelog
(keepachangelog.com). Versioning: Semantic Versioning (semver.org).

## [Unreleased]

### Added

- Training notebook: YOLO26n at 320 x 320 pixels on a Camera Label dataset, with an export for the Coral Edge TPU.
- Overview graphic and usage steps in the README.
- Tests, `scripts/check.sh`, and CI.

### Changed

- The notebook's instructions and messages are shorter. The credits are in the last section.

### Fixed

- Step 4 stopped with `FileNotFoundError: results.png`. The pinned Ultralytics version writes `results.svg`.
