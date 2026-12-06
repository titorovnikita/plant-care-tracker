# Plant Care Tracker (`plant-care-tracker`)

![Python](https://img.shields.io/badge/python-3.8%2B-blue?logo=python&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://github.com/titorovnikita/plant-care-tracker/blob/main/LICENSE)
[![GitHub issues](https://img.shields.io/github/issues/titorovnikita/plant-care-tracker)](https://github.com/titorovnikita/plant-care-tracker/issues)
![CLI Tool](https://img.shields.io/badge/interface-CLI-orange)

A lightweight, zero-dependency Python CLI tool to track indoor plants, propagation setups (water or substrate), watering schedules, and grow-light cycles directly from the terminal.

## Features

- **Multi-Medium Support:** Track plants growing in standard soil/substrate as well as water-rooting vessels and corm propagations.
- **Smart Watering & Refresh Alerts:** Automatically calculates due dates for watering or changing propagation water based on custom day intervals.
- **Lighting & Environment Notes:** Store LED grow-light schedules and placement details per plant.
- **JSON Storage:** Persists all plant records locally in a clean, human-readable `plants.json` file.

## Quick Start

### Requirements
- Python 3.8 or higher (uses only the Python Standard Library).

### Usage

**Add a new plant or propagation:**
```bash
python tracker.py add "Monstera Cutting" --medium water --interval 4 --light "LED Grow Strip 12h"
