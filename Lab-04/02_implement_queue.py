queue = []

# Enqueue 
queue.append(10)
queue.append(20)
queue.append(30)

print("Queue:",queue)

# Dequeue
x = queue.pop(0)
print("Removed:",x)

# Front Element
print("Front Element:",queue[0])

# Check empty 
if len(queue)==0:
    print("Queue is empty")
else:
    print("Queue is not empty")
    