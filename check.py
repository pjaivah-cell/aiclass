points=float(input("Enter your point"))

def check_point():
    if points <=36:
        return f"you have passed with {points} points"
    else:
        return f"you have passed with {points} point"

result=check_point()

print(result) 


