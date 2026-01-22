import psutil
import time
import os
import datetime
import sys
import subprocess
from utils import hash_password, get_today_str, load_data, DATA_FILE

# --- CONFIGURATION ---
MAX_GAMES = 2
OVERRIDE_PASSWORD = '20aa6e179b8af54dba88b01703c4884667360e535654ac373c713cbaf52e1e83'  # <--- SET YOUR EMERGENCY PASSWORD HERE (hex string of hashed password)
GAME_PROCESS_NAME = "League of Legends.exe" 
CLIENT_PROCESS_NAME = "LeagueClient.exe"

# Path setup
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
UNLOCK_FILE = os.path.join(SCRIPT_DIR, "unlock.txt")
STATUS_FILE = os.path.join(SCRIPT_DIR, "status.txt")
# ---------------------

def get_time():
    return datetime.datetime.now().hour

def save_data(count, update_status=True, playtime=None, start_time=None, end_time=None):
    try:
        with open(DATA_FILE, "w") as f:
            f.write(f"{get_today_str()},{count}")
        if update_status and playtime is not None and start_time is not None and end_time is not None:
            update_status_file(count, playtime, start_time, end_time)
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
        open_notepad = subprocess.Popen(['notepad.exe', file_path])

    except Exception as e:
        with open(os.path.join(SCRIPT_DIR, "debug_log.txt"), "a") as f:
            f.write(f"{datetime.datetime.now()}: Error in close_notepad_and_reopen: {e}\n")

def update_status_file(games_played, playtime, start_time, end_time):
    """Updates the status file so users can check their remaining games."""

    if not playtime:
        status = "Inactive - You cannot play outside of playtime >:("
    elif games_played >= MAX_GAMES:
        status = "BLOCKED - Limit Reached :/"
    else:
        status = "Active - You can still play! ^_^"

    try:
        remaining = max(0, MAX_GAMES - games_played)
        status_text = f"""============================================================
        LEAGUE OF LEGENDS GAME TRACKER
============================================================

Date: {get_today_str()}
Playtime: {start_time} - {end_time}
Games Played Today: {games_played}/{MAX_GAMES}
Games Remaining: {remaining}/{MAX_GAMES}

Status: {status}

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
    """Find a running process by name, case-insensitive, ignoring dead/zombie entries."""
    target = process_name.lower()
    for proc in psutil.process_iter(['name', 'exe', 'status']):
        try:
            status = proc.info.get('status')
            if status in (getattr(psutil, "STATUS_ZOMBIE", None), getattr(psutil, "STATUS_DEAD", None)):
                continue

            name = (proc.info.get('name') or "").lower()
            exe_base = os.path.basename(proc.info.get('exe') or "").lower()

            if target in (name, exe_base) or target in name or target in exe_base:
                if proc.is_running():
                    return proc
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue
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
                # Note: save_data called without playtime info here - will be updated on next loop iteration
                save_data(new_count, update_status=False)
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
    playtime = False
    start_time = 12
    end_time = 24
    
    # Initialize status file
    current_time = get_time()
    playtime = current_time >= start_time and current_time <= end_time
    update_status_file(games_played, playtime, start_time, end_time)
    
    print(f"Tracker active. Games played today: {games_played}/{MAX_GAMES}")

    while True:
        # 1. Check for Midnight Reset
        if get_today_str() != current_date_str:
            games_played = 0
            current_date_str = get_today_str()
            current_time = get_time()
            playtime = current_time >= start_time and current_time <= end_time
            save_data(0, update_status=True, playtime=playtime, start_time=start_time, end_time=end_time)
            print("New day! Counter reset to 0.")
        
        current_time = get_time()
        playtime = current_time >= start_time and current_time <= end_time

        # 2. Check for Emergency Override
        old_count = games_played
        games_played = check_override(games_played)
        if games_played < old_count:
            update_status_file(games_played, playtime, start_time, end_time)
            print(f"Override activated. Games played reduced to: {games_played}/{MAX_GAMES}")

        game_proc = find_process(GAME_PROCESS_NAME)

        # 3. Game Tracking Logic
        if game_proc and not in_game:
            in_game = True
            print("Game started.")
        
        elif not game_proc and in_game:
            in_game = False
            games_played += 1
            save_data(games_played, update_status=True, playtime=playtime, start_time=start_time, end_time=end_time)
            print(f"Game ended. Total games today: {games_played}/{MAX_GAMES}")

        # 4. Blocking Logic
        if games_played >= MAX_GAMES or not playtime:
            if game_proc:
                try:
                    game_proc.kill()
                    if games_played >= MAX_GAMES:
                        print("Game limit reached! Closing game...")
                    else:
                        print("Outside playtime window! Closing game...")
                except:
                    pass
            
            client_proc = find_process(CLIENT_PROCESS_NAME)
            if client_proc:
                try:
                    client_proc.kill()
                    if games_played >= MAX_GAMES:
                        print("Game limit reached! Closing client...")
                    else:
                        print("Outside playtime window! Closing client...")
                except:
                    pass

        time.sleep(5)

if __name__ == "__main__":
    main()