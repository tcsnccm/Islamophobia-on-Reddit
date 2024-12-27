from pymongo import MongoClient
from collections import Counter
import nltk
from nltk.corpus import stopwords
import string
import matplotlib.pyplot as plt
from wordcloud import WordCloud
nltk.download('stopwords')

# Connect to MongoDB
client = MongoClient("your_mongo_uri")
db = client["reddit_data"]
collection = db["posts"]

# Fetch the data from the MongoDB collection
data = list(collection.find({}, {"title": 1, "body": 1, "_id": 0}))

# Combine title and body of each post into one text field
textual_data = " ".join([f"{doc.get('title', '')} {doc.get('body', '')}" for doc in data]
