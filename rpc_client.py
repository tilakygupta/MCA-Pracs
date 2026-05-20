import xmlrpc.client

proxy = xmlrpc.client.ServerProxy("http://localhost:8000")

print("Addition: ",proxy.add(6,2))
print("Subtraction: ",proxy.subtract(6,2))
print("Multiplication: ",proxy.multiply(6,2))
print("Division: ",proxy.divide(6,2))