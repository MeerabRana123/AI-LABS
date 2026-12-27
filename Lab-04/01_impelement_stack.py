# # Implement Stack using Python 
# stack =[]

# # push
# stack.append(10)
# stack.append(20)
# stack.append(30)

# print("Stack:",stack)
# x=stack.pop()
# print("Removed",x)

# print("Top Element:",stack[-1])

# # Check empty 
# if len(stack) == 0:
#     print("Stack is empty")
# else:
#     print("Stack is not empty")


# use stack and take string from user and revrse it 

stack=[]
string = input("Enter string:")
for ch in string:
    stack.append(ch)
    
reverse=""

while len(stack)>0:
        reverse = reverse + stack.pop()

print("Reversed string:",reverse)