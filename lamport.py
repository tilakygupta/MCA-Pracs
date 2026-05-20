queue = []

def request_cs(timestamp, pid):
    queue.append((timestamp,pid))
    queue.sort()

    print("Process ", pid , " takes the CS at time ", timestamp)

def release_cs(timestamp, pid):
    queue.pop(0)
    print("Process ", pid , " releases the CS")

request_cs(1,1)
request_cs(2,3)

if queue[0][1] == 1:
    print("Process 1 enters the CS")
    release_cs(1,1)

