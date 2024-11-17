# DE---Assignment-1
This dataset includes 5000+ posts from reddit that could potentially
contain Islamophobic speech and/or sentiment. The keywords used in the search query
include islam, muslim, terrorism, terrorist, palestine, and palestinian.

The features are the post title, post body, the date the post was created,
the user id of the poster, and the subreddit the post was submitted to.

This dataset can be used to train machine learning models in applications such as hate speech detection,
social media moderation, sentiment analysis, and more.

The textual data was scraped from Reddit using the python library praw
and ulpoaded onto my personal cluster on MongoDB cloud.

To run this code, first clone the repository to your local machine. Now, replace my MongoDB
credentials in the script with your own by providing your MongoDB connection URI in the script, replacing the placeholder values.
Then, create a codespace on main and install praw and pymongo, and run the scraping.py script.
