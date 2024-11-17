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
