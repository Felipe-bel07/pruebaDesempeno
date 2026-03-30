def positive_integer(message):
    """
    Asks the user for a number and validates that it is
    an integer and not negative.
    
    Parameters:
        message (str): Message shown to the user.
    
    Returns:
        int: A valid positive integer entered by the user.
    """
    is_valid = True 
    while is_valid:
        try:
            user_input = int(input(message))
            if user_input < 0:
                print("The number cannot be negative.")
            else:
                return user_input
        except ValueError:
            print("Please enter a valid integer.")

def not_blank(message): 
    """
    Asks the user for a text and validates that it is not blank.

    Parameters:
        message (str): Message shown to the user.

    Returns:
        str: A non-empty text entered by the user.
    """
    is_blank = True
    while is_blank:
        text = input(message).strip()
        if not text:
            print("The value entered cannot be blank.")
        else:
            return text

def not_negative(message): 
    is_negative = True
    while is_negative:
        try:
            number = float(input(message))
            if number < 0:
                print("The number cannot be negative. Please try again.")
        except ValueError:
            print("Please enter a valid number.")
        is_negative = False
    return number