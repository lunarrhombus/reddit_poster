import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class to load and manage environment variables."""

    # Reddit API credentials
    REDDIT_CLIENT_ID = os.getenv('REDDIT_CLIENT_ID')
    REDDIT_CLIENT_SECRET = os.getenv('REDDIT_CLIENT_SECRET')
    REDDIT_USER_AGENT = os.getenv('REDDIT_USER_AGENT', 'WayberBot/1.0')
    REDDIT_USERNAME = os.getenv('REDDIT_USERNAME')
    REDDIT_PASSWORD = os.getenv('REDDIT_PASSWORD')

    # Subreddit to post to
    SUBREDDIT_NAME = os.getenv('SUBREDDIT_NAME', 'wayber')

    # Anthropic API key for Claude
    ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY')

    # News API key (optional - can use Google News RSS as fallback)
    NEWS_API_KEY = os.getenv('NEWS_API_KEY', None)

    def validate(self):
        """Validate that all required environment variables are set."""
        required_vars = [
            'REDDIT_CLIENT_ID',
            'REDDIT_CLIENT_SECRET',
            'REDDIT_USERNAME',
            'REDDIT_PASSWORD',
            'ANTHROPIC_API_KEY'
        ]

        missing_vars = []
        for var in required_vars:
            if not getattr(self, var):
                missing_vars.append(var)

        if missing_vars:
            raise ValueError(
                f"Missing required environment variables: {', '.join(missing_vars)}\n"
                "Please check your .env file."
            )

        return True

if __name__ == "__main__":
    config = Config()
    try:
        config.validate()
        print("✓ All required configuration variables are set!")
    except ValueError as e:
        print(f"✗ Configuration error: {e}")
