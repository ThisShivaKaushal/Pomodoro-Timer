import time
import threading
import queue


total_seconds = 25 * 60
remaining_seconds = total_seconds
is_running = False

commands = queue.Queue()

def listen_for_commands():
    while True:
        command = input("\nCommand(s/p/r/q): ").strip().lower()
        commands.put(command)

        if command == "q":
            break


input_thread = threading.Thread(
    target=listen_for_commands, 
    daemon=True
)
input_thread.start()

print("Pomodoro Timer is Started!")


last_update = time.monotonic()
while True:

    now = time.monotonic()
    elapsed = now - last_update
    last_update = now

    if is_running:
        remaining_seconds = max(0, remaining_seconds - elapsed)

    if remaining_seconds <= 0:
        is_running = False
        print("\nFocus session completed!")
        break

    try: 
        command = commands.get(timeout=0.1)

        if command == "s":
            is_running = True
            print("\nTimer Started.")

        elif command == "p":
            is_running = False
            print("\n Timer Paused.")

        elif command == "r":
            is_running = False
            remaining_seconds = total_seconds
            print("\nTimer Reset")
                
        elif command == "q":
            print("\nTimer Stopped!")
            break 

        else:
            print("\nUnknown command")

    except queue.Empty:
        pass                  

    minutes = int(remaining_seconds) // 60
    seconds = int(remaining_seconds) % 60
            

    status = "Running" if is_running else "Paused"

    print(f"\rTime Remaining: {minutes:02d}:{seconds:02d} | {status}", end="", flush=True)
