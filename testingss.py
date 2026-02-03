import os


def calculator():  # loads variables from .env file
    
    FNUMBER = int(os.getenv('FNUMBER'))
    SNUMBER = int(os.getenv('SNUMBER'))
    
    # Convert to numbers (int or float)
   
    def add(FNUMBER, SNUMBER):
        return FNUMBER + SNUMBER

    def subtract(FNUMBER, SNUMBER):
        return FNUMBER - SNUMBER

    def multiply(FNUMBER, SNUMBER):
        return FNUMBER * SNUMBER
    def divide(FNUMBER, SNUMBER):
        if SNUMBER == 0:
            return "Error: Division by zero"
        return FNUMBER / SNUMBER

    print("Add:", add(FNUMBER, SNUMBER))
    print("Subtract:", subtract(FNUMBER, SNUMBER))
    print("Multiply:", multiply(FNUMBER, SNUMBER))
    print("Divide:", divide(FNUMBER, SNUMBER))

if __name__ == "__main__":
    calculator()
