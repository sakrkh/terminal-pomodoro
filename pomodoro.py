import time
import sys

def timer(minutes, label):
    seconds = minutes * 60
    while seconds > 0:
        mins, secs = divmod(seconds, 60)
        timeformat = f"{mins:02d}:{secs:02d}"
        print(f"\r[{label}] Time Remaining: {timeformat}", end="")
        time.sleep(1)
        seconds -= 1
    print(f"\n[{label}] Done!\n")

def main():
    print("=== Terminal Pomodoro Timer ===")
    try:
        work_time = int(input("Enter focus time in minutes (default 25): ") or 25)
        break_time = int(input("Enter break time in minutes (default 5): ") or 5)
    except ValueError:
        print("Invalid input. Using defaults (25m work / 5m break).")
        work_time, break_time = 25, 5

    while True:
        input("\nPress ENTER to start focus timer...")
        timer(work_time, "FOCUS")
        
        input("Press ENTER to start break...")
        timer(break_time, "BREAK")
        
        cont = input("Start another round? (y/n): ").strip().lower()
        if cont != 'y':
            print("Great work today!")
            break

if __name__ == "__main__":
    main()
