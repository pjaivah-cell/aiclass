# creating dictionary
contact_book ={
    "alice":"123-456-7890",
    "liam":"987-654-3210",
    "olivia":"55-55-5555",
    "noah":"444-444-4444",
}
contact_book["paul"] ="9825295959"
contact_book["prince"] ="098765434"

# accessing dictionary
# using square bracket 
print(contact_book["paul"])

#using get methon
print(contact_book.get("godi","not found"))

#updating dictionary
contact_book["paul"] = "5799777666"
#removing item n dictionary 
contact_book.pop("olivia")
print(contact_book)

#updating dictionary
contact_book["dangote"] = "8756342"
#removing item in dictionary
contact_book.pop("liam")
print(contact_book)


menu = {"pizza":12.99,"salad":6.99,"fish":10.99}
#updating dictionary
menu["salad"] = "6.99"
#removing item in dictionary
menu.pop("salad")
print(menu)

#looping throuh a dictionary

#loop through keys
for item in contact_book .keys():
    print(item)

# loop through values 
for phone_num in contact_book.values():
    print(phone_num)


#loop through key_values pairs
for item, phone_num in contact_book.items():
    print(f"{item}: {phone_num}")
 
     
     
