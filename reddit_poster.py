import praw
import time
import random
from datetime import datetime, timedelta
import json
import os
from news_fetcher import fetch_real_estate_news
from ai_commentator import generate_wayber_comment
from config import Config

class RedditPoster:
    def __init__(self):
        self.config = Config()
        self.reddit = praw.Reddit(
            client_id=self.config.REDDIT_CLIENT_ID,
            client_secret=self.config.REDDIT_CLIENT_SECRET,
            user_agent=self.config.REDDIT_USER_AGENT,
            username=self.config.REDDIT_USERNAME,
            password=self.config.REDDIT_PASSWORD
        )
        self.subreddit_name = self.config.SUBREDDIT_NAME
        self.state_file = 'post_state.json'

    def load_state(self):
        """Load the last post timestamp from state file."""
        if os.path.exists(self.state_file):
            with open(self.state_file, 'r') as f:
                return json.load(f)
        return {'last_post_time': None, 'posted_articles': []}

    def save_state(self, state):
        """Save the current state to file."""
        with open(self.state_file, 'w') as f:
            json.dump(state, f, indent=2)

    def should_post(self, state):
        """Determine if enough time has passed to make a new post."""
        if state['last_post_time'] is None:
            return True

        last_post = datetime.fromisoformat(state['last_post_time'])
        time_since_post = datetime.now() - last_post

        # Post every 2 days (48 hours) with some randomization (±4 hours)
        hours_to_wait = 48 + random.uniform(-4, 4)
        return time_since_post.total_seconds() / 3600 >= hours_to_wait

    def create_post(self, article):
        """Create a Reddit post with the article and AI-generated comment."""
        try:
            subreddit = self.reddit.subreddit(self.subreddit_name)

            # Generate the Wayber-style comment
            comment_text = generate_wayber_comment(article)

            # Create the post
            post = subreddit.submit(
                title=article['title'],
                url=article['url']
            )

            # Add the AI-generated comment
            post.reply(comment_text)

            print(f"✓ Posted: {article['title']}")
            print(f"✓ URL: {article['url']}")
            print(f"✓ Comment added: {comment_text[:100]}...")

            return True
        except Exception as e:
            print(f"✗ Error creating post: {str(e)}")
            return False

    def run(self):
        """Main execution loop."""
        state = self.load_state()

        if not self.should_post(state):
            last_post = datetime.fromisoformat(state['last_post_time'])
            next_post = last_post + timedelta(hours=48)
            print(f"Not time to post yet. Next post around: {next_post}")
            return

        # Fetch news articles
        print("Searching for real estate news articles...")
        articles = fetch_real_estate_news(state.get('posted_articles', []))

        if not articles:
            print("No new articles found. Will try again next time.")
            return

        # Pick a random article from the results
        article = random.choice(articles)

        # Create the post
        if self.create_post(article):
            # Update state
            state['last_post_time'] = datetime.now().isoformat()
            if 'posted_articles' not in state:
                state['posted_articles'] = []
            state['posted_articles'].append(article['url'])

            # Keep only last 100 posted articles to prevent the list from growing too large
            state['posted_articles'] = state['posted_articles'][-100:]

            self.save_state(state)
            print(f"\n✓ Post successful at {datetime.now()}")
        else:
            print("\n✗ Post failed")

def main():
    """Entry point for the script."""
    print("=== Wayber Reddit Poster ===")
    print(f"Started at: {datetime.now()}\n")

    poster = RedditPoster()
    poster.run()

if __name__ == "__main__":
    main()
