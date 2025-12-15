#!/usr/bin/env python3
"""
Continuous scheduler that runs the Reddit poster in a loop.
This script checks every 6 hours if it's time to post.
"""

import time
from datetime import datetime
from reddit_poster import RedditPoster

def main():
    print("=== Wayber Reddit Poster Scheduler ===")
    print("This script will run continuously and check every 6 hours if it's time to post.\n")
    print("Press Ctrl+C to stop.\n")

    check_interval_hours = 6
    check_interval_seconds = check_interval_hours * 60 * 60

    while True:
        try:
            print(f"\n{'='*60}")
            print(f"Check time: {datetime.now()}")
            print(f"{'='*60}\n")

            poster = RedditPoster()
            poster.run()

            print(f"\n✓ Check complete. Next check in {check_interval_hours} hours.")
            print(f"Next check at approximately: {datetime.fromtimestamp(time.time() + check_interval_seconds)}")

            time.sleep(check_interval_seconds)

        except KeyboardInterrupt:
            print("\n\nScheduler stopped by user.")
            break
        except Exception as e:
            print(f"\n✗ Error occurred: {str(e)}")
            print(f"Will retry in {check_interval_hours} hours...")
            time.sleep(check_interval_seconds)

if __name__ == "__main__":
    main()
