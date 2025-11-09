import threading
import time


def take_out_dog():
    time.sleep(8)
    print("you finish taking out the dog")
    


def take_out_trash():
    time.sleep(4)
    print("taking the trash out finished ")


def get_mail():
    time.sleep(2)
    print("you got the mail ")


# take_out_dog()
# take_out_trash()
# get_mail()


thread1 = threading.Thread(target=take_out_dog)
thread1.start()
thread2 = threading.Thread(target=take_out_trash)
thread2.start()

thread3 = threading.Thread(target=get_mail)
thread3.start()
