def cristian(server_time,t0,t1):
    rtt = t1-t0
    estimated_time = server_time + (rtt/2)
    return estimated_time

t0 = 100.0
t1 = 105.0
server_time = 102.0

print("Request Time:", t0)
print("Response Time:", t1)
print("Server Time:", server_time)

estimated = cristian(server_time,t0,t1)
print("Sync Time:", estimated)