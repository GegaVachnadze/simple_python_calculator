while True:
    try:
        first_num_1 = float(input("Enter First number : "))
        second_num_2 = float(input("Enter Second number : "))
        operation = input("Choose one of them (+,-,*,/): ")

        if operation == "+":
            answer = first_num_1 + second_num_2
            
            print(int(answer))
            break
        elif operation == "-":
            answer = first_num_1 - second_num_2
            
            print(int(answer))
            break
        elif operation == "*":
            answer = first_num_1 * second_num_2
            
            print(int(answer))
            break
        elif operation == "/":
            answer = first_num_1 / second_num_2
            print(int(answer))
            break

        else:
            print("Please choose operations: (+,-,/,*)")
            continue
        
    
    except (ValueError,ZeroDivisionError):
        print("Error: Invalid input or division by zero!")
        continue

