import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

#ne fillim deklarojme variablat constante
PRODUCTS_FILE_PATH = "./DbFiles/products_db.csv"
PRODUCTS_FILE_HEADER = "id,products,prices,quantities\n" #@todo MAKE IT DYNAMIC / extract firs line of the file
logging.info("<imported FileProcessing/products_db_file module>")

def readDataFromFile(product_ids, product_names, product_prices, product_quantities):
    logging.info("<Called FileProcessing/products_db_file.readDataFromFile(product_ids, product_names, product_prices, product_quantities) function>")
    # open file with "r" manipulateFile mode
    f = open(PRODUCTS_FILE_PATH, "r")
    next(f) #anashkalo rrjeshtin e pare, dhe shko tek rrjeshti i dyte
    content = f.read() #lexo te gjtihe kontent-in e file-t
    # print(content)
    rows = content.split("\n") #ndaje kontent-in e file-t ne rrjeshta te vecanta
    # print(rows) #printo rrjeshtat e extract-uara nga file.

    #iteto te gjithe rrjeshtat e file-s, nje nga nje, ne menyre qe te extractojme te dhenat e cdo rrjeshti
    for row in rows:
        # nese arrijme tek rrjeshti i fundit, dhe ai eshte bosh, ath anashkaloje ate, seeshte eshte thjeshte \n (new line extra)
        if len(row) == 0: #ky eshte ne rastin qe rrjeshti i fundit eshte bosh
            break

        # printojme te dhenat e ketij rrjeshti
        # print(row)

        # ndajme te dhenat e ketij rrjeshti (sipas presjes)
        rows_values = row.split(",")

        #printojme te gjitha vlerat e extractuara nga ky rrjesht
        # print(rows_values)

        # marrim cdo vlere te ketij rrjeti, duke ditur pozitionet e tyre ne liste (0-id / 1-name / 2-price/3-quantity)
        #@TODO use try-except to protect the convertation from craching the application
        id = int(rows_values[0])
        name = rows_values[1]
        price = float(rows_values[2]) # gjate kohes qe extract-ojme vleren, kujdesimi qe ajo vlere te jete e konvertuar ne tipin e duhur te varibalit (string -> nr me presje)
        quantity = float(rows_values[3])

        #TODO - shto try-catch per te shmangur crash-in e programit ne rast se kemi konvertime te pasakta

        # te gjitha vlera e extract-uara dhe konvertuara, i shtojme nje nga nje ne listat boshe qe kmei krijuar ne fillim te programit.
        # print(id)
        product_ids.append(id)
        product_names.append(name)
        product_prices.append(price)
        product_quantities.append(quantity)
    #ne fund duhet te mbyllim aksesimn e file-t, ne menyre qe ti japim mundesi aplikacioneve te tjera ta aksesojne ate
    f.close()

def writeDataToFile(product_ids, product_names, product_prices, product_quantities):
    logging.info("<Called FileProcessing/products_db_file.writeDataToFile(product_ids, product_names, product_prices, product_quantities) function>")
    # tani ripahim perseri file-n e produkteve, ne menure qe te mbishkruajme statusin e produkteve te reja.
    f = open(PRODUCTS_FILE_PATH, "w")

    #hapja behet me metoden "w", => "write" shkim/mbishkrim/burn
    # print("======================GENERATED DATA")

    # ne fillim shtojme headerin e filet, sic e morem ne file-n fillestar
    f.write(PRODUCTS_FILE_HEADER) #write header

    #perdorim nje cikel/loop per te iteruar te gjithe te dhenat e produkteve
    for i in range(len(product_ids)):
        #produktet duhet ruajtur ne formatin e meposhtem: id,name,price,quantity\n
        # f.write("1,water,125,10\n") #example

        #per te gjeneruar formatin e deshiruar, kombinojme printimin e vlerave dhe bashkimin e tyre si string...
        f.write(f"{product_ids[i]},{product_names[i]},{product_prices[i]},{product_quantities[i]}\n")

    #ne fund duhet te mbyllim aksesimn e file-t, ne menyre qe ti japim mundesi aplikacioneve te tjera ta aksesojne ate
    f.close()

#@TODO create appendToFile function