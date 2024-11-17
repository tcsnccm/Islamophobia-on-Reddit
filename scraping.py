import praw
from pymongo import MongoClient
import datetime
import time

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
query = "terrorist OR muslim"
subreddit = reddit.subreddit("all")  # Search across all subreddits

# Scrape posts with pagination
posts = []
after = None  # Start with no previous post ID
post_count = 0

while post_count < 5000:
    for post in subreddit.search(query, sort="new", limit=100, params={"after": after}):
        post_data = {
            "post_id": post.id,
            "title": post.title,
            "body": post.selftext,  # Full text of the post (if any)
            "created_date": datetime.datetime.fromtimestamp(post.created_utc),
            "author": str(post.author),  # Username of the author
            "subreddit": post.subreddit.display_name,  # Subreddit name
        }
        posts.append(post_data)
        post_count += 1
        
        if post_count >= 5000:
            break  # Stop scraping once you have enough posts
        
    # Update 'after' to the ID of the last post scraped to paginate
    after = posts[-1]['post_id'] if posts else None
    
    # Delay to avoid hitting rate limits
    time.sleep(2)

# Insert scraped data into MongoDB
if posts:
    collection.insert_many(posts)
    print(f"{len(posts)} posts have been stored in MongoDB.")
else:
    print("No posts found for the given query.")
