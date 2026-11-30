



masrafe_bargh=0
mah=0
total=0

while True:
    menu_kontorole_masrafe_bargh=input("1.sabte masrafe bargh\n2.mohasebe hazine\n3.namayeshe vaziyate masraf\n4.exit\n")
    match menu_kontorole_masrafe_bargh:
        case"1":
            mah=int(input("masrafe chand mah ra sabt mikonid?:"))
            total=0

            for i in range(mah):
                masrafe_bargh=float(input("masrafe mah ra vared konid:"))
                total=total+masrafe_bargh
            print("masrafe barghe shoma:",total)

        case"2":
            if total<100:
                mablagh=500
            elif 100<=total<300:
                mablagh=1000
            elif total>=300:
                mablagh=1500
            hazine=total*mablagh
            print("masrafe barghe shoma:",total)
            print("mablaghe har vahed:",mablagh,"toman")
            print("hazine baeghe shoma:",hazine,"toman")

        case"3":
            if total<200:
                print("kam masraf!")
            elif total<=400:
                print("motevaset!")
            else:
                print("por masraf!")

        case"4":
            break
        
        
            

