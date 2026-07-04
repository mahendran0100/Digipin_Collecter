# Digipin Collecter

A QGIS plugin to generate and decode **DigiPin** codes from latitude/longitude — supporting both **single** and **bulk** operations.

## What is DigiPin?

DigiPin is India's digital geocoding system, used to represent precise geographic locations as short alphanumeric codes.

## Features

- 🔢 **Generate** a DigiPin from a given latitude and longitude
- 📍 **Decode** a DigiPin back into latitude and longitude
- 📄 **Single entry** mode for quick one-off conversions
- 📊 **Bulk mode** for processing multiple coordinates/DigiPins at once (via file input)

## Installation

1. Download or clone this repository
2. Copy the `Digipin_Collecter` folder into your QGIS plugins directory:
   - **Windows**: `C:\Users\<YourUsername>\AppData\Roaming\QGIS\QGIS3\profiles\default\python\plugins\`
   - **Linux**: `~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/`
   - **macOS**: `~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins/`
3. Restart QGIS
4. Enable the plugin via **Plugins → Manage and Install Plugins → Installed**

## Requirements

- QGIS 3.0 or later
- Python `pandas` library

## Usage

1. Open the plugin from the QGIS toolbar
2. Choose **Generate** (Lat/Long → DigiPin) or **Decode** (DigiPin → Lat/Long)
3. For bulk operations, load a file with multiple entries and export the results

## Author

**Mahendran** — [mahendran0100@gmail.com](mailto:mahendran0100@gmail.com)

## License

See [LICENSE](./LICENSE) for details.

## Issues

Found a bug or have a feature request? [Open an issue](https://github.com/mahendran0100/Digipin_Collecter/issues).
