import dlt
from dlt.sources.helpers import requests
from dlt.sources.helpers.rest_client import RESTClient

@dlt.source
def jsonplaceholder_data():
    client = RESTClient(base_url="https://jsonplaceholder.typicode.com")

    @dlt.resource
    def jsonplaceholder_users():
        response = client.get("/users")
        yield response.json()

    @dlt.resource
    def jsonplaceholder_posts():
        response = client.get("/posts")
        yield response.json()

    return (jsonplaceholder_users, jsonplaceholder_posts ) # Resources

pipeline = dlt.pipeline(
    pipeline_name="jsonplaceholder_api",
    destination="postgres", # Gets destination information from .dlt/secrets.toml
    dataset_name="public" # Schema name 
)

load_info = pipeline.run(jsonplaceholder_data) 
print(load_info)