def rgb_hex():
    invalid_msg = "Invalid value entered"

    red = int(input("Enter the value for red(R): "))
    if red > 255 or red < 0:
        print(invalid_msg)
        return

    green = int(input("Enter the value for Green(G): "))
    if green > 255 or green < 0:
        print(invalid_msg)
        return

    blue = int(input("Enter the value for Blue(B): "))
    if blue > 255 or blue < 0:
        print(invalid_msg)
        return

    val = (red << 16) + (green << 8) + blue
    print(f"{hex(val)[2:].upper()}")


def hex_rgb():
    invalid_msg = "Invalid value entered"

    hex_val = input("Enter a hexadecimal value: ")
    if len(hex_val) != 6:
        print(invalid_msg)
        return
    else:
        hex_val = int(hex_val, 16)

    two_hex_digits = 2 ** 8

    blue = hex_val % two_hex_digits
    hex_val = hex_val >> 8

    green = hex_val % two_hex_digits
    hex_val = hex_val >> 8

    red = hex_val % two_hex_digits

    print(f"Red: {red} Green: {green} Blue: {blue}")


def convert():
    while True:
        option = input("Enter 1 to convert RGB to HEX. Enter 2 to convert HEX to RGB. Enter X to Exit: ")
        
        if option == "1":
            print("RGB to Hex...")
            rgb_hex()
        
        elif option == "2":
            print("Hex to RGB...")
            hex_rgb()
        
        elif option.lower() == "x":
            break
        
        else:
            print("Error.")


convert()
