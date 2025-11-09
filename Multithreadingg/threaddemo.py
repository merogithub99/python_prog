import threading
import time


def take_out_dog(name):
    print(f"🐶 Taking out the {name}... (started)")
    time.sleep(8)  # simulate the task taking time
    print(f"✅ You finished taking out the {name}")


def take_out_trash():
    print("🗑️ Taking out the trash... (started)")
    time.sleep(4)
    print("✅ Taking the trash out finished")


def get_mail():
    print("📬 Getting the mail... (started)")
    time.sleep(2)
    print("✅ You got the mail")


# create threads
# in thread1 args is a tuple ,since only one args , neeeded to know that is tuple
thread1 = threading.Thread(target=take_out_dog, args=("Jacky",))
thread2 = threading.Thread(target=take_out_trash)
thread3 = threading.Thread(target=get_mail)

# start threads
thread1.start()
thread2.start()
thread3.start()

# wait for all threads to finish
thread1.join()
thread2.join()
thread3.join()

# these join methods waits until all the thread complete their work and execute the rest of the program
# in absence of join the below last line will execute first

print("🎉 All tasks completed!")
