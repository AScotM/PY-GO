#!/usr/bin/env python3

from gi.repository import GLib
import time
import sys

def heartbeat():
    print(f"[{time.strftime('%H:%M:%S')}] heartbeat from GLib loop")
    return True

def one_shot():
    print(f"[{time.strftime('%H:%M:%S')}] one-shot event triggered")
    return False

def main():
    print("Starting GLib main loop")
    print("Press Ctrl+C to exit")

    loop = GLib.MainLoop()

    heartbeat_id = GLib.timeout_add_seconds(1, heartbeat)
    oneshot_id = GLib.timeout_add_seconds(5, one_shot)
    
    if heartbeat_id == 0 or oneshot_id == 0:
        print("Failed to create timeouts", file=sys.stderr)
        return 1

    try:
        loop.run()
    except KeyboardInterrupt:
        print("\nStopping loop")
        loop.quit()
        return 0
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
