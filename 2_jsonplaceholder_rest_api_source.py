import dlt 
from dlt.sources.rest_api import rest_api_source #source of type REST API

# Configuration of API source
source = rest_api_source({
    "client": {
        "base_url":"https://jsonplaceholder.typicode.com"
    },
    "resources": [
        "posts",
        "users"
    ]       
})

pipeline = dlt.pipeline(
    pipeline_name="jsonplaceholder_api",
    destination="postgres", # Gets destination information from .dlt/secrets.toml
    dataset_name="public" # Schema name 
)

pipeline.run(source)