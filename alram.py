import datetime
import time
import os
import platform

# Cross-platform sound support
if platform.system() == "Windows":
    import winsound
else:
    try:
        from playsound import playsound
    except ImportError:
        print("⚠️ playsound not installed. Install it with: pip install playsound")
        playsound = None

# 🔹 Global History List
history = []

def play_sound(sound_file=None):
    """Play default beep or custom sound (cross-platform)."""
    if platform.system() == "Windows":
        if sound_file and os.path.exists(sound_file):
            print(f"🎵 Playing custom alarm sound: {sound_file}")
            winsound.PlaySound(sound_file, winsound.SND_FILENAME)
        else:
            print("🔔 Playing default beep...")
            for _ in range(5):
                winsound.Beep(1000, 1000)
    else:
        if sound_file and os.path.exists(sound_file) and playsound:
            print(f"🎵 Playing custom alarm sound: {sound_file}")
            playsound(sound_file)
        else:
            print("🔔 Playing default beep (no custom sound available).")
            for _ in range(5):
                print("Beep!")  # Text fallback

def add_history(alarm_time, status):
    """Save alarm event to history list."""
    history.append({
        "time": alarm_time.strftime("%H:%M:%S"),
        "date": datetime.date.today().strftime("%Y-%m-%d"),
        "status": status
    })

def show_history():
    """Display alarm history."""
    if not history:
        print("\n📜 No alarm history yet.")
        return
    print("\n📜 Alarm History:")
    for i, h in enumerate(history, 1):
        print(f"{i}) {h['date']} {h['time']} → {h['status']}")

def ring_alarm(alarm_time, alarms, sound_file, repeat_daily=False):
    print(f"\n⏰ Alarm ringing at {alarm_time.strftime('%H:%M:%S')}! Time to wake up!")
    play_sound(sound_file)

    snooze = input("👉 Do you want to snooze? (Y/N): ").strip().lower()
    if snooze == "y":
        try:
            snooze_minutes = int(input("Enter snooze time in minutes: "))
            new_time = (datetime.datetime.now() + datetime.timedelta(minutes=snooze_minutes)).time().replace(microsecond=0)
            alarms.append((new_time, False))  # snooze is one-time, not daily
            print(f"😴 Snoozed! New alarm set for {new_time.strftime('%H:%M:%S')}")
            add_history(alarm_time, f"Snoozed ({snooze_minutes} min)")
        except ValueError:
            print("❌ Invalid input, snooze cancelled.")
            add_history(alarm_time, "Dismissed (Invalid Snooze Input)")
    elif repeat_daily:
        # re-schedule for next day
        tomorrow_time = (datetime.datetime.combine(datetime.date.today() + datetime.timedelta(days=1), alarm_time))
        alarms.append((tomorrow_time.time(), True))
        print(f"🔁 Daily alarm will repeat tomorrow at {tomorrow_time.strftime('%H:%M:%S')}")
        add_history(alarm_time, "Rang (Daily Repeated)")
    else:
        print("✅ Alarm dismissed.")
        add_history(alarm_time, "Dismissed")

def alarm_clock(alarms, sound_file):
    print("\n✅ Alarms scheduled:")
    for a, daily in alarms:
        print(f"   - {a.strftime('%H:%M:%S')} {'(Daily)' if daily else ''}")

    while alarms:
        now = datetime.datetime.now().time().replace(microsecond=0)
        due_alarms = [a for a in alarms if a[0] == now]
        for alarm_time, repeat_daily in due_alarms:
            alarms.remove((alarm_time, repeat_daily))
            ring_alarm(alarm_time, alarms, sound_file, repeat_daily)
        time.sleep(1)

if __name__ == "__main__":
    alarms = []

    print("🎶 Alarm Sound Setup")
    sound_choice = input("Do you want to use a custom sound file (.wav/.mp3)? (Y/N): ").strip().lower()
    sound_file = None
    if sound_choice == "y":
        sound_file = input("Enter full path of sound file: ").strip()
        if not os.path.exists(sound_file):
            print("❌ File not found. Using default beep instead.")
            sound_file = None

    while True:
        choice = input(
            "\nChoose option:\n"
            "1) Fixed Time (HH:MM:SS)\n"
            "2) After Hours\n"
            "3) After Minutes\n"
            "4) After Seconds\n"
            "5) Daily Alarm (HH:MM:SS)\n"
            "6) Start all alarms\n"
            "7) Show History\n"
            "8) Exit\n"
            "Enter choice (1-8): "
        )

        if choice == "1":
            alarm_input = input("Enter alarm time (HH:MM:SS): ")
            try:
                set_time = datetime.datetime.strptime(alarm_input, "%H:%M:%S").time()
                alarms.append((set_time, False))
                print(f"✅ Alarm added for {set_time.strftime('%H:%M:%S')}")
            except ValueError:
                print("❌ Invalid time format! Use HH:MM:SS")

        elif choice == "2":
            try:
                hrs = int(input("Enter hours from now: "))
                set_time = (datetime.datetime.now() + datetime.timedelta(hours=hrs)).time().replace(microsecond=0)
                alarms.append((set_time, False))
                print(f"✅ Alarm added for {set_time.strftime('%H:%M:%S')}")
            except ValueError:
                print("❌ Please enter a valid number.")

        elif choice == "3":
            try:
                mins = int(input("Enter minutes from now: "))
                set_time = (datetime.datetime.now() + datetime.timedelta(minutes=mins)).time().replace(microsecond=0)
                alarms.append((set_time, False))
                print(f"✅ Alarm added for {set_time.strftime('%H:%M:%S')}")
            except ValueError:
                print("❌ Please enter a valid number.")

        elif choice == "4":
            try:
                secs = int(input("Enter seconds from now: "))
                set_time = (datetime.datetime.now() + datetime.timedelta(seconds=secs)).time().replace(microsecond=0)
                alarms.append((set_time, False))
                print(f"✅ Alarm added for {set_time.strftime('%H:%M:%S')}")
            except ValueError:
                print("❌ Please enter a valid number.")

        elif choice == "5":
            alarm_input = input("Enter daily alarm time (HH:MM:SS): ")
            try:
                set_time = datetime.datetime.strptime(alarm_input, "%H:%M:%S").time()
                alarms.append((set_time, True))
                print(f"✅ Daily alarm set for {set_time.strftime('%H:%M:%S')} (repeats every day)")
            except ValueError:
                print("❌ Invalid time format! Use HH:MM:SS")

        elif choice == "6":
            if alarms:
                alarm_clock(alarms, sound_file)
            else:
                print("❌ No alarms set yet.")

        elif choice == "7":
            show_history()

        elif choice == "8":
            print("👋 Exiting Alarm Clock. Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please enter 1-8.")
