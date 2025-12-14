import dlt 
from dlt.sources.rest_api import rest_api_source #source of type REST API

def lower_case(record):
    record["email"] = record["email"].lower()
    return record

# Configuration of API source
source = rest_api_source({
    "client": {
        "base_url":"https://jsonplaceholder.typicode.com"
    },
    "resources": [
        "posts",
        {
            "name": "users",
            "processing_steps": [
                {"map" : lower_case}, # For each record apply lower case on email column
                {"filter": lambda x: x["id"] % 2 != 0} # Only return records with odd IDs
            ]
         }
    ]       
})

pipeline = dlt.pipeline(
    pipeline_name="jsonplaceholder_api",
    destination="postgres", # Gets destination information from .dlt/secrets.toml
    dataset_name="public" # Schema name 
)

pipeline.run(source, write_disposition="replace") #disposition available strategies: append, replace, merge