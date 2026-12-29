import os
import time
import threading
from pathlib import Path

done = False
temp1 = r"C:\Users\Administrator\AppData\Local\Temp"
temp2 = r"C:\Windows\Temp"
logs1 = r"C:\Windows\System32\winevt\Logs"
logs2 = r"C:\Windows\Logs"
deleted = 0
skipped = 0
ordner_liste = [temp1, temp2, logs1, logs2]

def cleaner_start():
    while done == False:
        print("Junk is being deleted.     ", end="\r", flush=True)
        time.sleep(1)
        print("Junk is being deleted..    ", end="\r", flush=True)
        time.sleep(1)
        print("Junk is being deleted...   ", end="\r", flush=True)
        time.sleep(1)

def clean_folder(pfad):
    del_count = 0
    skip_count = 0
    for item in os.listdir(pfad):
        full_items = os.path.join(pfad, item)
        try:
            os.remove(full_items)
            del_count += 1
        except PermissionError:
            skip_count += 1
            pass
    return del_count, skip_count
        
            
hintergrund = threading.Thread(target=cleaner_start)
hintergrund.start()
for pfad in ordner_liste:
    d, s = clean_folder(pfad)
    deleted += d
    skipped += s
done = True
hintergrund.join()
print(f"Fertig! Gelöscht: {deleted} | Übersprungen: {skipped}")
time.sleep(2)