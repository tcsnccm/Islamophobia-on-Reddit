import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from wordcloud import WordCloud
from pymongo import MongoClient
from collections import Counter
from spellchecker import SpellChecker
import string
import matplotlib.pyplot as plt

# Download required resources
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

# Tokenize the text into words
words = word_tokenize(textual_data)

# Initialize the stopwords and punctuation
stop_words = set(stopwords.words('english'))
punctuation = set(string.punctuation)

# Remove stopwords and punctuation, and convert words to lowercase
cleaned_words = [word.lower() for word in words if word.lower() not in stop_words and word not in punctuation]

# Count word frequencies
word_counts = Counter(cleaned_words)

# Get the 10 most common words
most_common_words = word_counts.most_common(10)
print("10 Most Frequent Words:")
for word, freq in most_common_words:
    print(f"{word}: {freq}")

# Print the count of unique words
unique_words_count = len(set(cleaned_words))
print(f"Unique Words Count (before lemmatization): {unique_words_count}")

# Initialize the spell checker
spell = SpellChecker()

# Replace all typos with the correct word
corrected_words = [spell.correction(word) for word in cleaned_words]

# Apply Lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_words = [lemmatizer.lemmatize(word) for word in corrected_words]

# Count word frequencies after lemmatization
lemmatized_word_counts = Counter(lemmatized_words)

# Get the 10 most common words after lemmatization
most_common_lemmatized_words = lemmatized_word_counts.most_common(10)
print("10 Most Frequent Words (after Lemmatization):")
for word, freq in most_common_lemmatized_words:
    print(f"{word}: {freq}")

# Print the count of unique words after lemmatization
unique_words_count_after_lemmatization = len(set(lemmatized_words))
print(f"Unique Words Count (after lemmatization): {unique_words_count_after_lemmatization}")

# Generate a word cloud for lemmatized text
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(" ".join(lemmatized_words))

# Display the word cloud
plt.figure(figsize=(10, 6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.savefig("word_cloud_lemmatized.png")  # Save as an image

# Create a bar chart for lemmatized text
words, frequencies = zip(*most_common_lemmatized_words)
plt.figure(figsize=(10, 6))
plt.bar(words, frequencies, color='skyblue')
plt.title('Top 10 Most Frequent Lemmatized Words')
plt.xlabel('Words')
plt.ylabel('Frequency')
plt.savefig("bar_chart_lemmatized.png")  # Save as an image
