import os

def  clear():
    """
    This funtion clean the user's terminal for a cleaner viewn while running the program. 
    
    Parameters:
        None
    
    Returns:
        None.
    """
    
    name = os.name 
    if name != "nt":
        os.system("clear")
    else:
        os.system("cls")