# Weather App - Python Desktop Application

## Overview

A desktop application that shows current weather, date, and time for a chosen city. Key features:

- Live weather updates with temperature in Celsius and Fahrenheit
- Weather condition display with icons
- Real-time clock and date
- Countdown timer for next update
- Option to change city and update interval

## System Requirements

- Python 3.6+
- Required Python packages:
  - FreeSimpleGUI – a free fork of PySimpleGUI (identical API, no trial period)
  - requests – for fetching weather data from the API
  - Pillow (PIL) – for handling weather icons

## Installation

0. Create a virtual environment (Optional)

```sh
cd C0957767_ASSIGNMENT 2
python -m venv venv
source venv/Scripts/activate
```

1. Install required packages:

```sh
pip install -r requirements.txt # install required dependencies
```

3. Run the application:

```
python main.py
```

If you want to deactivate the virtual environment, just type the command `deactivate`.

## Features

- **Real-time Weather Data**: Displays current temperature, weather conditions, humidity, and wind speed.
- **Automatic Updates**: Refreshes weather data at configured intervals with visible countdown.
- **Customizable**: Choose your city and update frequency through the Settings menu.
- **Draggable UI**: The window can be positioned anywhere on screen by dragging.
- **Minimize to Taskbar**: The app can be minimized to your system taskbar.

## Configuration

The app uses a config.json file to store:

- `city`: The city name to fetch weather for
- `update_interval`: Time in minutes between automatic weather updates

You can modify these settings through the application's Settings button or by directly editing the config.json file.

## Project Checklist

- [x] Configuration system using JSON
- [x] Weather API integration
- [x] Temperature display in both °C and °F
- [x] Weather condition icon
- [x] Real-time clock and date
- [x] Update timer with countdown
- [x] Settings menu for customization
- [x] Draggable window interface
- [x] Taskbar minimization support
- [x] Error handling for API requests

## Troubleshooting

- If the app fails to compile/run, install required dependencies stated above.
- If the app fails to fetch weather data, check your internet connection
- Verify that your API key is valid and correctly entered
- Make sure the city name is spelled correctly

## Credits

- Weather data provided by OpenWeatherMap API
- Built with FreeSimpleGUI (a fork of `PySimpleGUI`) framework
