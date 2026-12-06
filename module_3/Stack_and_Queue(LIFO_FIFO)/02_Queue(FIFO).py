from collections import deque 

queue = deque()

def enqueue(element):
    queue.append(element)   

def dequeue():
    remove = queue.popleft()
    return remove

def isempty():
    if len(queue) == 0:
        return True
    else: 
        return False

enqueue(10)
enqueue(20)
enqueue(30)

print(queue)

print(isempty())

dequeue()
dequeue()

print(queue)

dequeue()
print(queue)

print(isempty())
