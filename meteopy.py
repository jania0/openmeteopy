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
        Return available weather variable categories for a given forecast interval.

        Parameters
        ----------
        interval : str
            Forecast interval to query. One of:
            "15m", "hourly", or "daily".

        Returns
        --------
        tuple[str, ...]
            Sorted category names supported by the given interval.

        Raises
        -------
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
    def fields(cls, interval: str, category: str | None = None ):
        """
        Return available weather variables (fields) for a given forecast interval.

        If no category is specified, all fields across all categories for
        the interval are returned as a single sorted tupole. If a category
        is provided, only the fields belonging to that category are returned.

        Parameters
        ----------
        interval : str
            Forecast interval to query. One of:
            "15m", "hourly", or "daily".

        category : str | None, optional
            Forecast category name. If none, fields
            from all categories are returned.

        Returns
        -------
        tuple[str, ...]
            Sorted forecast field names supported by the given interval.

        Raises
        -------
        ValueError
            If the interval is not supported, or if a category is 
            provided but not valid for the given interval.
        """

        interval_map = {
            "15m": ForecastSchema.MIN15,
            "hourly": ForecastSchema.HOURLY,
            "daily": ForecastSchema.DAILY
        }

        key = interval.strip().lower()

        if key not in interval_map:
            raise ValueError(f"Unknown interval {interval}. Choose one of {tuple(interval_map)}.")
       
       # category not specified
        if not category:
            return(tuple(sorted(
                field for values in interval_map[key].values() for field in values
            )))

        # category specified
        category = category.strip().lower()
        
        if category not in tuple(interval_map[key]):
            raise ValueError(f"Unknown category {category}. Choose one of {cls.categories(key)}.")

        return(tuple(sorted(
            field for field in interval_map[key][category]
        )))

    def get():
        ...

forecast = Forecast()
Forecast.fields("15m", "sun")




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
    # write the tests
    # maybe write for the other tools too

# meteopy = BaseClient()
# my_params = {
#     "latitude": 52.52,
#     "longitude": 13.41,
#     "hourly": "temperature_2m"
# }

# meteopy = Forecast().get()