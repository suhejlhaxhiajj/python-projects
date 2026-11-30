ALGORITMI I MODIFIKIMIT TE NJE FILE (Database)

PSEUDOCOD

1. INICIALIZIMI I LISTAVE (krijimi i listave boshe)
    #listat e krijuara jane lista paralele, qdmth, cdo vlere e indexit te nje liste, lidhet ne menyre paralele me vleren e te njejtit index me listen tjeter
    names = []
    prices = []
    ...

2. READ FROM FILE (OPEN => READ => SPLIT => EXTRACT => CONVERT => APPEND into LISTS => CLOSE)
    1. OPEN FILE with name "x.csv", with "r" (read mode)
    2. Go To Next Line (anashkalo leximin e ROW1 - meqe eshte header dhe nuk na intereson)
    3. READ CONTENT (duke filluar nga rrjeshti 2, deri ne fund, meqe head-erin e anashkaluam)
    4. Split Lines "\n" ndaj rrjeshtat nga njeri-tjetri, qe ti trajtojme te dhenat 1 nga 1
    5. SAVE EXTRACTED DATA INTO LISTS
        1. LOOP rows (nr rows)
        2. SPLIT Data ",", (ndaj te dhenat e cdo rrjeshti nga njera-tjetra, sipas presjes)
        3. Converto te dhenat sipas nevojes (str -> int / str -> float) "125" -> 125
        4. APPEND te dhenat ne listat perkatese (name -> names / price -> prices / ...) names =["water"] / prices = [125]
    6. CLOSE FILE

3. UPDATE DATA (change lists data)
    1. UPDATE i thjeshte (linear)
        "Ndrysho emrin e 2te te listes se emrave
                names[1] = "new name"
        "Ndrysho cmimin e 3te te listes se cmimeve"
                    prices[2] = 1600
                    ...
    2. UPDATE me kusht: (me LOOP & IF)
        "UPDATE PRICE OF "rizotto" SET 2400"
            1. Find INDEX of "Rizotto"
                for i in range(len(names)): # PERSERIT veprimin per aq elemente sa ka lista, 5 numra te vargut (0,1,2,3,4)
                    if names[i] == "Rizotto": #KONTROLLO cdo vlere te cdo index-i per emrin "Riozotto", nese gjendet:
                        product_index = i #MEQE u GJET, ruaj indexin e produktit, sepse do na duhet per te update cmimin me vone...
                        break #MEQE e gjetem vleren e kerkuar, atehere nuk kemi perse kekrojme me tej, ndaj ndalojme Kerkimin/Ciklin duke bere BREAK

            2. UPDATE PRICE OF "Rizotto"
                #MEQE kemi indexin se ku ndodhet emri "Rizotto", e kemi shume me te lehte te updatojme cmimin e tij (sepse e dijme qe ato ndodhen ne nje index, (lista paralele))
                prices[product_index] = 2400

4. Write Data into File (List to File)
    1. OPEN FILE with name "x.csv" with "w" (write mode)
    #Ne te cilin do te mbishkruajme (fshirjen e kontentit egzistuese, dhe zevendesimin me kontentin e ri)
    # Duhet te kemi kujdes qe struktura e filet, duhet te jete egzaktesisht e njejte me strukturen qe kishte ne fillim (ndryshe rrezikojme qe filen t'mos e rihapim dhe te rilexojme te dhenat perseri...)
    2. ADD HEADER (SHTIMI I HEADER do te behet ne menyre statike)
        WRITE("id,names,prices,quantities")
    3.LOOP
        WRITE (f"{names[i]},{prices[i]},{quantities[i]}")

    4. CLOSE FILE

