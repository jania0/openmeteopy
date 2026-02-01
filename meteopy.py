import requests

from schema.forecast import ForecastSchema

class BaseClient:
    BASE_URL = "https://api.open-meteo.com/v1"

    def __init__(self, endpoint: str):
        self.endpoint = endpoint

    def _get(self, params: dict = None) -> list[dict]:
        url = self.BASE_URL + self.endpoint
        response = requests.get(url, params=params)
        
        data = response.json()

        if response.ok:
            return data
        
        raise Exception(data.get("message"))

class Forecast(BaseClient):
    """
    Open-Meteo Weather Forecast API Wrapper

    Intervals: "15m", "hourly", "daily".

    Discover supported fields: 
        - Forecast.fields()                             # all intervals, all categories
        - Forecast.fields("hourly")                     # hourly only, all categories
        - Forecast.fields("hourly", category="wind")    # hourly only, wind fields only

    Example fields:
        hourly: 
    """

    endpoint = "/forecast"

    def __init__(self):
        super().__init__(self.endpoint)

    @classmethod
    def categories(cls, interval: str) -> tuple[str,...]:
        """
        Return available weather variable categories for a forecast interval.

        Parameters:
        ---
        interval: 
            Forecast interval to query. One of:
            "15m", "hourly", or "daily".

        Returns:
        ---
        tuple[str, ...]
            Sorted category names supported by the given interval.

        Raises:
        ---
        ValueError
            If the interval is not supported.
        """

        interval_map = {
            "15m": ForecastSchema.MIN15,
            "hourly": ForecastSchema.HOURLY,
            "daily": ForecastSchema.DAILY
        }

        key = interval.strip().lower()

        if key not in interval_map:
            raise ValueError(f"Unknown interval {interval}. Choose one of {tuple(interval_map)}.")
    
        return tuple(sorted(interval_map[key]))
    
    @classmethod
    def fields(cls, interval: str | None = None, category: str | None = None ):

        interval_map = {
            "15m": ForecastSchema.MIN15,
            "hourly": ForecastSchema.HOURLY,
            "daily": ForecastSchema.DAILY
        }

        if interval is None:
            if category is not None:
                raise ValueError("category can only be used when interval is provided.")
    
            result = {}

            print(result)

        if interval:
            key = interval.strip().lower()
            if key not in interval_map:
                raise ValueError(f"Unknown interval {interval}. Choose one of {tuple(interval_map)}.")
            
            fields = interval_map[key]
        
            if category:
                category = category.strip().lower()
                if category not in fields:
                    raise ValueError(f"Unknown category {category}. Choose one of {tuple(fields)}.")

                return tuple(sorted(fields[category]))
            
        ...

    def get():
        ...

forecast = Forecast()
Forecast.fields()




    # need to do get
    # need to do geocoding, so you can pass in a city or you can pass in latitud, longitude
    # can save as pandas, csv, numpyarray, json, etc...

    # maybe look into the geocoding api
    # then we create the documentation and put it up on github, and we are done :-)
    # and don't forget to make custom errors, tests, and separate baseclient

    # maybe put me on openmeteo hehe
    # review this when done: https://www.pretzellogix.net/2021/12/08/step-2-write-a-low-level-rest-adapter/
    # review wikipedia, what does page oject do, what should a forecast object do?k
    # review openmeteopy

# meteopy = BaseClient()
# my_params = {
#     "latitude": 52.52,
#     "longitude": 13.41,
#     "hourly": "temperature_2m"
# }

# meteopy = Forecast().get()