import psutil
import time
import os
import datetime
import sys
import hashlib

# --- CONFIGURATION ---
MAX_GAMES = 2
OVERRIDE_PASSWORD = '20aa6e179b8af54dba88b01703c4884667360e535654ac373c713cbaf52e1e83'  # <--- SET YOUR EMERGENCY PASSWORD HERE (hex string of hashed password)
GAME_PROCESS_NAME = "League of Legends.exe" 
CLIENT_PROCESS_NAME = "LeagueClient.exe"

# Path setup
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(SCRIPT_DIR, "lol_tracker.txt")
UNLOCK_FILE = os.path.join(SCRIPT_DIR, "unlock.txt")
STATUS_FILE = os.path.join(SCRIPT_DIR, "status.txt")
SALT_FILE = os.path.join(SCRIPT_DIR, ".salt")  # Hidden file for salt storage
# ---------------------

def get_or_create_salt():
    """Gets the salt from file, or creates a new one if it doesn't exist."""
    if os.path.exists(SALT_FILE):
        try:
            with open(SALT_FILE, "rb") as f:
                salt = f.read()
                # Validate salt size (should be 16 bytes)
                if len(salt) == 16:
                    return salt
                # If salt is wrong size, create a new one
        except Exception as e:
            # Log error but continue to create new salt
            pass
    
    # Create new salt
    salt = os.urandom(16)
    try:
        with open(SALT_FILE, "wb") as f:
            f.write(salt)
    except Exception as e:
        # If we can't write salt file, still return the salt for this session
        pass
    return salt

def hash_password(password):
    """Hashes a password using PBKDF2-HMAC-SHA256."""
    salt = get_or_create_salt()
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        100_000,
    )
    return password_hash.hex()  # Convert to hex string for comparison

def get_today_str():
    return datetime.date.today().isoformat()

def load_data():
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

def save_data(count, update_status=True):
    try:
        with open(DATA_FILE, "w") as f:
            f.write(f"{get_today_str()},{count}")
        if update_status:
            update_status_file(count)
    except:
        pass

def close_notepad_and_reopen(file_path):
    """Closes any open Notepad processes and reopens the file."""
    try:
        # Find and kill all Notepad processes
        for proc in psutil.process_iter(['name', 'pid']):
            try:
                if proc.info['name'] and proc.info['name'].lower() == 'notepad.exe':
                    proc.kill()
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
        
        # Wait a moment for Notepad to close
        time.sleep(0.5)
        
        # Open the file in Notepad
        os.startfile(file_path)
    except:
        pass

def update_status_file(games_played):
    """Updates the status file so users can check their remaining games."""
    try:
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
        with open(STATUS_FILE, "w") as f:
            f.write(status_text)
        close_notepad_and_reopen(STATUS_FILE)
    except:
        pass

def find_process(process_name):
    for proc in psutil.process_iter(['name']):
        try:
            if proc.info['name'] == process_name:
                return proc
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    return None

def check_override(current_count):
    """Checks for the unlock file to lower the game count."""
    if os.path.exists(UNLOCK_FILE):
        try:
            with open(UNLOCK_FILE, "r") as f:
                password = f.read().strip()
            
            # Hash the provided password
            password_hash = hash_password(password)
            
            # Compare with stored hash (both are hex strings now)
            if password_hash == OVERRIDE_PASSWORD:
                # Correct password: Delete file and reduce count by 1
                try:
                    os.remove(UNLOCK_FILE)
                except:
                    pass
                
                new_count = max(0, current_count - 1)
                save_data(new_count)
                return new_count
        except:
            pass
    return current_count

def wait_for_lol_client():
    """Waits until League of Legends client is detected."""
    print("Waiting for League of Legends to start...")
    print("Script will activate once LeagueClient.exe is detected.")
    
    while True:
        client_proc = find_process(CLIENT_PROCESS_NAME)
        if client_proc:
            print(f"League of Legends client detected! Starting tracker...")
            return
        time.sleep(5)



def main():
    # NEW: Wait for LoL client to start before activating
    wait_for_lol_client()
    
    games_played = load_data()
    in_game = False
    current_date_str = get_today_str()
    
    # Initialize status file
    update_status_file(games_played)
    
    print(f"Tracker active. Games played today: {games_played}/{MAX_GAMES}")

    while True:
        # 1. Check for Midnight Reset
        if get_today_str() != current_date_str:
            games_played = 0
            current_date_str = get_today_str()
            save_data(0)
            print("New day! Counter reset to 0.")

        # 2. Check for Emergency Override
        old_count = games_played
        games_played = check_override(games_played)
        if games_played < old_count:
            update_status_file(games_played)
            print(f"Override activated. Games played reduced to: {games_played}/{MAX_GAMES}")

        game_proc = find_process(GAME_PROCESS_NAME)

        # 3. Game Tracking Logic
        if game_proc and not in_game:
            in_game = True
            print("Game started.")
        
        elif not game_proc and in_game:
            in_game = False
            games_played += 1
            save_data(games_played)
            print(f"Game ended. Total games today: {games_played}/{MAX_GAMES}")

        # 4. Blocking Logic
        if games_played >= MAX_GAMES:
            if game_proc:
                try:
                    game_proc.kill()
                    print("Game limit reached! Closing game...")
                except:
                    pass
            
            client_proc = find_process(CLIENT_PROCESS_NAME)
            if client_proc:
                try:
                    client_proc.kill()
                    print("Game limit reached! Closing client...")
                except:
                    pass

        time.sleep(5)

if __name__ == "__main__":
    main()