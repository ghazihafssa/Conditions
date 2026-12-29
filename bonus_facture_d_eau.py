#Le programme demande :
#  le volume en m³.
#  Il affiche : le prix à payer, 
# ou un message d’erreur si le volume est négatif.
volume = float(input("Veuillez saisir le voulume en m³ :"))

if volume < 0 :
    print("Erreur")
elif volume == 6  :
    prix_a_payer = volume * 2
elif volume == 14 :
    prix_a_payer = volume * 5
else :
    prix_a_payer = ( 6 * 2) + (14 * 5) + (volume * 8)

print("Le prix à payer est :" , prix_a_payer )        


