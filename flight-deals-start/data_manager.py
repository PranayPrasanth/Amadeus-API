import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv
from flight_search import FlightSearch

#load environment variables from .env file
load_dotenv()
SHEET_GET_ENDPOINT = "https://api.sheety.co/48af28ff3499ca758bdbe50959fd840f/workout/sheet1"
SHEET_POST_ENDPOINT = "https://api.sheety.co/48af28ff3499ca758bdbe50959fd840f/workout/sheet1"
SHEETY_PUT_ENPOINT = "https://api.sheety.co/48af28ff3499ca758bdbe50959fd840f/workout/sheet1/[Object ID]"


class DataManager:
    def __init__(self):
        self._sheety_username = os.environ['SHEETY_USERNAME']
        self._sheety_password = os.environ['SHEETY_PASSWORD']
        self.destination_data = self.get_destination_data()
        self._authentication = (self._sheety_username, self._sheety_password)


    #This class is responsible for talking to the Google Sheet.

    def get_destination_data(self):

        response = requests.get(url=SHEET_GET_ENDPOINT)
        return response.json()


    def update_destination_codes(self):
        flight_search = FlightSearch()

        for city in self.destination_data:

            new_row = {
                'price': {
                    'iataCode': city['iataCode']
                }
            }

            response = requests.put(url=f"{SHEETY_PUT_ENPOINT}/{city['id']}", auth=
            (self._sheety_username, self._sheety_password), json=new_row)
            print(response.status_code)

