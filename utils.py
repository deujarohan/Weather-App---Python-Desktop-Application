from functools import cache
import json
from constants import get_api_key, \
    GEOCODING_URL, WEATHER_API_URL, ICON_URL, CONFIG_PATH
import requests
import PIL.Image as Image
import io
import base64


@cache
def load_config():
    """Return the configuration from the JSON file at CONFIG_PATH.

    The configuration is loaded from the JSON file at CONFIG_PATH and
    returned as a dictionary.

    Returns
    -------
    dict
        The configuration dictionary.

    """
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)


def save_config(config):
    """Save the given configuration to the file at CONFIG_PATH.

    The given configuration is saved to the JSON file at
    CONFIG_PATH.

    Parameters
    ----------
    config : dict
        The configuration dictionary to save.

    """
    with open(CONFIG_PATH, "w") as f:
        json.dump(config, f, indent=4)


# cache the geocoding response to lower the API calls
__geocoding_response = dict()


def get_geocoding(city):
    """
    Return the geocoding response for the given city.

    The result is cached to lower the number of requests to the
    OpenWeatherMap API.

    Parameters
    ----------
    city : str
        The city name to query the geocoding API.

    Returns
    -------
    requests.Response
        The response object from the GET request to the OpenWeatherMap
        geocoding API.

    """
    if city in __geocoding_response:
        return __geocoding_response[city]

    api_key = get_api_key()
    url = f"{GEOCODING_URL}?q={city}&limit=1&appid={api_key}"

    response = requests.get(url)
    __geocoding_response[city] = response
    return response


def _get_weather_data(lat, lon):
    """
    Return the weather data for the given latitude and longitude.

    Parameters
    ----------
    lat : float
        The latitude of the location to query the weather API.
    lon : float
        The longitude of the location to query the weather API.

    Returns
    -------
    dict
        A dictionary containing the weather data for the given location.
        The keys are "city", "temp_c", "temp_f", "description", "humidity",
        "wind_speed", and "icon".

    """

    api_key = get_api_key()
    url = f"{WEATHER_API_URL}?lat={lat}&lon={lon}&appid={api_key}"
    response = requests.get(url)
    data = response.json()
    return {
        "city": data["name"],
        "temp_c": kelvin_to_celsius(data["main"]["temp"]),
        "temp_f": kelvin_to_fahrenheit(data["main"]["temp"]),
        "description": data["weather"][0]["description"],
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"],
        "icon": get_weather_icon(data["weather"][0]["icon"]),
    }


def get_weather_data(city):
    """
    Return the weather data for the given city name.

    Parameters
    ----------
    city : str
        The city name to query the weather API.

    Returns
    -------
    dict
        A dictionary containing the weather data for the given city.
        The keys are "city", "temp_c", "temp_f", "description", "humidity",
        "wind_speed", and "icon".

    Raises
    ------
    Exception
        If the city name is not found.

    """
    response = get_geocoding(city)
    data = response.json()
    if len(data) == 0:
        raise Exception(f"City not found: {city}")
    lat = data[0]["lat"]
    lon = data[0]["lon"]
    return _get_weather_data(lat, lon)


@cache
def get_weather_icon(icon_code):
    """Download and convert weather icon to base64 for embedding in GUI"""
    try:
        response = requests.get(ICON_URL.format(icon_code))
        response.raise_for_status()

        # Convert the image to base64
        image = Image.open(io.BytesIO(response.content))
        buffered = io.BytesIO()
        image.save(buffered, format="PNG")
        return base64.b64encode(buffered.getvalue())
    except Exception as e:
        print(f"Error getting weather icon: {e}")
        return None


def kelvin_to_celsius(kelvin):
    """Convert Kelvin to Celsius"""
    return kelvin - 273.15


def kelvin_to_fahrenheit(kelvin):
    """Convert Kelvin to Fahrenheit"""
    return (kelvin - 273.15) * 9 / 5 + 32
