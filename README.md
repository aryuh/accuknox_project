# AccuKnox Django Assignment

## Topic 1: Django Signals

### Q1 — Are Django signals synchronous or asynchronous?

**Answer: Synchronous.**

When a signal fires, the caller waits for every receiver to finish before moving on.
To prove this, I put a `time.sleep(2)` inside the receiver. If signals were async,
the caller would return immediately. Instead, it waits the full 2 seconds — confirming
signals are synchronous.

```
Receiver started
(2 second pause)
Receiver finished
```

---

### Q2 — Do signals run in the same thread as the caller?

**Answer: Yes.**

Both the caller and the receiver print `threading.current_thread().name`.
They both output `MainThread` — same thread, confirmed.

```
Caller thread: MainThread
Receiver thread: MainThread
```

---

### Q3 — Do signals run in the same database transaction as the caller?

**Answer: Yes.**

The receiver raises an exception inside `transaction.atomic()`. Since the signal
shares the same transaction, the exception rolls back everything — including the
`save()` that triggered the signal. After the rollback, the object doesn't exist
in the database.

```
Error: Error in signal receiver
# object not found in DB → transaction rolled back
```

---

## Topic 2: Custom Rectangle Class

Located in `rectangle.py`.

The class takes `length` and `width` and is iterable — looping over it yields
`{'length': value}` first, then `{'width': value}`.

```python
rect = Rectangle(10, 5)
for dimension in rect:
    print(dimension)

# {'length': 10}
# {'width': 5}
```

---

## Setup

```bash
pip install django
python manage.py migrate
python manage.py runserver
```
