import time 
print("Do you like 67 or 41 more?")
decision = input("Enter 67 or 41:")
if decision == "41":
    print("Looks like you like 41! ")
    for i in range(2500):
        time.sleep(0.2)
        print("41")
        time.sleep(0.2)
        print("goons")
else:
    print("Looks like you like 67!")
    for i in range(2500):
        time.sleep(0.2)
        print("Mason")
        time.sleep(0.2)
        print("Mustard")
