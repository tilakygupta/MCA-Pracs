def bully_election(processes, initiator):
    print("Process ", initiator," starts election")

    active_processes = [pid for pid in processes if processes[pid]]
    for pid in active_processes:
        if pid > initiator:
            print("Election message sent to: ", pid)
            higher_process = pid

    if not higher_process:
        coordinator = initiator
    else:
        coordinator = max(pid for pid in processes if processes[pid])

    print("Process", coordinator, "becomes the COORDINATOR")

processes = {
    1: True,
    2: True,
    3: True,
    4: False,
    5: True,
    6: True
}

initiator = 2
bully_election(processes, initiator)