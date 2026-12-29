note = float(input("Saisir votre note sur 20 :"))

if note >= 16 :
    print("Trés bien")
elif note >= 14 :
    print("Bien")    
elif note >= 12 :
    print("Assez bien")
elif note >= 10 : 
    print("Passable")
elif note < 0 or note > 20 :
    print("Note invalide") 
else :
    print("Non admis")               