from Cache.products_data import product_ids, product_names, product_prices, product_quantities, save_data

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

logging.info("<imported Cache/products_utils module>")

def delete_row(row_index):
    logging.info("<Called Cache/products_utils.delete_row(row_index) function>")
    global product_ids, product_names, product_prices, product_quantities
    product_ids.pop(row_index)
    product_names.pop(row_index)
    product_prices.pop(row_index)
    product_quantities.pop(row_index)
    save_data()

def update_row(row_index, product_name, product_price, product_quantity):
    logging.info("<Called Cache/products_utils.update_row(row_index, product_name, product_price, product_quantity) function>")
    global product_names, product_prices, product_quantities
    product_names[row_index] = product_name
    product_prices[row_index] = product_price
    product_quantities[row_index] = product_quantity
    save_data()

def find_index_by_id(product_id):
    logging.info("<Called Cache/products_utils.find_index_by_id(product_id) function>")
    for i in range(len(product_ids)):
        if product_ids[i] == product_id:
            return i
    else:
        return None

def find_index_by_name(product_name):
    logging.info("<Called Cache/products_utils.find_index_by_name(product_name) function>")
    for i in range(len(product_names)):
        if product_names[i] == product_name:
            return i
    else:
        return None

def product_exist(product_id):
    logging.info("<Called Cache/products_utils.product_exist(product_id) function>")
    for i in range(0, len(product_ids)):
        if product_ids[i] == product_id:
            return True
    else:
        return False

def generate_next_id():
    logging.info("<Called Cache/products_utils.generate_next_id() function>")
    last_index = len(product_ids) - 1
    last_id = product_ids[last_index]
    new_next_id = last_id + 1
    return new_next_id

def display_row(product_index):
    logging.info("<Called Cache/products_utils.display_row(product_index) function>")
    print(f"{product_ids[product_index]}  {product_names[product_index]}   {product_prices[product_index]}   {product_quantities[product_index]}")

def display_rows():
    logging.info("<Called Cache/products_utils.display_rows() function>")
    for i in range(len(product_ids)):
        display_row(i)

def products_are_empty():
    logging.info("<Called Cache/products_utils.products_are_empty() function>")
    if len(product_ids) == 0:
        return True
    else:
        return False

def insert_new_row (product_id, product_name, product_price, product_quantity):
    logging.info(f"<Called Cache/products_utils.insert_new_row(product_id, product_name, product_price, product_quantity) function>")
    #exp3: add new product
    global product_ids, product_names, product_prices, product_quantities
    # per te shtuar nje produkt te ri, nuk na intereson indexi, pasi do e shtojme direkt ne fund me append

    product_ids.append(product_id)
    product_names.append(product_name)
    product_prices.append(product_price)
    product_quantities.append(product_quantity)
    save_data()  # SAVE THE CHANGES INTO DbFiles