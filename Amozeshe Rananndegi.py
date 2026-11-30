
emtiyaz=[0,0,0,0,0]





while True:
    menu_amzone_rananndegi=input("1.azmon\n2.natije\n3.exit\n")
    while True:
     match menu_amzone_rananndegi:
           case"1":
            emtiyaz=[0,0,0,0,0]
            Q1=int=input("1.chand metr mande be pich sebghat mamnoe?:")
            if Q1=="50":
                print("dorost!2emtiyaz gerefti!")
                emtiyaz[0]+=2
            else:
                print("ghalat!")

            Q2=int=input("hadeaksare sorat dar jade asli boron shahri?:")
            if Q2=="95":
                print("dorost!2emtiyaz gerefti!")
                emtiyaz[1]+=2
            else:
                print("ghalat!")

            Q3=input("hengame park haghe taghadom ba che mashini ast?:")
            if Q3=="dar hale park":
                print("dorost!2emtiyaz gerefti!")
                emtiyaz[2]+=2
            else:
                print("ghalat!")

            Q4=input("kamarband ra baad az che kari bayad bast?:")
            if Q4=="roshan kardane motor":
                print("dorost!2emtiyaz gerefti!")
                emtiyaz[3]+=2
            else:
                print("ghalat!")

            Q5=int=input("dar jade khis fasele zamani imen ba mashine jolo chand saniyas?:")
            if Q5=="4":
                print("dorost!2emtiyaz gerefti!")
                emtiyaz[4]+=2
            else:
                print("ghalat!")
                break

           case"2":
            tedad_dorost=0
            for i in range(5):
                if emtiyaz[i]==2:
                    tedad_dorost+=1
            print("tedad javab haye dorost:",tedad_dorost)
            print("majmoe emtitaz:",sum(emtiyaz),"az 10")
            break

           case"3":
            break
              
              
              
               
             

              

