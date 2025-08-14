def kilometers_converter():
    kilometers= float(input("enter kilometers"))
    miles= kilomiters*0.621371
    print(f"{kilometers} km = {miles:.2f} miles")
def temp_converter():
    temp_c=float(input("Enter celsius: "))
    temp_f=(temp_c * 9/5) +32
    print(f"{temp_c} c = {temp_f:.1f}F")

def Discount_calculation():
    cost= float(input('Enter the cost '))
    if cost > 100:
        final = cost * 0.8
    elif cost >= 50:
        final= cost*0.9
    else:
        final = cost  
    print(f"Discounted cost : MK {final:.2f}")    

def main():
    print("welcome to smart tools!") 
    print("1. kilometers to miles converter")
    print("2. Temperature converter (C to F)")
    print("3. Shop Discount calculator")

    choice = input("choose an option(1-3):")
    if choice =="1":
        kilomiters_converter()
    elif choice =="2":
        temp_converter()
    elif choice =="3":
        calculate_discount()
    else:
        print("invalid cohoice. Try again,")

main()         