from pymongo import MongoClient
# Requires the PyMongo package.
# https://api.mongodb.com/python/current
client = MongoClient('mongodb://localhost:27017/')
filter={}
project={}
result = client['tiffe']['books'].find(
  filter=filter,
  projection=project
)
