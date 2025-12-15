# LEAGUE OF LEGENDS BLOCKER - The First Step to Getting your Life Back

## 1. INSTALLATION

Before running the script, you need to install Python dependencies:

1. Open PowerShell or Command Prompt
2. Navigate to the script folder:
   ```
   cd C:\Scripts\league_blocker
   ```
3. Install required packages:
   ```
   pip install -r requirements.txt
   ```
   Or install directly:
   ```
   pip install psutil
   ```

**REQUIREMENTS:**
- Python 3.x installed on your system
- psutil library (installed via pip)

---

## 2. HOW IT WORKS

This system runs silently in the background (using 'pythonw.exe'). It counts how many games you play each day.

- **Current Limit:** 3 Games / Day (configurable)
- Resets automatically at midnight
- When the limit is reached, it kills the game process immediately
- The script waits for League of Legends client to start before activating
- Automatically opens status.txt in Notepad when tracking begins
- Status window automatically refreshes when games end

**IMPORTANT:** The script runs with Administrator privileges via Task Scheduler to kill League of Legends processes.

---

## 3. SETUP & AUTOSTART (TASK SCHEDULER)

The script is configured to start automatically when Windows boots using **Task Scheduler**. This method provides Administrator privileges automatically.

### Initial Setup:

1. **Open Task Scheduler:**
   - Press `Win + R`, type `taskschd.msc`, and press Enter
   - Or search for "Task Scheduler" in Windows search

2. **Create a New Task:**
   - Click "Create Task" (not "Create Basic Task")
   - Name it: `League Blocker`
   - Description: `Monitors and limits League of Legends games per day`
   - Check: "Run with highest privileges"
   - Check: "Run whether user is logged on or not"
   - Configure for: Windows 10 (or your Windows version)

3. **Triggers Tab:**
   - Click "New..."
   - Begin the task: "At startup"
   - Delay task for: 30 seconds (optional, helps ensure League client starts properly)
   - Check: "Enabled"
   - Click OK

4. **Actions Tab:**
   - Click "New..."
   - Action: "Start a program"
   - Program/script: `pythonw.exe`
   - Add arguments: `"C:\Scripts\league_blocker\lol_blocker.pyw"`
   - Start in: `C:\Scripts\league_blocker`
   - **IMPORTANT:** Replace paths with your actual script location
   - Click OK

5. **Conditions Tab:**
   - Uncheck "Start the task only if the computer is on AC power"
   - (This ensures it runs even on battery)

6. **Settings Tab:**
   - Check: "Allow task to be run on demand"
   - Check: "Run task as soon as possible after a scheduled start is missed"
   - If the task is already running: "Do not start a new instance"

7. **Save the Task:**
   - Click OK
   - Enter your Windows password if prompted
   - Restart your computer to test

### Manual Start via Task Scheduler:
- Right-click "League Blocker" task → Run

### Stop via Task Scheduler:
- Right-click "League Blocker" task → End

---

## 4. EMERGENCY UNLOCK (ONE EXTRA GAME)

If you are blocked but absolutely must play one more game:

1. Create a new text file in the script folder named: `unlock.txt`
2. Open it and type your emergency password (default: "focus")
3. Save and Close the file
4. Wait 5 seconds
   - If the password is correct, 'unlock.txt' will disappear
   - Your game count will decrease by 1, allowing you to queue up

---

## 5. HOW TO CHECK IF IT'S RUNNING

Since the window is hidden, open **Task Manager** (Ctrl+Shift+Esc).

- Go to the **Details** tab and look for `pythonw.exe`
- If it is there, the blocker is active

**Alternative:** Check Task Scheduler:
- Open Task Scheduler
- Find "League Blocker" task
- Status column will show "Running" if active

---

## 6. HOW TO CHECK GAMES REMAINING

The script automatically opens status.txt in Notepad when tracking begins. The Notepad window will automatically refresh (close and reopen) whenever:
- A game ends
- The daily counter resets at midnight
- An emergency override is used

**METHOD 1 - Automatic Status Window (Default):**
- When League client is detected, Notepad opens automatically
- The window refreshes automatically after each game
- Just keep the Notepad window open to see live updates

**METHOD 2 - Quick Check Script:**
- Double-click `check_status.py` in the script folder
- A window will show:
  - Games played today
  - Games remaining
  - Current status (Active or Blocked)
- Press Enter to close the window

**METHOD 3 - Read Status File Manually:**
- Open `status.txt` in the script folder with Notepad
- This file is automatically updated whenever a game ends
- Shows the same information as the check script
- Note: If Notepad is already open, you may need to reload manually

The status is updated in real-time as you play games.

---

## 7. CHANGING THE LIMIT

1. Right-click `lol_blocker.pyw` → Edit with IDLE (or Notepad)
2. Change `MAX_GAMES = 3` to your new number
3. Save the file
4. Restart the script:
   - Open Task Scheduler
   - Right-click "League Blocker" → End
   - Right-click "League Blocker" → Run

---

## 8. CHANGING THE EMERGENCY PASSWORD

1. Right-click `lol_blocker.pyw` → Edit with IDLE (or Notepad)
2. Change `OVERRIDE_PASSWORD = "focus"` to your desired password
3. Save the file
4. Restart the script via Task Scheduler (see section 7)

---

## 9. MANUAL START/STOP

**To start manually:**
- Open Task Scheduler → Right-click "League Blocker" → Run
- OR: Double-click `lol_blocker.pyw` (runs silently)

**To stop:**
- Open Task Scheduler → Right-click "League Blocker" → End
- OR: Open Task Manager (Ctrl+Shift+Esc) → Find `pythonw.exe` in Details tab → Right-click → End Task

---

## 10. DATA FILES

The script creates several files in the same folder:

- `lol_tracker.txt` - Stores your daily game count (resets at midnight)
- `status.txt` - Human-readable status file (updated in real-time)
- `unlock.txt` - Temporary file for emergency override (auto-deleted)

These files are created automatically and can be safely deleted if you want to reset your game count (they will be recreated when the script runs).

---

## 11. TROUBLESHOOTING

**PROBLEM:** Script doesn't kill League processes  
**SOLUTION:** Ensure Task Scheduler task is set to "Run with highest privileges" (see section 3)

**PROBLEM:** Script doesn't start at boot  
**SOLUTION:** Check Task Scheduler:
- Verify the task exists and is enabled
- Check "Last Run Result" column (0x0 means success)
- Verify the Python path and script path in Actions tab
- Ensure pythonw.exe is in your system PATH

**PROBLEM:** Notepad doesn't open automatically  
**SOLUTION:** Check if the script is running in Task Manager. If League client isn't running, the script waits for it to start.

**PROBLEM:** Status file doesn't update  
**SOLUTION:** Make sure Notepad isn't keeping the file locked. The script will automatically close and reopen Notepad to refresh it.

**PROBLEM:** Script not found in Task Manager  
**SOLUTION:** 
- Check Task Scheduler to see if task is running
- Manually run the task from Task Scheduler
- Check that Python is installed and psutil is installed
- Review Task Scheduler History tab for error messages

**PROBLEM:** Task Scheduler shows error  
**SOLUTION:**
- Check "Last Run Result" in Task Scheduler
- Common errors:
  - 0x1: Check Python path and script path
  - 0x2: Script file not found, verify paths
  - Enable Task Scheduler History (Action → Enable All Tasks History) for detailed logs

---

## 12. UNINSTALLING

To completely remove the blocker:

1. Open Task Scheduler
2. Find "League Blocker" task
3. Right-click → Delete
4. Delete the script folder: `C:\Scripts\league_blocker`
5. Optionally uninstall psutil: `pip uninstall psutil`
