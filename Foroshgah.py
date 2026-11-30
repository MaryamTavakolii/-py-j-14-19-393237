
mahsolat="1.kif 150T 2.kafsh 200T 3.kolah 50T\n"
mojodi_kife_pol=int("500")
sabade_kharid=[0,0,0]



while True:
    foroshgah_maryam=input("1.mahsolat:\n2.kharide mahsol:\n3.sabade kharid:\n4.mojodi kife pol:\n5.exit\n")
    while True:
        match foroshgah_maryam:
            case"1":
                menu_mahsolat=input("1.kif 150 2.kafsh 150 3.kolah 50\n")
                match menu_mahsolat:
                    case"1":
                         tedad_kif=int(input("chand ta kif mikhay?:"))
                         gheymate_kol=int(tedad_kif*150)
                         if gheymate_kol>mojodi_kife_pol:
                          print("mojodie kife pol shoma kafi nist!")
                         else:
                          mojodi_kife_pol-=gheymate_kol
                          print("kharid ba movafaghiyat anjam shod!")
                          print("mojodi baghi mande:",mojodi_kife_pol)
                          sabade_kharid[0]+=tedad_kif
                          break
                          
                    case"2":
                        tedad_kafsh=int(input("chand joft kafsh mikhay?:"))
                        gheymate_kol=int(tedad_kafsh*150)
                        if gheymate_kol>mojodi_kife_pol:
                            print("mojodie kife pol shoma kafi nist!")
                        else:
                            mojodi_kife_pol-=gheymate_kol
                            print("kharid ba movafaghiyat anjam shod!")
                            print("mojodi baghi mande:",mojodi_kife_pol)
                            sabade_kharid[1]+=tedad_kafsh
                            break
                            
                    case"3":
                        tedad_kolah=int(input("chand ta kolah mikhay?:"))
                        gheymate_kol=int(tedad_kolah*50)
                        if gheymate_kol>mojodi_kife_pol:
                          print("mojodie kife pol shoma kafi nist!")
                        else:
                             mojodi_kife_pol-=gheymate_kol
                             print("kharid ba movafaghiyat anjam shod!")
                             print("mojodi baghi mande:",mojodi_kife_pol)
                             sabade_kharid[2]+=tedad_kolah
                             break
                             
            case"3":
             print("sabade kharid:")
             mahsolate_kharidari_shode=["kif","kafsh","kolah"]
             for i in range (3):
              print(mahsolate_kharidari_shode[i],":",sabade_kharid[i])
             break
                 
            

                    
                
                    

                
                