from UserInputValidator import UserInputValidator

# Setting up list variables for the instances to use. It's more readable than passing the lists directly to the intances.
list1 = ["2", "-9", "13", "0", "76", "1098", "-236"]
list2 = ["Tadaa", "3", 7.0, "-8", 13, "42"] # Adding some bad data to this one, to show that the method can handle it.

# Create two validator instances.
validator1 = UserInputValidator(list1)
validator2 = UserInputValidator(list2)

# Call the methods on the validators.
print(validator1.validate_positive_integers())
print(validator2.validate_positive_integers())

# Add pi to extra.txt, a separate file.
# Have to include the folder name to place it correctly so it can be properly ignored.
with open("PSD Task 5/extra.txt", 'w') as file:
        file.write("3.141592653589")