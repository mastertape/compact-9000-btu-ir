# Changelog

All notable changes to this project will be documented in this file.

This project follows a simple Keep a Changelog-style format.

## [Unreleased]

## [1.0.1] - 2026-12-16

### Fixed

- Restore the last climate setpoint in the configured Home Assistant display
  unit and convert it to native Celsius before building an IR command. This
  prevents an out-of-range temperature on Fahrenheit systems after restart,
  including when turning the unit off before setting a new temperature.
- Keep the default 24 °C setpoint when persisted temperature data is missing,
  non-finite or out of range.

### Added

- Regression tests for restored Fahrenheit and Celsius setpoints, invalid
  persisted values, and sending the first OFF command through a fake emitter.

## [1.0.0] - 2026-12-07

First stable release. No functional change compared to 0.2.6.

- Climate control with confirmed captures, the services `send_hex`,
  `send_state` and `send_max_cool`, and a UI-serializable config flow.
- Follows the current Home Assistant and HACS standards: `infrared`
  dependency, `connectivity`, complete Apache 2.0 license, native temperature
  attributes on Home Assistant 2026.11+, Hassfest, HACS validation and a pytest
  suite in CI.
- README no longer refers to v0.1.
- The manifest sets `categories` (`climate.heat_pumps_air_conditioning`) for the
  Home Assistant Marketplace.
- The HACS and Hassfest workflows also run daily.

## [0.2.6] - 2026-12-07

### Fixed

- The climate entity no longer uses the deprecated `_attr_target_temperature`
  and `_attr_temperature_unit`. On Home Assistant 2026.11 and newer it uses
  `native_target_temperature` and `native_temperature_unit`, which removes the
  deprecation warnings (the old names stop working in Home Assistant 2027.11).
  Older releases keep using the previous attributes.

### Added

- Test for the reported target temperature and `climate.set_temperature`.

## [0.2.5] - 2026-12-07

### Changed

- The manifest now follows the current Home Assistant and HACS standards:
  `infrared` is a hard dependency instead of an after-dependency, and the
  `connectivity` key is set to `infrared`.
- Removed the `infrared-protocols` requirement. Home Assistant ships and pins
  this library with its `infrared` integration, so the unpinned custom
  requirement could conflict with it.
- Replaced the truncated `LICENSE` text with the complete Apache 2.0 license so
  that GitHub and HACS can identify it.

### Added

- `pytest` setup with `pytest-homeassistant-custom-component`, a CI test
  workflow, and tests for the config flow, setup and unload.

## [0.2.4] - 2026-06-30

### Fixed

- Switched the config-flow transmitter field from `cv.entity_id` to Home
  Assistant's `EntitySelector` filtered to the `infrared` domain. This fixes the
  config-flow UI error `Unable to convert schema: <function entity_id ...>` on
  Home Assistant 2026.6.

## [0.2.3] - 2026-06-29

### Fixed

- Kept service and config-flow schemas UI-serializable by moving the custom
  `infrared.*` entity check out of the Voluptuous schema and into handler/form
  validation. This fixes Home Assistant's `Unable to convert schema:
  <function _infrared_entity_id ...>` error when opening service/action UI
  metadata.
- Added a clear service/form error when the selected transmitter entity is not
  an `infrared.*` entity.

### Documentation

- Explained the purpose of `tests/test_compact_9000_btu_ir.py` in the README.

## [0.2.2] - 2026-06-29

### Fixed

- Rebuilt the smiling Compact 9000 BTU picon from a clean source image so the
  checkerboard background is no longer baked into the PNG.
- Kept the picon small in the GitHub README heading instead of rendering it as a
  large standalone image.
- Updated the bundled entity picon and local HACS brand icon with real alpha
  transparency.

### Unchanged

- No runtime behavior changed.

## [0.2.1] - 2026-06-29

### Documentation

- Added the smiling Compact 9000 BTU picon to the GitHub README heading.
- Restored real transparency for the bundled picon PNG.

### Unchanged

- No runtime behavior changed.

## [0.2.0] - 2026-06-29

### Documentation

- Added XIAO IR Mate / ESPHome IR/RF proxy setup notes to the README.
- Clarified that the integration targets any compatible Home Assistant
  `infrared.*` emitter, while the XIAO IR Mate is the tested reference setup.
- Documented that the Seeed factory/demo firmware is not enough because Home
  Assistant must expose a real `infrared.*` transmitter entity.
- Added the current HACS publication status and custom-repository installation
  flow.
- Added a roadmap for improved climate control, HomeKit/Alexa/Google Home
  friendliness, Max Cool/Sleep follow-up work, and future IR receiver state
  synchronization.
- Added a beginner-friendly mission/setup overview and community capture guide.
- Moved the public roadmap into `docs/roadmap.md` and linked decoding guidance
  from the README.

### Changed

- Renamed the Home Assistant integration domain from `carlo_milano_ir` to
  `compact_9000_btu_ir`.
- Renamed the custom integration folder and service examples to
  `custom_components/compact_9000_btu_ir` and `compact_9000_btu_ir.*`.
- Removed the public README reference to the internal architecture reference
  project.

### Breaking

- Existing test installs using `carlo_milano_ir.*` services or YAML markers must
  remove the old custom integration/config entry and reinstall this repository
  as `compact_9000_btu_ir`.

## [0.1.1] - 2026-06-29

### Changed

- Renamed the public project and HACS display name to `Compact 9000 BTU IR`.
- Reworded README and compatibility text so Carlo Milano / PEARL remains the
  confirmed test device, while electriQ Compact, COMPACT-V2, Compact 9000 BTU
  white-label units, and `TROTEC_3550` protocol-compatible devices are visible
  as search and confirmation targets.
- Kept the original technical Home Assistant domain unchanged for compatibility
  with existing test installs. This was superseded in the 0.2.0 domain rename
  above.

## [0.1.0] - 2026-06-29

### Added

- Added the initial `carlo_milano_ir` Home Assistant custom integration.
- Added `send_hex` for validated 9-byte Compact 9000 BTU IR frames.
- Added `send_state` for captured power, mode, temperature, fan, swing, and
  timer fields.
- Added `send_max_cool` as a convenience action for Cool, 17 C, Fan High,
  Power On.
- Added a rudimentary assumed-state Climate entity for Home Assistant
  dashboards, automations, and HomeKit bridging.
- Added a bundled picon/entity picture, also shown in the GitHub README.
- Added a HACS brand icon under the integration's `brand` directory.
- Added Celsius 17-30 C and Fahrenheit 62-86 F state generation from captured
  frames.
- Added timer generation for the captured 0-24 hour range.
- Added decode helpers for 9-byte frames and raw timings as groundwork for
  future receiver-side state sync.
- Added HACS and Hassfest GitHub Actions workflows.
- Added compatibility and protocol research documentation for Carlo Milano,
  PEARL, electriQ Compact, Compact 9000 BTU, and `TROTEC_3550` search terms.
- Updated the public display name to `Compact 9000 BTU IR` for
  better HACS and GitHub discoverability.

### Notes

- The first implementation is based on Carlo Milano / PEARL captures and does
  not claim Trotec hardware origin. IRremoteESP8266's `TROTEC_3550` name is
  treated as a protocol compatibility cross-check and search term.
- The Climate entity is optimistic in this release. Receiver-side state sync,
  presets, sleep investigation, and panel-only special modes are deferred.
- Basic climate control has been confirmed working in Home Assistant and
  HomeKit on the tested Carlo Milano NX-7532-675 setup.
