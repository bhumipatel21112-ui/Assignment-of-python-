mydict = {
    "name": "Rahul",
    "age": 20,
    "city": "Bareilly"
}

key = input("Enter key to remove: ")

mydict.pop(key)

print("Updated dictionary:", mydict)