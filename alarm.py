import time
import datetime
import pygame


def set_alarms(alarm_times):
    print(f"Alarms set for: {', '.join(alarm_times)}")
    sound_file = "alarm1.mp3"
    triggered = set()  # to keep track of alarms that already rang

    while True:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)

        for alarm_time in alarm_times:
            if current_time == alarm_time and alarm_time not in triggered:
                print(f"⏰ Alarm for {alarm_time} - Wake up! 🌅🌄")

                pygame.mixer.init()
                pygame.mixer.music.load(sound_file)
                pygame.mixer.music.play()

                while pygame.mixer.music.get_busy():
                    time.sleep(1)

                triggered.add(alarm_time)  # mark as done

        if len(triggered) == len(alarm_times):
            print("✅ All alarms have finished")
            break

        time.sleep(1)


if __name__ == "__main__":
    print("Enter multiple alarm times in HH:MM:SS format (comma-separated):")
    user_input = input("Example: 07:00:00,07:30:00,08:00:00\n> ")

    # split user input into list of times
    alarm_times = [t.strip() for t in user_input.split(",")]

    set_alarms(alarm_times)
