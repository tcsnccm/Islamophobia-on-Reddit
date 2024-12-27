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
import re

# Connect to MongoDB
client = MongoClient("mongodb+srv://tasneemsuboh:Mong01993@tasneemsuboh.l6oza.mongodb.net/?retryWrites=true&w=majority&appName=TasneemSuboh")
db = client["reddit_data"]
collection = db["posts"]

# Fetch the data from the MongoDB collection
data = list(collection.find({}, {"title": 1, "body": 1, "_id": 0}))

# Combine title and body of each post into one text field
textual_data = " ".join([f"{doc.get('title', '')} {doc.get('body', '')}" for doc in data])

# Remove punctuation and apply additional regex-based cleaning (removing URLs, numbers, etc.)
translator = str.maketrans('', '', string.punctuation)
cleaned_text = textual_data.translate(translator)
cleaned_text = re.sub(r'http\S+', '', cleaned_text)  # Remove URLs
cleaned_text = re.sub(r'\d+', '', cleaned_text)  # Remove numbers
cleaned_text = re.sub(r'\s+', ' ', cleaned_text)  # Remove extra whitespaces

# Split words and process
words = cleaned_text.split()

# Normalize to lowercase for consistency
words = [word.lower() for word in words]

# Count word frequencies
word_counts = Counter(words)

# Get the 10 most common words
most_common_words = word_counts.most_common(10)
print("10 Most Frequent Words:")
for word, freq in most_common_words:
    print(f"{word}: {freq}")

# Generate a word cloud
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(cleaned_text)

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

# Load English stopwords and expand the list
stop_words = set(stopwords.words('english'))
additional_stopwords = {'u', 'ur', 'lol', 'omg', 'btw', 'idk', 'im', 'dont', 'gotta', 'gonna', 'wanna'}  # Add more based on your analysis
stop_words.update(additional_stopwords)

# Count stopwords in the text
stopword_counts = Counter([word for word in words if word in stop_words])

# Get the total number of stopwords and the 10 most frequent ones
total_stopwords = sum(stopword_counts.values())
most_common_stopwords = stopword_counts.most_common(10)

print(f"Total Stopwords: {total_stopwords}")
print("10 Most Frequent Stopwords:")
for word, freq in most_common_stopwords:
    print(f"{word}: {freq}")

# Initialize spell checker
spell = SpellChecker()

# Add common Reddit slang and abbreviations to the spell checker's dictionary
additional_words = ['gonna', 'wanna', 'lol', 'brb', 'idk', 'btw', 'tbh', 'thx', 'omg']  # Expand this list as needed
spell.word_frequency.load_words(additional_words)

# Ignore non-alphabetic characters and filter out numbers and punctuation
filtered_words = [word for word in words if word.isalpha()]

# Identify misspelled words
misspelled_words = spell.unknown(filtered_words)

print("Potential Spelling Mistakes:")
print(list(misspelled_words))
