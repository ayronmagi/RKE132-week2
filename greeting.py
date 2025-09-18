#Programmi algus
#Küsi kasutajalt tema perekonnanime ja sugu (m või n)
#Salvesta perekonnanimi muutujasse Perekonnanimi
#Salvesta sugu muutujasse Sugu
#Kui kasutaja sisestab sugu m, siis tervita teda: "Tere, härra {perekonnanimi}!"
#Kui kasutaja sisestab sugu n, siis tervita teda: "Tere, proua {perekonnanimi}!"
#Kui kasutaja sisestus on midagi muud, siis tervita teda: "Tere, {perekonnanimi}!"
#Porgrammi lõpp


Perekonnanimi= input ("Mis on teie perekonnanimi? ")
Sugu= input ("Mis on teie sugu? (m või n)? ")
if Sugu == "m":
    print (f"Tere, härra {Perekonnanimi}!")
elif Sugu == "n":
    print (f"Tere, proua {Perekonnanimi}!")
else:
    print (f"Tere, {Perekonnanimi}!")
