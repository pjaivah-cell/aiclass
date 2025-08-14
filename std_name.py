#login system
usernames = ["john","peter","paul","mark","god","prince","eric"]
userinput = input("Enter your name to login")
for i in usernames:
      if i == userinput:
            print(f"welcom{userinput}")
      print(f"{userinput} not recognised")