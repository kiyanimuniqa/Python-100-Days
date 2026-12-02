#To check the exact time:
import time

current_time = time.localtime()
formatted = time.strftime("%B %d, %Y - %H:%M:%S", current_time)
print(formatted)  # Output example: December 03, 2026 - 01:36:00



#Stop Watch: To check the time at how much at the time the work is done
import time

start = time.perf_counter()

print("Processing...")
time.sleep(2)  # Pauses for 2 seconds
print("Done!")

end = time.perf_counter()
print(f"Elapsed time: {end - start:.2f} seconds")

