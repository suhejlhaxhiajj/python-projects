from FileProcessing import products_db_file

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

logging.info("<imported Cache/products_data module>")
# #1. ne fillim krijojme 4 lista bosh (sepse do te mbushen me te dhenat qe ndodhen ne file.
logging.info("<created empty lists: product_ids, product_names, product_prices, product_quantities>")
product_ids = []
product_names = []
product_prices = []
product_quantities = []

# Ky funksion na mundeson boshatisjen e listave, i cili do na nevojitet cdo here perpara se te rilexojme te dhenat nga file
def clear_data():
    logging.info("<Called Cache/products_data.clear_data() function>")
    global product_ids, product_names, product_prices, product_quantities
    product_ids.clear()
    product_names.clear()
    product_prices.clear()
    product_quantities.clear()

def load_data():
    logging.info("<Called Cache/products_data.load_data() function>")
    #Gjithmone perpara se te bejme READ, duhet te bejme clear (te boshatisim listat) ne menyre qe t'mos kemi dublikime
    clear_data()
    products_db_file.readDataFromFile(product_ids, product_names, product_prices, product_quantities)
    logging.info("Data Loaded Succesfully")

def save_data():
    logging.info("<Called Cache/products_data.save_data() function>")
    products_db_file.writeDataToFile(product_ids, product_names, product_prices, product_quantities)
    logging.info("Data Saved Succesfully")

#ACTIVATE THIS FUNCTIONS, to load the data automatically when we are using this module
load_data()