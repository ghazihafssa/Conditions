#Le programme demande :
#  trois nombres.
#  Il affiche : « positif », « négatif » ou « nul ».
a = float(input("Veuillez saisir la valeur de a:"))
b = float(input("Veuillez saisir la valeur de b:"))
c = float(input("Veuillez saisir la valeur de c:"))        

if a == 0 or b == 0 or c == 0:
    print("null")
elif a < 0 and b < 0 and c < 0 :
    print("négatif")
else :
    print("positif")        
