






while True:
    menu_gishe_cinema=input("1.kharide bilite adi 100\n2.kharid bilite vip200\n3.mohasebe takhfif\n4.factor\n5.exit\n")
    match menu_gishe_cinema:
        case "1":
            tedad_bilite_adi=int(input("chand bilite adi mikhay?:"))
            gheymate_adi=tedad_bilite_adi*100
            print("gheymat:",gheymate_adi)
        case"2":
            tedad_bilite_vip=int(input("chand ta bilite vip mikhay?:"))
            gheymate_vip=tedad_bilite_vip*200
            print("gheymat:",gheymate_vip)
        case "3":
            if tedad_bilite_adi>5:
                takhfif_adi=tedad_bilite_adi*0.15 
                mablaghe_nahayi1=gheymate_adi-takhfif_adi
                print("darsade takhfif:",takhfif_adi) 
                print("mablaghe pardakhti ba takhfif:",mablaghe_nahayi1)
            elif tedad_bilite_adi<=5:
                 print("takhfif nadari!")
            elif tedad_bilite_vip>5:
                takhfif_vip=tedad_bilite_vip*0.15  
                mablaghe_nahayi2=gheymate_vip-takhfif_vip
                print("darsade takhfif:",takhfif_vip)
                print("mablaghe pardakhti ba takhfif:",mablaghe_nahayi2)
            elif tedad_bilite_vip<=5:
               print("takhfif nadari!")

        case "4":
            if tedad_bilite_adi>0:
                if tedad_bilite_adi>5:
                 print("gheymate bilite adi shoma ba takhfif:",mablaghe_nahayi1)
                else:
                 print("gheymate bilite adi shoma:",gheymate_adi) 
            elif tedad_bilite_vip>0:
                if tedad_bilite_vip>5:
                 print("gheymate bilite vip shoma ba takkfif:",mablaghe_nahayi2)
            else: 
                print("gheymate bilite vip shoma:",gheymate_vip) 
            



            

             


    
