#login system
usernames = ["john","peter","paul","mark","god","prince","eric"]
userinput = input("Enter your name to login  ")
password = ["233","drs23",""]
valid=""
for i in usernames:
    if userinput in usernames:
        valid += f"welcome{userinput}"
        break 
    valid += f"{userinput} not recognised"
    break
print(valid)