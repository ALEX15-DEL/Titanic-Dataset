from collections import deque

queue = deque()

# Enqueue elements
queue.append(10)
queue.append(20)
queue.append(30)

print("Queue:", queue)

# Dequeue an element
queue.popleft()

print("Updated queue:", queue)

# View front element
print("Front:", queue[0])