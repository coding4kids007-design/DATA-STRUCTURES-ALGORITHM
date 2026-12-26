
class Stack:

    def __init__(self, n):

        self.stack = []
        self.n = n  # Maximum number of elements in the stack

    # Push an element into the stack
    def push(self, k):

        if len(self.stack) < self.n:
            self.stack.append(k)

        else:
            print("The stack is full.")

    # Remove the top element from the stack
    def pop(self):

        if len(self.stack) == 0:
            print("The stack is empty.")

        else:
            self.stack.pop(-1)  # Delete the last element and return it

    # Return the top element
    def top(self):

        if len(self.stack) == 0:
            print("The stack is empty.")

        else:
            return self.stack[-1]

    # Return the size of the stack
    def size(self):

        return len(self.stack)

    # Display the stack
    def display(self):

        print(self.stack)


# Creating a Stack object
s = Stack(3)

s.display()
print(s.size())

s.push(5)
s.display()
print(s.size())

s.push(10)
s.display()
print(s.size())

s.push(15)
s.display()
print(s.size())

s.push(25)
s.display()
print(s.size())

s.pop()
s.display()
print(s.size())

print(s.top())
