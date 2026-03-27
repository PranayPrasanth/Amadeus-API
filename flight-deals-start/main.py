# This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the
# program requirements.
from pprint import pprint
from datetime import datetime, timedelta
import time

import flight_data
from data_manager import DataManager
from flight_search import FlightSearch
from flight_data import find_cheapest_flight
from twilio.rest import Client
import os

ORIGIN_CITY_IATA = "LON"
account_sid = os.environ["TWILIO_SID"]
auth_token = os.environ["TWILIO_AUTH_TOKEN"]
from_number = os.environ["TWILIO_FROM_NUMBER"]
to_number = os.environ["TWILIO_TO_NUMBER"]

data_manager = DataManager()
flight_search = FlightSearch()

sheet_data = data_manager.destination_data
print(sheet_data)
#
# if sheet_data[0]['iataCode'] == "":
#
#     for row in sheet_data:
#         row['iataCode'] = flight_search.get_destination_code(row['city'])
#
#     data_manager.destination_data = sheet_data
#
# data_manager.update_destination_codes()
#
# tomorrow = datetime.now() + timedelta(days=1)
# six_month_from_today = datetime.now() + timedelta(days=(6 * 30))
#
# for destination in sheet_data:
#     # print(f"Getting flights for {destination['city']}...")
#     flights = flight_search.check_flights(
#         ORIGIN_CITY_IATA,
#         destination["iataCode"],
#         from_time=tomorrow,
#         to_time=six_month_from_today
#     )
#
#     cheapest_flight = find_cheapest_flight(flights)
#     print(f"{destination['city']}: £{cheapest_flight.price}")
#     # Slowing down requests to avoid rate limit
#     time.sleep(2)
#
#     if cheapest_flight.price != "N/A" and cheapest_flight.price < destination["price"]:
#         print(f"Lower price flight found to {destination['city']}!")
#
#         client = Client(account_sid, auth_token)
#
#         message = client.messages.create(
#             body=f"Low price alert! Only £{cheapest_flight.price} to fly "
#                  f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "
#                  f"on {cheapest_flight.out_date} until {cheapest_flight.return_date}.",
#             from_=from_number,
#             to=to_number)
#         print(message.body)
