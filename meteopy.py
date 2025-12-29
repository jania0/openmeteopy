import requests

class BaseClient:
    BASE_URL = "https://api.open-meteo.com/v1"

    def __init__(self, endpoint: str):
        endpoint = endpoint

    def _get(self, params: dict = None) -> list[dict]:
        url = self.BASE_URL + self.endpoint
        response = requests.get(url, params=params)
        
        data = response.json()

        if response.ok:
            return data
        
        raise Exception(data.get("message"))

class Forecast(BaseClient):
    endpoint = "/forecast"

    def get():
        ...
    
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

    # do this too :-)
    @classmethod
    def get_options():
        ... # TODO 

meteopy = BaseClient()
my_params = {
    "latitude": 52.52,
    "longitude": 13.41,
    "hourly": "temperature_2m"
}