#Demande un nombre et dis s’il est pair ou impair
number1 = float(input("Veuillez saisir un nombre :"))
number2 = float(input("Veuillez saisir un autre nombre :"))

if number1 % 2 == 0 :
    print("Le premier nombre est pair")
else :
    print("Le premier nombre est impair")    

if number2 % 2 == 0 :
    print("Le deuxième nombre est pair")
else :
    print("Le deuxième nombre est impair")    

#Écris le test note >= 10 avant le test note >= 14. Que donne 16 ? Pourquoi ?

note = float(input("saisir la note du test :"))
if note >= 16 :
    print("admis,avec mention trés bien")
elif note >= 14 :
    print("admis,avec mention bien")
elif note >= 10 :
    print("admis,avec mention passable")
else :
    print("Non admis")        

#Écris la condition « la note est entre 0 et 20 », puis la condition contraire.
note = float(input("Entrez la note :"))
if note >= 0 and note <= 20 :
    print("note est validée :" , note)
else :
    print("note invalidée")    