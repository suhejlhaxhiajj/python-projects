from MyLibraries import safe_convert
from Menu import products_menu
import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

logging.info("<opened main module>")
#@TODO USE BREAKPOINTS

def main():
    logging.info("<Called main.main() function>")
    print("Welcome")
    while True:
        products_menu.display_options()
        option = safe_convert.input_int("option: ")
        match option:
            case 1:
                products_menu.display_products()
            case 2:
                products_menu.display_product()
            case 3:
                products_menu.create_new_product()
            case 4:
                products_menu.update_product()
            case 5:
                products_menu.delete_product()
            case 6:
                products_menu.delete_products()
            case 0:
                break
            case _:
                print("incorrect command")

    print("Bye")

        #@TODO add options for Manager(hire/fire Employees) / Economist (pay salaries / etj...)

# The program starts here!
if __name__ == "__main__":
    main()