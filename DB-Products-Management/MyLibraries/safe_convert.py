import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

logging.info("<imported MyLibraries/safe_convert module>")
def input_float(text):
    logging.info("<Called MyLibraries/safe_convert.input_float(text) function>")
    while True:
        try:
            converted_float_value = float(input(text))
        except:
            print("Invalid value type")
        else:
            break

    return converted_float_value

def input_int (text):
    logging.info("<Called MyLibraries/safe_convert.input_int(text) function>")
    while True:
        try:
            converted_int_value = int(input(text))
        except:
            print("Invalid value type")
        else:
            break

    return converted_int_value

def input_str (text):
    logging.info("<Called MyLibraries/safe_convert.input_str(text) function>")
    str_value = input(text)
    return str_value

def input_int_list(text):
    logging.info("<Called MyLibraries/safe_convert.input_int_list(text) function>")
    csv_list = input(text) #CSV - Comma Separated Values
    numbers = []

    for num in csv_list.split(","):
        try:
            numbers.append(int(num.strip()))
        except ValueError:
            print(f"Skipping invalid value: {num.strip()}")

    return numbers
