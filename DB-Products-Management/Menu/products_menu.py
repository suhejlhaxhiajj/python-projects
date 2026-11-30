import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

from Cache import products_management
from MyLibraries import safe_convert
logging.info("<imported Menu/products_menu module>")

def display_options():
    logging.info("<Called Menu/products_menu.display_options() function>")
    print("============================================================")
    print("1. SHOW Products")
    print("2. SHOW Product")
    print("3. CREATE Product")
    print("4. UPDATE product")
    print("5. DELETE product")
    print("6. DELETE products")
    print("0. EXIT")
    print("============================================================")

def display_product():
    logging.info("<Called Menu/products_menu.display_product() function>")
    display_products()
    product_id = safe_convert.input_int("Jepni ID e produktit qe deshironi ti shfaqni te dhenat: ")
    products_management.display_product(product_id)

def display_products():
    logging.info("<Called Menu/products_menu.display_products() function>")
    print("===== Products DATA =====")
    products_management.display_products()

def create_new_product():
    logging.info("<Called Menu/products_menu.create_new_product() function>")
    print("CREATE New Product")
    new_name = safe_convert.input_str("name: ")
    new_price = safe_convert.input_int("price: ")
    new_quantity = safe_convert.input_float("quantity: ")
    product_id = products_management.insert_new_product(new_name, new_price, new_quantity)
    print(f"Produkti u krijua me ID: {product_id}!")

def delete_product_by_name():
    logging.info("<Called Menu/products_menu.delete_product_by_name() function>")
    print("DELETE PRODUCT BY NAME")
    product_name = safe_convert.input_str("Jepni EMRIN e produktit qe deshironi te fshini: ")
    is_deleted = products_management.delete_product_by_name(product_name)
    if is_deleted:
        print(f"Produkti me emer: {product_name}, u fshi me sukses!")
    else:
        print(f"Produkti me emrin: {product_name}, nuk u gjet!")

def delete_product_by_id():
    logging.info("<Called Menu/products_menu.delete_product_by_id() function>")
    print("DELETE PRODUCT BY ID")
    product_id = safe_convert.input_int("Jepni ID e produktit qe deshironi te fshini: ")
    is_deleted = products_management.delete_product_by_id(product_id)
    if is_deleted:
        print(f"Produkti me id: {product_id}, u fshi me sukses!")
    else:
        print(f"Produkti me ID: {product_id}, nuk u gjet!")

def delete_product():
    logging.info("<Called Menu/products_menu.delete_product() function>")
    print("DELETE PRODUCT")
    display_products()
    option = safe_convert.input_int("shtyp 1 per te fshire sipas emrit, shtyp 2 per te fshire sipas ID-s:")
    if option == 1:
        delete_product_by_name()
    else:
        delete_product_by_id()
    display_products()

#DELETE PRODUCTS options -> push the id-s into list, and delete in bulk
def delete_products():
    logging.info("<Called Menu/products_menu.delete_products() function>")
    print("DELETE PRODUCTS")
    display_products()
    product_ids = safe_convert.input_int_list("Jepni ID-t e produkteve qe deshironi te fshini, duke i ndare me presje: ")

    total_deleted_products = products_management.delete_products_by_id(product_ids)
    print(f"U fshine {total_deleted_products}/{len(product_ids)} produkte")
    display_products()

def update_product():
    logging.info("<Called Menu/products_menu.update_product() function>")
    print("UPDATE Product")
    display_products()
    product_id = safe_convert.input_int("Jepni ID e produktit qe deshironi te beni update: ")
    if products_management.product_exist(product_id):
        products_management.display_product(product_id)
        updated_name = safe_convert.input_str("name: ")
        updated_price = safe_convert.input_float("price: ")
        updated_quantity = safe_convert.input_float("quantity:")
        is_updated = products_management.update_product_by_id(product_id, updated_name, updated_price, updated_quantity)
        if is_updated:
            print(f"Produkti me id: {product_id} u modifikua me sukses!")
            products_management.display_product(product_id)
        else:
            print(f"Produkti me id: {product_id} nuk u modifikua")
    else:
        print(f"Produkti me id: {product_id} nuk egziston")