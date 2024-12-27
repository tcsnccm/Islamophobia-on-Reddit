import nltk
import re
from nltk.corpus import stopwords
from wordcloud import WordCloud
from pymongo import MongoClient
from collections import Counter
from spellchecker import SpellChecker
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import string
import matplotlib.pyplot as plt

# Download NLTK resources
nltk.download('stopwords')
nltk.download('punkt')
nltk.download('wordnet')

# Connect to MongoDB
client = MongoClient("mongodb+srv://tasneemsuboh:Mong01993@tasneemsuboh.l6oza.mongodb.net/?retryWrites=true&w=majority&appName=TasneemSuboh")
db = client["reddit_data"]
collection = db["posts"]

# Fetch the data from the MongoDB collection
data = list(collection.find({}, {"title": 1, "body": 1, "_id": 0}))

# Combine title and body of each post into one text field
textual_data = " ".join([f"{doc.get('title', '')} {doc.get('body', '')}" for doc in data])

# Tokenize the text (split into words)
words = word_tokenize(textual_data)

# Remove punctuation and numbers
words = [word.lower() for word in words if word.isalpha()]

# Remove stopwords
stop_words = set(stopwords.words('english'))
words = [word for word in words if word not in stop_words]

# Count word frequencies
word_counts = Counter(words)

# Get the 10 most common words
most_common_words = word_counts.most_common(10)
print("10 Most Frequent Words:")
for word, freq in most_common_words:
    print(f"{word}: {freq}")

# Unique word count before lemmatization
print(f"Unique Words Count (before lemmatization): {len(word_counts)}")

# Initialize the lemmatizer
lemmatizer = WordNetLemmatizer()

# Lemmatize the words
lemmatized_words = [lemmatizer.lemmatize(word) for word in words]

# Count lemmatized word frequencies
lemmatized_word_counts = Counter(lemmatized_words)

# Unique word count after lemmatization
print(f"Unique Words Count (after lemmatization): {len(lemmatized_word_counts)}")

# Generate a word cloud
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(" ".join(lemmatized_words))

# Display the word cloud
plt.figure(figsize=(10, 6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.savefig("word_cloud.png")  # Save as an image

# Extract words and frequencies for the chart
words, frequencies = zip(*most_common_words)

# Create a bar chart
plt.figure(figsize=(10, 6))
plt.bar(words, frequencies, color='skyblue')
plt.title('Top 10 Most Frequent Words')
plt.xlabel('Words')
plt.ylabel('Frequency')
plt.savefig("bar_chart.png")  # Save as an image

# Initialize spell checker
spell = SpellChecker()

# Identify misspelled words
misspelled_words = spell.unknown(words)

print("Potential Spelling Mistakes:")
print(list(misspelled_words))
