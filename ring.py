def ring_election(processes, initiator):

    print("Process", initiator, "starts election")

    active_processes = []

    # Ring message passing
    for pid in processes:
        if processes[pid]:
            print("Process", pid, "passes message")
            active_processes.append(pid)

    # Highest active process becomes coordinator
    coordinator = max(active_processes)

    print("Process", coordinator, "becomes the COORDINATOR")


# Process status
processes = {
    1: True,
    2: True,
    3: False,
    4: True,
    5: False
}

initiator = 2

ring_election(processes, initiator)