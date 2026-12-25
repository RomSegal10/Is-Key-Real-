def get_value(Dictionary, Key):
    return Dictionary.get(Key, "Key not found") 

Car_Attributes = {"type": "Ford", "model": "Mustang", "year": "1960"}
Key = input("Enter a key: ")
print(get_value(Car_Attributes, Key))