mojodi=int(5000)



while True:
  menu_atm=input("1.moshahede mojodi\n2.variz\n3.bardasht\n4enteghal vajh\n")
  if menu_atm:
    if menu_atm=="1":
      print("mojodi hesab:",mojodi)
    elif menu_atm=="2":
      mablagh=float(input("mablagh varizi ra vared konid:"))
      if mablagh>0:
        mablagh+=mojodi
        print("variz anjam shod!")
        print("mojodi alan:",mojodi)
      else:
        print("mablagh eshtebah ast!")
    elif menu_atm=="3":
      mablagh=float(input("mablagh bardashti ra vared konid:"))
      if mablagh>0:
        if mablagh<=mojodi:
          mojodi-=mablagh
          print("bardasht anjam shod!")
          print("mojodi alan:",mojodi)
      else:
        print("mojodi kafi nist!")
    
    elif menu_atm=="4":
      mablagh=float(input("mablagh entegha ra vared konid:"))
      hesab=input("shomare hesabe maghsad ra vared konid:")
      if mablagh>0:
        if mablagh<=mojodi:
          mojodi-=mablagh
          print("enteghal anajm shod!")
          print("mojodi alan:",mojodi)
        else:
         print("mojodi kafi nist!")

    else:
     print("gozine eshtebah ast!")
     break
      
  
      
      



