# ========================================================
# 1. THE DEFINITION (The Machine)
# ========================================================

# Task 1: Convert individual decimal value to 8-bit binary string
def convert_to_binary(decimal_value):
    eight_bit_binary = [128, 64, 32, 16, 8, 4, 2, 1]
    binary_number = ""
    for i in eight_bit_binary:
        if decimal_value >= i:
            decimal_value = decimal_value - i
            binary_number = binary_number + "1"
        else:
            binary_number = binary_number + "0"
    return binary_number

# Task 2: Convert individual 8-bit binary string to decimal integer
def convert_to_decimal(binary_value):
    binary_number_list = [int(digit) for digit in binary_value]
    eight_bit_binary_list = [128, 64, 32, 16, 8, 4, 2, 1]
    decimal_number = 0
    for bit, value in zip(binary_number_list, eight_bit_binary_list):
        if bit == 1:
            decimal_number += value
    return decimal_number

# Task 3: Convert a full dot-decimal IPv4 address list to a dot-binary string
def convert_ip_to_binary(ipv4_list):
    binary_octets = [convert_to_binary(octet) for octet in ipv4_list]
    return ".".join(binary_octets)

# Task 4: Convert a full dot-binary IP string to a dot-decimal IPv4 string
def convert_binary_to_ip(binary_ip):
    binary_ip_list = binary_ip.split(".")
    decimal_octets = [str(convert_to_decimal(octet)) for octet in binary_ip_list]
    return ".".join(decimal_octets)

# Task 5: Convert Hexadecimal to Binary string
def convert_hex_to_binary(hex_string):
    hex_string = hex_string.upper().replace("0X", "").replace("AX", "").replace("#", "")
    decimal_value = int(hex_string, 16)
    return bin(decimal_value)[2:]

# Task 6: Convert Binary to Hexadecimal string
def convert_binary_to_hex(binary_string):
    decimal_value = int(binary_string, 2)
    return hex(decimal_value)[2:].upper()

# Task 7: Convert Hexadecimal to Decimal
def convert_hex_to_decimal(hex_string):
    hex_string = hex_string.upper().replace("0X", "").replace("AX", "").replace("#", "")
    return int(hex_string, 16)

# Task 8: Convert Decimal to Hexadecimal
def convert_decimal_to_hex(decimal_value):
    return hex(decimal_value)[2:].upper()

# Task 9: Subnetting Engine for Network Analysts
def calculate_subnet(ip_string, cidr_prefix):
    mask_bits = "1" * cidr_prefix + "0" * (32 - cidr_prefix)
    mask_octets_bin = [mask_bits[0:8], mask_bits[8:16], mask_bits[16:24], mask_bits[24:32]]
    subnet_mask_str = ".".join([str(convert_to_decimal(b)) for b in mask_octets_bin])
    
    ip_parts = [int(x) for x in ip_string.split(".")]
    ip_bits = "".join([convert_to_binary(x) for x in ip_parts])
    
    network_bits = "".join(["1" if ip_bits[i] == "1" and mask_bits[i] == "1" else "0" for i in range(32)])
    broadcast_bits = "".join([network_bits[i] if mask_bits[i] == "1" else "1" for i in range(32)])
    
    net_octets_bin = [network_bits[0:8], network_bits[8:16], network_bits[16:24], network_bits[24:32]]
    broad_octets_bin = [broadcast_bits[0:8], broadcast_bits[8:16], broadcast_bits[16:24], broadcast_bits[24:32]]
    
    network_id = ".".join([str(convert_to_decimal(b)) for b in net_octets_bin])
    broadcast_addr = ".".join([str(convert_to_decimal(b)) for b in broad_octets_bin])
    
    return subnet_mask_str, network_id, broadcast_addr

# Task 10: ASCII Text to numbers
def text_to_ascii_modes(text_input):
    decimals = [str(ord(char)) for char in text_input]
    binaries = [convert_to_binary(ord(char)) for char in text_input]
    hexes = [convert_decimal_to_hex(ord(char)) for char in text_input]
    
    return " ".join(decimals), " ".join(binaries), " ".join(hexes)


# ========================================================
# 2. THE MAIN LOOP & INTERACTIVE MENU
# ========================================================

while True:
    print("\n=================== NETWORKING MACHINE ===================")
    print("1. Decimal to Binary           6. Binary to Hexadecimal")
    print("2. Binary to Decimal           7. Hexadecimal to Decimal")
    print("3. IPv4 Address to Binary IP   8. Decimal to Hexadecimal")
    print("4. Binary IP to IPv4 Address   9. Subnet Mask Calculator")
    print("5. Hexadecimal to Binary       10. ASCII Conversion Suite")
    print("0. Exit Program")
    print("==========================================================")

    choice = input("Select an option (0-10): ").strip()
    print("\n" + "="*40)

    if choice == "0":
        print("Shutting down the Machine. Excellent work today!")
        print("="*40)
        break

    elif choice == "1":
        try:
            decimal_val = int(input("Enter decimal number: "))
            print(f"Result (Binary): {convert_to_binary(decimal_val)}")
        except ValueError:
            print("Error: Please enter a valid whole integer.")

    elif choice == "2":
        binary_val = input("Enter binary string: ").strip()
        if all(char in '01' for char in binary_val) and len(binary_val) > 0:
            print(f"Result (Decimal): {int(binary_val, 2)}")
        else:
            print("Error: Input must contain only 0s and 1s.")

    elif choice == "3":
        try:
            ip_in = input("Enter decimal IP (e.g. 192.168.1.1): ").strip()
            list_ip = [int(x) for x in ip_in.split(".")]
            if len(list_ip) == 4 and all(0 <= x <= 255 for x in list_ip):
                print(f"Result (Binary IP): {convert_ip_to_binary(list_ip)}")
            else:
                print("Error: IP must contain 4 octets between 0 and 255.")
        except ValueError:
            print("Error: Invalid characters detected in IP formatting.")

    elif choice == "4":
        bin_ip_in = input("Enter binary IP (separated by dots): ").strip()
        parts = bin_ip_in.split(".")
        if len(parts) == 4 and all(all(c in '01' for c in p) for p in parts):
            print(f"Result (IPv4 Address): {convert_binary_to_ip(bin_ip_in)}")
        else:
            print("Error: Must be 4 octets of binary characters separated by dots.")

    elif choice == "5":
        try:
            hex_in = input("Enter hexadecimal value (e.g. A2 or #FFFD01): ").strip()
            print(f"Result (Binary): {convert_hex_to_binary(hex_in)}")
        except ValueError:
            print("Error: Invalid hexadecimal characters detected.")

    elif choice == "6":
        bin_in = input("Enter binary string to convert to hex: ").strip()
        if all(char in '01' for char in bin_in) and len(bin_in) > 0:
            print(f"Result (Hexadecimal): {convert_binary_to_hex(bin_in)}")
        else:
            print("Error: Input must contain only 0s and 1s.")

    elif choice == "7":
        try:
            hex_in = input("Enter hexadecimal value to convert to decimal: ").strip()
            print(f"Result (Decimal): {convert_hex_to_decimal(hex_in)}")
        except ValueError:
            print("Error: Invalid hexadecimal characters detected.")

    elif choice == "8":
        try:
            decimal_val = int(input("Enter decimal number to convert to hex: "))
            print(f"Result (Hexadecimal): {convert_decimal_to_hex(decimal_val)}")
        except ValueError:
            print("Error: Please enter a valid whole integer.")

    elif choice == "9":
        try:
            target_ip = input("Enter target IP address (e.g. 192.168.1.50): ").strip()
            ip_test = [int(x) for x in target_ip.split(".")]
            prefix = int(input("Enter CIDR prefix length (e.g. 24 for /24): "))
            
            if len(ip_test) == 4 and all(0 <= x <= 255 for x in ip_test) and 0 <= prefix <= 32:
                mask, net_id, bcast = calculate_subnet(target_ip, prefix)
                print(f"\n[SUBNET ANALYSIS FOR {target_ip}/{prefix}]")
                print(f"Subnet Mask:       {mask}")
                print(f"Network ID:        {net_id}")
                print(f"Broadcast Address: {bcast}")
            else:
                print("Error: Check that your IP octets are 0-255 and CIDR is 0-32.")
        except ValueError:
            print("Error: Invalid numeric input formatting for IP or Subnet Prefix.")

    elif choice == "10":
        print("[ ASCII CONVERSION SUITE ]")
        print("A. Convert Plain Text to Numbers (Dec/Bin/Hex)")
        print("B. Convert Space-Separated Decimal Numbers to Text")
        ascii_choice = input("Select mode (A or B): ").strip().upper()
        
        if ascii_choice == "A":
            user_text = input("Enter the plain text string you want to convert: ")
            dec_res, bin_res, hex_res = text_to_ascii_modes(user_text)
            print(f"\nOriginal Text: {user_text}")
            print(f"As Decimal:   {dec_res}")
            print(f"As Binary:    {bin_res}")
            print(f"As Hex:       {hex_res}")
            
        elif ascii_choice == "B":
            user_nums = input("Enter space-separated decimal numbers (e.g., 72 101 108 108 111): ").strip()
            try:
                decoded_output = "".join([chr(int(n)) for n in user_nums.split() if n.isdigit()])
                print(f"\nDecoded Text Output: {decoded_output}")
            except Exception:
                print("Error: Could not decode values. Make sure they are standard valid ASCII integers.")
        else:
            print("Invalid sub-menu option.")

    else:
        print("Invalid selection. Please choose an option from the menu (0-10).")
        
    print("="*40)
    input("\nPress Enter to return to the main menu...")

