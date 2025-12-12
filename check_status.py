import os
import sys
import datetime

# Path setup
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
STATUS_FILE = os.path.join(SCRIPT_DIR, "status.txt")
DATA_FILE = os.path.join(SCRIPT_DIR, "lol_tracker.txt")

def get_today_str():
    return datetime.date.today().isoformat()

def load_data():
    """Loads the current game count from the data file."""
    if not os.path.exists(DATA_FILE):
        return 0
    try:
        with open(DATA_FILE, "r") as f:
            content = f.read().strip().split(",")
            saved_date = content[0]
            saved_count = int(content[1])
            if saved_date == get_today_str():
                return saved_count
            else:
                return 0
    except:
        return 0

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
        MAX_GAMES = 3  # Should match the value in lol_blocker.pyw
        remaining = max(0, MAX_GAMES - games_played)
        
        status_text = f"""============================================================
          LEAGUE OF LEGENDS GAME TRACKER - STATUS
============================================================

Date: {get_today_str()}
Games Played Today: {games_played}/{MAX_GAMES}
Games Remaining: {remaining}/{MAX_GAMES}

Status: {"BLOCKED - Limit Reached!" if games_played >= MAX_GAMES else "Active - You can still play!"}

============================================================
Last Updated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
============================================================
"""
        print(status_text)
    
    # Keep window open
    input("\nPress Enter to close...")

if __name__ == "__main__":
    show_status()

