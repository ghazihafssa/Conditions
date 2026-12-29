number1 = float(input("Saisir la valeur du premier nombre :"))
number2 = float(input("Saisir la valeur du deuxième nombre :"))

if number1 < 0 and number2 < 0 :
    print("Le produit va étre positif")
elif number1 < 0 and number2 > 0 :
    print("Le produit va étre négatif")    
elif number1 == 0 or number2 == 0 :
    print("Le produit va etre  nul")
