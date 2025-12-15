# Wayber Reddit Auto-Poster

Automated Reddit posting bot that finds real estate news articles about agent/brokerage issues and posts them with AI-generated Wayber-themed commentary.

## Features

- Automatically posts to Reddit every 2 days with time variation
- Searches for real estate news about agent problems, horror stories, and bad experiences
- Generates authentic, contextual comments using Claude AI
- Prevents duplicate posts
- Simple scheduling with state management

## Setup

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get API Credentials

#### Reddit API
1. Go to https://www.reddit.com/prefs/apps
2. Click "Create App" or "Create Another App"
3. Choose "script" as the app type
4. Fill in the details:
   - Name: WayberBot (or any name)
   - Redirect URI: http://localhost:8080
5. Save the client ID and secret

#### Anthropic API
1. Go to https://console.anthropic.com/
2. Create an account or sign in
3. Go to API Keys section
4. Create a new API key

#### News API (Optional)
1. Go to https://newsapi.org/
2. Sign up for a free account
3. Get your API key (free tier allows 100 requests/day)
4. Note: If you don't provide this, the bot will use Google News RSS instead

### 3. Configure Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env with your credentials
```

Fill in your actual credentials in the `.env` file:

```env
REDDIT_CLIENT_ID=your_actual_client_id
REDDIT_CLIENT_SECRET=your_actual_secret
REDDIT_USERNAME=your_reddit_username
REDDIT_PASSWORD=your_reddit_password
SUBREDDIT_NAME=wayber

ANTHROPIC_API_KEY=sk-ant-your-actual-key

NEWS_API_KEY=your_newsapi_key  # Optional
```

### 4. Test the Configuration

```bash
python config.py
```

This will verify all required environment variables are set.

## Usage

### Manual Run

Run the poster once manually:

```bash
python reddit_poster.py
```

The script will:
1. Check if enough time has passed since the last post (2 days)
2. If yes, search for relevant news articles
3. Generate an AI comment
4. Post to Reddit
5. Save the state to prevent duplicate posts

### Automated Scheduling

The bot needs to run periodically to check if it's time to post. Set up a scheduled task:

#### Windows (Task Scheduler)

1. Open Task Scheduler
2. Create Basic Task
3. Set it to run daily
4. Action: Start a program
5. Program: `python`
6. Arguments: `C:\Users\idk\Desktop\Wayber\Reddit_Poster\reddit_poster.py`
7. Start in: `C:\Users\idk\Desktop\Wayber\Reddit_Poster`

Run it multiple times per day (e.g., every 6 hours) so it can catch the posting window.

#### Linux/Mac (Cron)

Add to crontab:

```bash
# Run every 6 hours
0 */6 * * * cd /path/to/Reddit_Poster && python reddit_poster.py
```

#### Alternative: Keep-Alive Script

Create a file `run_scheduler.py`:

```python
import time
from reddit_poster import RedditPoster

while True:
    poster = RedditPoster()
    poster.run()
    # Check every 6 hours
    time.sleep(6 * 60 * 60)
```

Run with:
```bash
python run_scheduler.py
```

Or use a process manager like `supervisor` or `systemd` to keep it running.

## Testing

### Test News Fetching

```bash
python news_fetcher.py
```

This will show you what articles are currently being found.

### Test AI Comment Generation

```bash
python ai_commentator.py
```

This will generate a sample comment for a test article.

## How It Works

1. **State Management**: The bot saves its state in `post_state.json` to track:
   - When the last post was made
   - Which articles have already been posted

2. **Timing**: Posts are made every 48 hours (±4 hours random variation) to avoid predictable patterns

3. **Article Selection**:
   - Searches multiple queries related to real estate problems
   - Filters out previously posted articles
   - Randomly selects one from the results

4. **AI Commentary**: Uses Claude to generate authentic, contextual comments that:
   - Acknowledge the specific issue
   - Relate to broader industry problems
   - Mention Wayber naturally without being salesy

## File Structure

```
Reddit_Poster/
├── reddit_poster.py      # Main script
├── news_fetcher.py       # News article search
├── ai_commentator.py     # AI comment generation
├── config.py             # Configuration loader
├── requirements.txt      # Python dependencies
├── .env                  # Your credentials (not in git)
├── .env.example          # Example credentials file
├── .gitignore           # Git ignore file
├── post_state.json      # State tracking (created on first run)
└── README.md            # This file
```

## Troubleshooting

### "Missing required environment variables"
- Check that your `.env` file exists and has all required values
- Make sure there are no spaces around the `=` sign
- Verify the `.env` file is in the same directory as the scripts

### "Authentication failed" (Reddit)
- Verify your Reddit credentials are correct
- Make sure your Reddit account has verified email
- Check that the app is set to "script" type

### "No articles found"
- The search queries might not have recent results
- Try running `python news_fetcher.py` to see what's available
- If using NewsAPI, check your API key and quota

### Posts not appearing
- Verify you have permission to post in the subreddit
- Check Reddit's posting limits for new accounts
- Look for error messages in the console output

## Notes

- The bot will NOT post if less than 48 hours have passed since the last post
- Articles are stored to prevent duplicate posts (keeps last 100)
- The script can be run as often as you want - it manages its own timing
- Make sure to comply with Reddit's API terms and the subreddit's rules
