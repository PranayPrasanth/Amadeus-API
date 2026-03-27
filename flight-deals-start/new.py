from amadeus import Client, ResponseError

def get_iata_codes(cities):
    # Initialize the Amadeus client with your API credentials
    amadeus = Client(
        client_id='YOUR_API_KEY',
        client_secret='YOUR_API_SECRET'
    )

    iata_codes = {}
    for city in cities:
        try:
            # Make a GET request to the 'reference-data/locations' endpoint
            response = amadeus.reference_data.locations.get(
                keyword=city,
                subType='CITY'
            )
            # Store the response data
            if response.data:
                iata_codes[city] = response.data[0]['iataCode']
            else:
                iata_codes[city] = 'No IATA code found'
        except ResponseError as error:
            iata_codes[city] = f'Error: {error}'

    return iata_codes