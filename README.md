#Islamophobia-on-Reddit #Tasneem-Suboh #20238075

This dataset includes **6458 posts** from Reddit that could potentially contain Islamophobic speech and/or sentiment.
The keywords used in the search query include islam, muslim, terrorism, and terrorist.
Data collected on 17/11/2024.

**Variables:**
- Post title
- Post body
- User ID
- Subreddit
- Date created

**Use Cases:**
- Sentiment analysis
- Hate speech detection
- Social media moderation
- Online political campaigns

**Script:**
scraping.py contains a Python script that imports the **praw** library that allows for simple access of Reddit API.
The script calls the **pymongo** library to store data on MongoDB.

**Instructions:**
- Clone the repository to local server
- Replace MongoDB connection URI in scraping.py with local connection
- Optional: replace keywords in the query input
- Create a codespace on main
- Install praw and pymongo
- Run the scraping.py script

**Data Cleaning Stage**
The following data cleaning steps are applied to prepare the data for analysis:

a. Remove Stopwords and Punctuation

Stopwords (common words such as "the", "and", "a") and punctuation are removed from the text to focus on more meaningful content.

b. Word Tokenization

Text is tokenized into individual words for analysis.

c. Convert to Lowercase

All words are converted to lowercase to ensure consistency and avoid treating words like "The" and "the" as different.

d. Remove Typos

Potential spelling mistakes are identified and corrected using a spell checker.

e. Lemmatization

Lemmatization is applied to reduce words to their base forms. For example, "running" is reduced to "run".

**Analysis and Output**

a. Most Frequent Words
The 10 most frequent words, before and after data cleaning, in the text are identified and printed. These words provide insights into the most common terms discussed in the posts. The most frequent words before cleaning are listed in the "profiling_results.md" file, while after cleaning they are listed in "cleaning_results.md".

b. Stop Words
The stop words in the text are identified, printed, and listed in the "profiling_results.md" file. The 10 most frequent stop words are also identified.

c. Spelling Mistakes
Spelling mistakes in the text are identified and listed in the "profiling_results.md" file. In this case, no spelling mistakes were identified before the data is cleaned.

d. Word Cloud Generation
A word cloud is generated to visualize the most frequent words in the textual data. The word cloud helps to identify dominant terms in the text based on their frequency. Check repository for "word_cloud.png" file.

e. Bar Chart Generation
A bar chart of the top 10 most frequent words is created to visually represent the frequency distribution of words. Check repository for "bar_chart.png" file.

f. Unique Words Count (Before and After Lemmatization)
The number of unique words before and after lemmatization is printed, showing how many distinct terms remain after reducing variations. They are listed in the "cleaning_results.md" file.
