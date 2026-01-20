import FreeSimpleGUI as sg
from utils import save_config, load_config, get_weather_data
import datetime
import time
import threading
from constants import CONFIG_PATH

'''
Student Name: Rohan Deuja
Student Id: C0957767
'''


# global variables
last_update_time = 0
next_update_in = 0

def create_settings_window(config):
    """Create settings window for changing city and update interval"""
    layout = [
        [sg.Text("City Name:", font=("Arial Bold", 12)), sg.Input(config["weather"]["city"], key="-CITY-", size=(20,1))],
        [sg.Text("Update Interval (minutes):", font=("Arial Bold", 12))],
        [sg.Slider(range=(1, 60),
                   default_value=config["weather"]["update_interval"],
                   orientation="h",
                   size=(30, 15),
                   key="-INTERVAL-",
                   tooltip="Slide to change update interval")],
        [sg.Button("Save", button_color=("white", "#007ACC")), sg.Button("Cancel", button_color=("white", "#555555"))]
    ]

    window = sg.Window("Weather App Settings", layout, modal=True, resizable=True, element_justification="center")
    event, values = window.read()
    window.close()

    if event == "Save":
        old_config = load_config()
        old_config["weather"]["city"] = values["-CITY-"]
        old_config["weather"]["update_interval"] = int(values["-INTERVAL-"])
        print(f"config updated to {CONFIG_PATH}...")
        save_config(old_config)
        return old_config
    return config


def create_main_window():
    """Create the main window layout"""
    sg.theme("DarkBlue3")  # Modern dark theme

    layout = [
        [sg.Text("", font=("Arial Bold", 20), key="-CITY-", justification="center")],
        [sg.Image(key="-ICON-", size=(120, 120)),
         sg.Text("", size=(30, 2), font=("Arial Italic", 14), key="-DESCRIPTION-", justification="center")],
        [sg.Text("", font=("Arial Bold", 50), key="-TEMP-C-"),
         sg.Text("", font=("Arial", 24), key="-TEMP-F-")],
        [sg.Text("Humidity:", font=("Arial Bold", 12)), sg.Text("", size=(15,1), key="-HUMIDITY-")],
        [sg.Text("Wind:", font=("Arial Bold", 12)), sg.Text("", size=(15,1), key="-WIND-")],
        [sg.Text("", font=("Arial Bold", 22), key="-CLOCK-", justification="center")],
        [sg.Text("", size=(30,1), font=("Arial", 14), key="-DATE-", justification="center")],
        [sg.Text("Next update in:", font=("Arial Bold", 12)), sg.Text("", size=(10,1), key="-COUNTDOWN-")],
        [sg.Button("Settings", button_color=("white","#007ACC")),
         sg.Button("Refresh", button_color=("white","#00AA00")),
         sg.Button("Exit", button_color=("white","#CC0000"))],
        [sg.HorizontalSeparator()],
        [sg.Text("Author:", font=("Arial", 10)), sg.Text(load_config()["application"]["author"], font=("Arial", 10), key="-AUTHOR-"),
         sg.Text("Version:", font=("Arial", 10)), sg.Text(load_config()["application"]["version"], font=("Arial", 10), key="-VERSION-")]
    ]

    return sg.Window(
        load_config()["application"]["name"],
        layout,
        finalize=True,
        alpha_channel=0.98,
        grab_anywhere=True,
        resizable=True,
        element_justification="center"
    )


def update_weather_display(window, formatted_data):
    """Update the weather information in the GUI"""
    window['-CITY-'].update(f"Weather in {formatted_data['city']}")
    window['-TEMP-C-'].update(f"{formatted_data['temp_c']:.2f}°C")
    window['-TEMP-F-'].update(f"{formatted_data['temp_f']:.2f}°F")
    window['-DESCRIPTION-'].update(formatted_data['description'])
    window['-HUMIDITY-'].update(formatted_data['humidity'])
    window['-WIND-'].update(formatted_data['wind_speed'])

    # Update weather icon if available
    if formatted_data['icon']:
        window['-ICON-'].update(data=formatted_data['icon'])


def update_clock_display(window):
    """Update the clock and date display"""
    now = datetime.datetime.now()
    window['-CLOCK-'].update(now.strftime("%H:%M:%S"))
    window['-DATE-'].update(now.strftime("%A, %d %B %Y"))


def update_countdown(window, config):
    """Update the countdown timer for next weather update"""
    global next_update_in
    global last_update_time

    if last_update_time > 0:
        elapsed = time.time() - last_update_time
        interval_seconds = config['weather']['update_interval'] * 60
        next_update_in = max(0, interval_seconds - elapsed)
        minutes = int(next_update_in // 60)
        seconds = int(next_update_in % 60)
        window['-COUNTDOWN-'].update(f"{minutes:02d}:{seconds:02d}")


def fetch_weather(window, city):
    global last_update_time
    try:
        last_update_time = time.time()
        weather_data = get_weather_data(city)
        update_weather_display(window, weather_data)
    except Exception as e:
        print(f"Error fetching weather data: {e}")


def main_app():
    """Main application function"""
    global next_update_in
    global last_update_time

    # Load configuration
    config = load_config()
    weather_info = config['weather']

    # Create the main window
    window = create_main_window()

    # Initial weather fetch
    fetch_weather(window, weather_info['city'])

    # Background thread for timer updates
    keep_running = True

    def timer_thread():
        while keep_running:
            try:
                time.sleep(0.2)
                window.write_event_value('-TICK-', None)
            except Exception as e:
                print(f"Error in timer thread: {e}")
                break

    threading.Thread(target=timer_thread, daemon=True).start()

    # Main event loop
    while True:
        event, _ = window.read(timeout=100)

        if event in (sg.WIN_CLOSED, 'Exit'):
            keep_running = False
            break

        elif event == 'Settings':
            config = create_settings_window(config)
            fetch_weather(window, config['weather']['city'])

        elif event == 'Refresh':
            fetch_weather(window, config['weather']['city'])

        elif event == '-TICK-':
            update_clock_display(window)
            update_countdown(window, config)
            if next_update_in <= 0 and last_update_time > 0:
                fetch_weather(window, config['weather']['city'])

    window.close()