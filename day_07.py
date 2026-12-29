a = [1, 2, 3]
b = a [:]
a.append(4)
print(b)

# import time

# def format_time(elapsed):
#     hours = int(elapsed // 3600)
#     minutes = int((elapsed % 3600) // 60)
#     seconds = int(elapsed % 60)
#     milliseconds = int((elapsed - int(elapsed)) * 100)
#     return f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"

# print("Press Enter to start the stopwatch")
# input()
# start_time = time.time()
# print("Stopwatch started...\n(Press Ctrl+C to stop)\n")

# try:
#     while True:
#         elapsed = time.time() - start_time
#         print(f"\rTime Elapsed: {format_time(elapsed)}", end="")
#         time.sleep(0.05)
# except KeyboardInterrupt:
#     total_time = time.time() - start_time
#     print(f"\nStopwatch stopped.\nTotal Time: {format_time(total_time)}")

# Output:
# [1, 2, 3]
#
# Explanation:
# a[:] creates a shallow copy of the list. b is a separate list, so
# appending 4 to a does not change b. The stopwatch example below is
# commented out, so it does not run.
