from dotenv import load_dotenv
import os
import dlt
from dlt.sources.helpers import requests
from dlt.sources.helpers.rest_client import RESTClient # More updated compared to rest_api_source
from dlt.sources.helpers.rest_client.auth import APIKeyAuth



@dlt.resource # Decorator
def freecurrencyapi_currencies():
    load_dotenv()
    auth = APIKeyAuth(name="apikey", api_key=os.getenv("API_KEY"), location="query")
    client = RESTClient(base_url="https://api.freecurrencyapi.com/v1/", auth=auth)
    response = client.get("/currencies")
    for currency_code, currency_data in response.json()["data"].items():
        yield currency_data # Yield is a special return way, yield doesn't stop at first record


pipeline = dlt.pipeline(
    pipeline_name="freecurrency_api",
    destination="postgres", # Gets destination information from .dlt/secrets.toml
    dataset_name="public" # Schema name 
)

load_info = pipeline.run(freecurrencyapi_currencies) 
print(load_info)