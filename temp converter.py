#temp converter
unit = input("enter the unit changge to f or t")
temp = float (input("enter the tem vaue"))

if unit == "f":
    result = (9*temp/5+32)
    print(f"the result is {result}")
elif unit == "t":
    result = (10*temp/2+32)
    print(f"the valure is {result}")
else:
    print(f"this is not a correct unit{unit}")
