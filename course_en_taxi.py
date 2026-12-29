#Le programme demande : le prix au compteur, 
# puis l’heure, un nombre entier de 0 à 23. 
# Il affiche : le prix à payer. 
# Si le prix est négatif ou si l’heure n’existe pas, 
# il affiche un message d’erreur et ne calcule rien.
#prix_compteur = float(input("Saisir le prix :"))
#<"heure = int(input("Quelle heure est-il?"))
#prix_a_payer = prix_compteur * 1.5
#print("Le prix à payer est :", prix_a_payer)


#if heure >= 20 and heure <=6 :
  #  print("Le prix à payer est :")
#elif heure 

prix_compteur = float(input("Saisir le prix : "))
heure = int(input("Quelle heure est-il ? "))

if prix_compteur < 0 or heure < 0 or heure > 23:
    print("erreur")
elif heure >= 20 or heure < 6:
    prix_a_payer = prix_compteur * 1.5
    print("Le prix à payer est :", prix_a_payer )
else:
    prix_a_payer = prix_compteur
    print("Le prix à payer est :", prix_a_payer)