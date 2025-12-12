============================================================
LEAGUE OF LEGENDS BLOCKER - MANUAL
============================================================

1. INSTALLATION

---

Before running the script, you need to install Python dependencies:

1. Open PowerShell or Command Prompt
2. Navigate to the script folder:
   cd C:\Scripts\league_blocker
3. Install required packages:
   pip install -r requirements.txt

   Or install directly:
   pip install psutil

REQUIREMENTS:

- Python 3.x installed on your system
- psutil library (installed via pip)

2. HOW IT WORKS

---

This system runs silently in the background (using 'pythonw.exe').
It counts how many games you play each day.

- Current Limit: 3 Games / Day (configurable)
- Resets automatically at midnight.
- When the limit is reached, it kills the game process immediately.
- The script waits for League of Legends client to start before activating.
- Automatically opens status.txt in Notepad when tracking begins.
- Status window automatically refreshes when games end.

IMPORTANT: The script requires Administrator privileges to kill League
of Legends processes. See section 3 for setup instructions.

3. SETUP & AUTOSTART

---

To make the blocker start automatically when Windows boots:

OPTION A - Simple Autostart (may require UAC prompt):

1. Create a batch file in your Startup folder:
   Location: C:\Users\[YOUR_USERNAME]\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup
   Filename: start_lol_blocker.bat

2. Add the following content to the batch file:
   @echo off
   pythonw "C:\Scripts\league_blocker\lol_blocker.pyw"

   IMPORTANT: Replace "C:\Scripts\league_blocker" with the actual path
   where you saved lol_blocker.pyw

3. Save the batch file and restart your computer to test.

OPTION B - Autostart with Admin Access (Recommended):

1. Create a VBScript file in your Startup folder:
   Location: C:\Users\[YOUR_USERNAME]\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup
   Filename: start_lol_blocker.vbs

2. Add the following content:
   Set UAC = CreateObject("Shell.Application")
   UAC.ShellExecute "pythonw", "C:\Scripts\league_blocker\lol_blocker.pyw", "", "runas", 0

   IMPORTANT: Replace "C:\Scripts\league_blocker" with the actual path
   where you saved lol_blocker.pyw

3. Save the file and restart your computer to test.

Note: The script will run silently in the background. It will wait for
League of Legends client to start before beginning to track games. When
the client is detected, it will automatically open status.txt in Notepad.

4. ADMINISTRATOR ACCESS

---

The script needs Administrator privileges to kill League of Legends
processes. Here are your options:

MANUAL RUN (One-time):

- Right-click 'lol_blocker.pyw' -> Run as administrator

ALWAYS RUN AS ADMIN (Recommended):

- Create a shortcut to 'lol_blocker.pyw'
- Right-click shortcut -> Properties -> Advanced
- Check "Run as administrator"
- Use this shortcut to launch the script

AUTOSTART WITH ADMIN:

- Use Option B in section 3 (VBScript method)
- This will request admin access once at startup

5. EMERGENCY UNLOCK (ONE EXTRA GAME)

---

If you are blocked but absolutely must play one more game:

1. Create a new text file in the script folder named: unlock.txt
2. Open it and type your emergency password (default: "focus").
3. Save and Close the file.
4. Wait 5 seconds.
   -> If the password is correct, 'unlock.txt' will disappear.
   -> Your game count will decrease by 1, allowing you to queue up.

5. HOW TO CHECK IF IT'S RUNNING

---

Since the window is hidden, open Task Manager (Ctrl+Shift+Esc).
Go to the 'Details' tab and look for 'pythonw.exe'.
If it is there, the blocker is active.

7. HOW TO CHECK GAMES REMAINING

---

The script automatically opens status.txt in Notepad when tracking begins.
The Notepad window will automatically refresh (close and reopen) whenever:

- A game ends
- The daily counter resets at midnight
- An emergency override is used

METHOD 1 - Automatic Status Window (Default):

- When League client is detected, Notepad opens automatically
- The window refreshes automatically after each game
- Just keep the Notepad window open to see live updates

METHOD 2 - Quick Check Script:

- Double-click 'check_status.py' in the script folder
- A window will show:
  - Games played today
  - Games remaining
  - Current status (Active or Blocked)
- Press Enter to close the window

METHOD 3 - Read Status File Manually:

- Open 'status.txt' in the script folder with Notepad
- This file is automatically updated whenever a game ends
- Shows the same information as the check script
- Note: If Notepad is already open, you may need to reload manually

The status is updated in real-time as you play games.

8. CHANGING THE LIMIT

---

1. Right-click 'lol_blocker.pyw' -> Edit with IDLE (or Notepad).
2. Change MAX_GAMES = 3 to your new number.
3. Save the file.
4. Restart the script (or restart your computer if using autostart).

5. CHANGING THE EMERGENCY PASSWORD

---

1. Right-click 'lol_blocker.pyw' -> Edit with IDLE (or Notepad).
2. Change OVERRIDE_PASSWORD = "focus" to your desired password.
3. Save the file.
4. Restart the script (or restart your computer if using autostart).

5. MANUAL START/STOP

---

To start manually:

- Double-click 'lol_blocker.pyw' (it will run silently)

To stop:

- Open Task Manager (Ctrl+Shift+Esc)
- Find 'pythonw.exe' in the Details tab
- Right-click -> End Task

11. DATA FILES

---

The script creates several files in the same folder:

- 'lol_tracker.txt' - Stores your daily game count (resets at midnight)
- 'status.txt' - Human-readable status file (updated in real-time)
- 'unlock.txt' - Temporary file for emergency override (auto-deleted)

These files are created automatically and can be safely deleted if you want
to reset your game count (they will be recreated when the script runs).

12. TROUBLESHOOTING

---

PROBLEM: Script doesn't kill League processes
SOLUTION: Run the script as Administrator (see section 4)

PROBLEM: Notepad doesn't open automatically
SOLUTION: Check if the script is running in Task Manager. If League
client isn't running, the script waits for it to start.

PROBLEM: Status file doesn't update
SOLUTION: Make sure Notepad isn't keeping the file locked. The script
will automatically close and reopen Notepad to refresh it.

PROBLEM: Script not found in Task Manager
SOLUTION: Double-click 'lol_blocker.pyw' to start it manually. Check
that Python is installed and psutil is installed.

============================================================
