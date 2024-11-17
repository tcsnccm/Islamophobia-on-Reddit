import ssl
import snscrape.modules.twitter as sntwitter
import pandas as pd

# Creating an unverified SSL context
context = ssl._create_unverified_context()

# Defining the search query
query = 'Palestinian AND "terrorist" since:2023-10-07 lang:en'

# Collecting the tweets
tweets = []
for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query, context=context).get_items()):
    if i > 5000:  # Limit to 5000 tweets
        break
    tweets.append({
        'tweet_id': tweet.id,
        'text': tweet.content,
        'created_at': tweet.date,
        'username': tweet.username
    })

# Converting textual data to DataFrame
df = pd.DataFrame(tweets)

# Saving the textual data to CSV
df.to_csv('anti_palestinian_tweets.csv', index=False)

print(f"Collected {len(tweets)} tweets that could be expressing anti-Palestinian sentiment")
