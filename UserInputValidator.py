class UserInputValidator:
    def __init__(self, input_list: list[str]):
        # Using a simple setup instead of proper set&get methods, to save space.
        self._input_list = input_list
        self._clean_list = [] # Used for the valid integers

    # Keeping this method private as it should not be called on its own; only as part of the validation method.
    def __print_validation_message(self, clean_list: list[str]) -> None:
        print(f"Validation complete. Found {len(clean_list)} valid positive integers.")

    def validate_positive_integers(self) -> list[str]:
        
        for string in self._input_list:
            # Verify that each item is a string and a positive integer. Skip 0's as they technically aren't positive.
            # This will ignore input in the int format, as the task specified string.
            if isinstance(string, str) and string.isdigit() and int(string) > 0:
                self._clean_list.append(string)

        # Calling the message printing here.
        self.__print_validation_message(self._clean_list)

        return self._clean_list
