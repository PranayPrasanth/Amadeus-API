import os
from dotenv import load_dotenv
import requests
import json

from dotenv import load_dotenv



load_dotenv()
FLIGHT_OFFERS_API = "https://test.api.amadeus.com/v2/shopping/flight-offers"
TOKEN_REQ_API = "https://test.api.amadeus.com/v1/security/oauth2/token"
AMADEUS_GET_API = "https://test.api.amadeus.com/v1/reference-data/locations"


class FlightSearch:
    def __init__(self):
        self._api_key = os.environ['AMADEUS_API_KEY']
        self._api_secret = os.environ['AMADEUS_API_SECRET']
        self._token = self._get_new_token()

    def get_destination_code(self, city_name):
        headers = {
            'Authorization': f'Bearer {self._token}'
        }
        params = {
            'keyword': city_name,
            'subType': 'CITY'
        }
        response = requests.get(url=AMADEUS_GET_API, headers=headers, params=params)
        response.raise_for_status()
        data = response.json().get('data', [])
        if data:
            code = data[0]['iataCode']
        else:
            code = ""
        return code

    def _get_new_token(self):
        header = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        body = {
            'grant_type': 'client_credentials',
            'client_id': self._api_key,
            'client_secret': self._api_secret
        }
        response = requests.post(url=TOKEN_REQ_API, headers=header, data=body)
        return response.json()['access_token']

    def check_flights(self, origin_city_code, destination_city_code, from_time, to_time):
        headers = {"Authorization": f"Bearer {self._token}"}
        query = {
            "originLocationCode": origin_city_code,
            "destinationLocationCode": destination_city_code,
            "departureDate": from_time.strftime("%Y-%m-%d"),
            "returnDate": to_time.strftime("%Y-%m-%d"),
            "adults": 1,
            "nonStop": "true",
            "currencyCode": "GBP",
            "max": "10",
        }

        response = requests.get(
            url=FLIGHT_OFFERS_API,
            headers=headers,
            params=query,
        )

        if response.status_code != 200:
            print(f"check_flights() response code: {response.status_code}")
            print("There was a problem with the flight search.\n"
                  "For details on status codes, check the API documentation:\n"
                  "https://developers.amadeus.com/self-service/category/flights/api-doc/flight-offers-search/api"
                  "-reference")
            print("Response body:", response.text)
            return None

        return response.json()
