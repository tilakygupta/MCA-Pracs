def bully_election(processes, initiator):
    print("Process ", initiator, " starts election")

    active_processes = [pid for pid in processes if processes[pid]]
    for pid in active_processes:
        if pid > initiator:
            print("Election message sent to Process", pid)
            higher_process = True

        # If no higher process exists
    if not higher_process:
        coordinator = initiator
    else:
        coordinator = max(pid for pid in processes if processes[pid])

    print("Process", coordinator, "becomes the COORDINATOR")

processes = {
        1: True,
        2: True,
        3: False,
        4: True,
        5: False
    }

initiator = 1

bully_election(processes, initiator)