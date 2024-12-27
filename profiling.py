import nltk
nltk.download('stopwords')
nltk.download('punkt')
from nltk.corpus import stopwords
from wordcloud import WordCloud
from pymongo import MongoClient
from collections import Counter
from spellchecker import SpellChecker
import string
import matplotlib.pyplot as plt

# Connect to MongoDB
client = MongoClient("mongodb+srv://tasneemsuboh:Mong01993@tasneemsuboh.l6oza.mongodb.net/?retryWrites=true&w=majority&appName=TasneemSuboh")
db = client["reddit_data"]
collection = db["posts"]

# Fetch the data from the MongoDB collection
data = list(collection.find({}, {"title": 1, "body": 1, "_id": 0}))

# Combine title and body of each post into one text field
textual_data = " ".join([f"{doc.get('title', '')} {doc.get('body', '')}" for doc in data])

# Remove punctuation and split into words
translator = str.maketrans('', '', string.punctuation)
cleaned_text = textual_data.translate(translator)
words = cleaned_text.split()

# Count word frequencies
word_counts = Counter(words)

# Get the 10 most common words
most_common_words = word_counts.most_common(10)
print("10 Most Frequent Words:")
for word, freq in most_common_words:
    print(f"{word}: {freq}")

# Generate a word cloud
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(textual_data)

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

# Load English stopwords
stop_words = set(stopwords.words('english'))

# Count stopwords in the text
stopword_counts = Counter([word.lower() for word in words if word.lower() in stop_words])

# Get the total number of stopwords and the 10 most frequent ones
total_stopwords = sum(stopword_counts.values())
most_common_stopwords = stopword_counts.most_common(10)

print(f"Total Stopwords: {total_stopwords}")
print("10 Most Frequent Stopwords:")
for word, freq in most_common_stopwords:
    print(f"{word}: {freq}")

# Initialize spell checker
spell = SpellChecker()

# Ignore non-alphabetic characters and filter out numbers and punctuation
filtered_words = [word for word in words if word.isalpha()]

# Identify misspelled words
misspelled_words = spell.unknown(filtered_words)

print("Potential Spelling Mistakes:")
print(list(misspelled_words))
