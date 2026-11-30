


emtiyaz=0
emtiyaze_nahayee=0
while True:
    menu_mosabeghe_etelate_omomi=input("1.shoro mosabeghe\n2.moshahede emtiyaz\n3.namayesh rotbe\n4.exit\n")
    match menu_mosabeghe_etelate_omomi:
        case"1":
            menu_shoro_mosabeghe=input("1.varzeshi\n2.joghrafia\n")
            match menu_shoro_mosabeghe:
                case"1":
                    Q_1=input("tedade gole meli Ali Dae?")
                    if Q_1=="109":
                        print("javab dorost!")
                        print("emtiyaz:",emtiyaz+10)  
                    else:
                     print("javab ghalat!")

                    Q_2=input("tedad grand slam Serena williams? ")
                    if Q_2=="23":
                        print("javab dorost!")
                        print("emtiyaz:",emtiyaz+10)  
                    else:
                     print("javab ghalat!")

                    Q_3=input("tedad bazikon haye yek tim basketball?")
                    if Q_3== "5":
                         print("javab dorost!")
                         print("emtiyaz:",emtiyaz+10)   
                    else:
                     print("javab ghalat!")

                    
                case"2":
                    Q_4=input("paytakhte holand?1.Lahe 2.Paris 3.Amsterdam 4.Copenhagen")
                    if Q_4=="3":
                         print("javab dorost!")
                         print("emtiyaz:",emtiyaz+10)   
                    else:
                     print("javab ghalat!")

                    Q_5=input("bozorg tarin bandare jahan?1.Busan 2.Rotterdam 3.Houston 4.shanghai")
                    if Q_5=="4":
                         print("javab dorost!")
                         print("emtiyaz:",emtiyaz+10)
                    else:
                       print("javab ghalat ast!")
                    
        
                    Q_6=input("USA chand eyalat darad?1.50 2.60 3.55 4.45")
                    if Q_6=="1":
                         print("javab dorost!")
                         print("emtiyaz:",emtiyaz+10)   
                    else:
                     print("javab ghalat!")        
        case"2":
         print("emtiyaze shoma:",emtiyaze_nahayee)
        case"4":
          break
        
             

    


                    
             
