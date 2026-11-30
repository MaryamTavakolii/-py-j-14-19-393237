
emtiyaz=[0,0,0,0,0,0,0,0,0,0]





while True:
    menu_azmone_estekhdami=input("1.azmon\n2.natije\n3.exit\n")
    match menu_azmone_estekhdami:
        case "1":
            Q1=int=input("kodam gozine baraye ersale name electronic ast?\n1.scanner\n2.Email\n3.word\n4.Powerpoint\n")
            if Q1=="2":
                print("dorost!2 emtiyaz!")
                emtiyaz[0]+=2
            else:
                print("ghalat! 1 emtiyaz manfi")
                emtiyaz[0]-=1

            Q2=int=input("gheymate kalaee 800T ast 20% takhfif khorde.gheymate nahaee?\n1.640\n2.600\n3.620\n4.680\n")
            if Q2=="1":
                print("dorost!2 emtiyaz!")
                emtiyaz[1]+=2
            else:
                print("ghalat! 1 emtiyaz manfi")
                emtiyaz[1]-=1

            Q3=int=input("kodam hazine edari ast?\n1.hkaride mavade avaliye\n2.kharide mashin alat\n3.hazine baste bandi\n4.hoqoqe karmanda\n")
            if Q3=="4":
                print("dorost!2 emtiyaz!")
                emtiyaz[2]+=2
            else:
                print("ghalat! 1 emtiyaz manfi")
                emtiyaz[2]-=1

            Q4=int=input("vazife asli hesabdar?\n1.sabte omore mali\n2.tolide mahsol\n3.tamirat\n4.bazaryabi\n")
            if Q4=="1":
                print("dorost!2 emtiyaz!")
                emtiyaz[3]+=2
            else:
                print("ghalat! 1 emtiyaz manfi")
                emtiyaz[3]-=1

            Q5=int=input("kodam gozine baraye mohasebate jadvali ast?\n1.chrome\n2.paint\n3.Excel\n4.Word\n")
            if Q5=="3":
                print("dorost!2 emtiyaz!")
                emtiyaz[4]+=2
            else:
                print("ghalat! 1 emtiyaz manfi")
                emtiyaz[4]-=1

            Q6=input("dar hesabdari sabte bedehkar dar che samti ast?:")
            if Q6=="rast":
                print("dorost!2 emtiyaz!")
                emtiyaz[5]+=2
            else:
                print("ghalat! 1 emtiyaz manfi")
                emtiyaz[5]-=1 

            Q7=input("karborde bime?:")
            if Q7=="jobrane khesarat":
                print("dorost!2 emtiyaz!")
                emtiyaz[6]+=2
            else:
                print("ghalat! 1 emtiyaz manfi")
                emtiyaz[6]-=1

            Q8=input("kodam sanad baraye pardakht vajh az bank ast?:")
            if Q8=="chek":
                print("dorost!2 emtiyaz!")
                emtiyaz[7]+=2
            else:
                print("ghalat! 1 emtiyaz manfi")
                emtiyaz[7]-=1

            Q9=input("be kholasee az savabegh,maharat ha va tajrobiat fard chi migan?:")
            if Q9=="resome":
                print("dorost!2 emtiyaz!")
                emtiyaz[8]+=2
            else:
                print("ghalat! 1 emtiyaz manfi")
                emtiyaz[8]-=1

            Q10=input("kodam vahede vazife moarefi va forosh mahsolate sherekat ra darad?:")
            if Q10=="vahede forosh":
                print("dorost!2 emtiyaz!")
                emtiyaz[9]+=2
            else:
                print("ghalat! 1 emtiyaz manfi")
                emtiyaz[9]-=1
        case"2":
             tedad_dorost=0
             for i in range(10):
                 if emtiyaz[i]==2:
                    tedad_dorost+=1
             score=sum(emtiyaz)
             
             print("tedad javab haye dorost:",tedad_dorost)
             print("emtiyaze shoma:",sum(emtiyaz))

             if score>=15:
                print("ghabol!")
             else:
                print("niyazmande baresi!")
             break

        case"3":
             break
        case _:
             print("gozine ra dorost vared konid!")
                
                     


              

               
            
        

