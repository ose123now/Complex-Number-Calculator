import functions

while True:
    print(
        """Enter "a" to convert from polar form to cartesian form of complex numbers
    Enter "b" to convert from cartesian form of complex numbers to polar form
    Enter "c" to calculate any power operation of polar forms
    Enter "d" to convert from cartesian or polar form to exponential form of polar forms
    Enter "exit" to quit the program"""
    )

    task = input("> ").strip().lower()

    if task == "exit":
        print("Goodbye!")
        break

    if task == "a":
        while True:
            try:
                values1 = functions.input_values1()  # Input polar form values
                values2 = functions.x_and_y_calculation(values1[0], values1[1])  # Convert to Cartesian
                functions.y_sign(values2[0], values2[1])  # Display result
                break
            except ValueError:
                print("Please enter valid numbers!")

    elif task == "b":
        while True:
            try:
                values1 = functions.input_values2()  # Input Cartesian values
                values2 = functions.r_and_theta_calculation(values1[0], values1[1])  # Convert to polar
                functions.degrees(values2[1], values2[0])  # Display result
                break
            except ValueError:
                print("Please enter valid numbers!")

    elif task == "c":
        while True:
            try:
                values2 = functions.check_form()
                values3 = functions.power_calculation(values2[0], values2[1])  # Calculate power
                functions.degrees(values3[1], values3[0])  # Display polar result
                values4 = functions.x_and_y_calculation(values3[0], values3[1])  # Convert back to Cartesian
                functions.y_sign(values4[0], values4[1])  # Display Cartesian result
                break
            except ValueError:
                print("Please enter valid numbers!")

    elif task == "d":
        while True:
            try:
                values2 = functions.check_form()
                functions.others_to_exponential_form(values2[0], values2[1])
                break
            except ValueError:
                print("Please enter valid numbers")

    else:
        print("Invalid task entered. Please enter 'a', 'b', 'c' or 'd' to perform an operation.")
