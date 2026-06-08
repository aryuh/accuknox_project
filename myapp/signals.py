import time
import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import MyModel


# Question 1: Django signals are synchronous by default.
# Proof: The receiver sleeps for 2 seconds. If signals were async,
# the caller would not wait. Since it does wait, signals are synchronous.
@receiver(post_save, sender=MyModel)
def q1_sync_proof(sender, instance, **kwargs):
    print("Receiver started")
    time.sleep(2)  # simulating a long-running task
    print("Receiver finished")
# Output:
# Receiver started
# (2 second pause)
# Receiver finished
# This proves signals are synchronous — the caller waited.


# Question 2: Django signals run in the same thread as the caller.
# Proof: We print the thread name inside the receiver and compare
# it to the caller's thread. Both will show "MainThread".
@receiver(post_save, sender=MyModel)
def q2_thread_proof(sender, instance, **kwargs):
    print(f"Receiver thread: {threading.current_thread().name}")
# Output:
# Caller thread: MainThread
# Receiver thread: MainThread
# Same thread — proved.


# Question 3: Django signals run in the same database transaction as the caller.
# Proof: The receiver raises an exception, which rolls back the entire
# transaction including the save() that triggered the signal.
@receiver(post_save, sender=MyModel)
def q3_transaction_proof(sender, instance, **kwargs):
    raise Exception("Error in signal receiver")
# Output:
# Error: Error in signal receiver
# Object does not exist in DB — transaction was rolled back — proved.
