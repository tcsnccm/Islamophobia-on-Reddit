import praw
from pymongo import MongoClient
import datetime
import time  # Import time module to use sleep()

# Reddit API credentials
reddit = praw.Reddit(
    client_id="Lk9wXwQCfW1V-2mUStiTqQ",  # Your client_id
    client_secret="1XxfuTYsPru2II1b5KhaO_sdJ-tUIA",  # Your client_secret
    user_agent="MyRedditScraper/0.1 by yasmean03"  # Your user agent
)

# MongoDB setup
client = MongoClient("mongodb+srv://tasneemsuboh:Mong01993@tasneemsuboh.l6oza.mongodb.net/?retryWrites=true&w=majority&appName=TasneemSuboh")  # Connect to MongoDB
db = client["reddit_data"]  # Database name
collection = db["posts"]  # Collection name

# Search query and parameters
query = "palestinian AND terrorist"
subreddit = reddit.subreddit("all")  # Search across all subreddits

# Scrape posts
posts = []
for post in subreddit.search(query, sort="new", limit=5000):
    post_data = {
        "post_id": post.id,
        "title": post.title,
        "body": post.selftext,  # Full text of the post (if any)
        "created_date": datetime.datetime.fromtimestamp(post.created_utc),
        "author": str(post.author),  # Username of the author
        "subreddit": post.subreddit.display_name,  # Subreddit name
    }
    posts.append(post_data)
    
    # Delay between requests (1 second)
    time.sleep(1)  # Adjust this delay if needed (e.g., 1 second)

# Insert scraped data into MongoDB
if posts:
    collection.insert_many(posts)
    print(f"{len(posts)} posts have been stored in MongoDB.")
else:
    print("No posts found for the given query.")
