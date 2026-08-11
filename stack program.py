max=5
stack=[]
def push():
    if len(stack)==max:
        print("stack is overflow cannot insert element")
    else:
        value=int(input("enter value to push:"))
        stack.append(value)
        print(value,"inserted successfully")
def pop():
    if len(stack)==0:
        print("stack underflow no elements to delete")
    else:
        removed=stack.pop()
        print("deleted element:",removed)
def display():
    if len(stack)==0:
        print("stack is empty:")
    else:
        print("stack elements are:")
        for i in reversed(stack):
            print(i)
while True:
    print("\n--STACK OPERATIONS---")
    print ("1.push")
    print ("2.pop")
    print ("3.display")
    print ("4.exit")
    choice=int(input("enter your choice:"))
    if choice==1:
        push()
    elif choice==2:
        pop()
    elif choice==3:
        display()
    elif choice==4:
        print("existing program")
        break
else:
    print("invalid choice")
                
            
            
            