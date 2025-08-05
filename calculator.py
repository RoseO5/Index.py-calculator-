def basic_calc():
    operators= ["+", "-", "*", "/"]
    print(f"operators: {operators}")
    while True:
        while True:
            try:
                num1 = float(input("Enter first number: "))
                break
            except ValueError:
                print("Enter a valid number (Integer or Float)")
 
        while True:
            operator = input("choose an operator (+ or - or * or /): ")
            if operator in operators:
                break
            else:
                print("input a valid operator")
    
        while True:
            try:
                num2 = float(input("Enter second number: "))
                break
            except ValueError:
                print("Enter a valid number (Integer or Float)")
    
        if operator == "+":
            answer = num1 + num2
        elif operator == "-":
            answer = num1 - num2
        elif operator == "*":
            answer = num1 * num2
        elif operator == "/":
            while True:
                
                if num2 != 0:
                    answer = num1 / num2
                    break
                else:
                    print("Error! Division by zero.")
                try:
                    num2 = float(input("Re-enter second number: "))
                except ValueError:
                    print("Enter a valid number.")
    
        print(f"{num1} {operator} {num2} = {answer}")
    
        while True:
            again = input("Do you want to perform another calculation? (yes/no): ").strip().lower()
            if again == "yes":
                break
            elif again == "no":
                print("Calculator closed. Goodbye!")
                return
            else:
                print("Invalid input. Please type 'yes' or 'no'.")
 
basic_calc()
