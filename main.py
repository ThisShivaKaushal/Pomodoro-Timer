import time

remaining_seconds = 25 * 60

print("Pomodoro TImer is Started!")
print("Focus on your work. Good Luck!")

while remaining_seconds > 0:
    minutes = remaining_seconds // 60
    seconds = remaining_seconds % 60

    print(f"\rTime Remaining: {minutes:02d}:{seconds:02d}", end="", flush=True)

    time.sleep(1)

    remaining_seconds -= 1

print("\rTime Remaining: 00:00")
print("\nFocus session completed!")