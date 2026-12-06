stack = []

def push(element):
    stack.append(element)
    

def pop():
    remove = stack.pop()
    return remove

def peek():
    return stack[-1]


push(54)
push("sdfa")
push(54.5)

print(stack)

print(pop())
print(stack)
print(peek())
