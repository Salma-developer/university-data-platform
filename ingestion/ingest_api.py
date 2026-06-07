import requests
from minio import Minio
import json

# connexion MinIO
client = Minio(
    "localhost:9000",
    access_key="admin",
    secret_key="minio123",
    secure=False
)

bucket = "raw-data"

if not client.bucket_exists(bucket):
    client.make_bucket(bucket)

# appel API OpenAlex
url = "https://api.openalex.org/works?per-page=5"

response = requests.get(url)
data = response.json()

# sauvegarder localement
with open("openalex.json", "w") as f:
    json.dump(data, f)

# envoyer vers MinIO
client.fput_object(
    bucket,
    "openalex/openalex.json",
    "openalex.json"
)

print(" Données OpenAlex ingérées dans MinIO")
