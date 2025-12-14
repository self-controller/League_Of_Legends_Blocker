import os
import datetime
from utils import get_today_str, load_data

# Path setup
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
STATUS_FILE = os.path.join(SCRIPT_DIR, "status.txt")

# Configuration - should match lol_blocker.pyw
MAX_GAMES = 2

def show_status():
    """Displays the current game status."""
    # Try to read from status file first
    if os.path.exists(STATUS_FILE):
        try:
            with open(STATUS_FILE, "r") as f:
                status_text = f.read()
            print(status_text)
        except:
            pass
    else:
        # If status file doesn't exist, calculate from data file
        games_played = load_data()
        remaining = max(0, MAX_GAMES - games_played)
        
        status_text = f"""============================================================
          LEAGUE OF LEGENDS GAME TRACKER - STATUS
============================================================

Date: {get_today_str()}
Games Played Today: {games_played}/{MAX_GAMES}
Games Remaining: {remaining}/{MAX_GAMES}

Status: {"BLOCKED - Limit Reached!" if games_played >= MAX_GAMES else "Active - You can still play!"}

============================================================
Last Updated: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
============================================================
"""
        print(status_text)
    
    # Keep window open
    input("\nPress Enter to close...")

if __name__ == "__main__":
    show_status()

