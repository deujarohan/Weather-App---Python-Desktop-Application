import utils

__API_KEY = None
ICON_URL = "https://openweathermap.org/img/wn/{}@2x.png"
GEOCODING_URL = "http://api.openweathermap.org/geo/1.0/direct"
WEATHER_API_URL = "https://api.openweathermap.org/data/2.5/weather"
CONFIG_PATH = "config.json"


def get_api_key():
    """
    Returns the OpenWeatherMap API key from the configuration file.
    If the key has not been previously read from the configuration file,
    it is read and stored in a private variable.
    The key is then returned from the private variable in subsequent
    calls to this function.

    Returns:
        str: The OpenWeatherMap API key
    """
    global __API_KEY
    if __API_KEY is None:
        config = utils.load_config()
        api_key = config["application"]["api_key"]
        __API_KEY = api_key
        return __API_KEY

    return __API_KEY
