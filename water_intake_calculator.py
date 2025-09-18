#Programmi algus
#Määra päevaseks veetarbimise eesmärgiks 8 klaasi
#Küsi kasutajalt mitu klaasi vett ta päevas joob
#Salvesta vastus muutujasse Intake
#Arvuta protsentuaalne osakaal eesmärgist
#Väljasta protsent ekraanile
#Kui protsent on väiksem kui 50, siis väljasta: "Joo rohkem vett, keha vajab seda!"
#Kui protsent on väiksem kui 100, siis väljasta: "Tubli, jätka samas vaimus!"
#Kui protsent on 100 või rohkem, siis väljasta: "Suurepärane, oled oma päevase eesmärgi täitnud!"
#Lõpeta programm


goal=8
Intake= int(input("Mitu klaasi vett sa juba joonud oled? "))
percent= (Intake/goal) * 100
print (f"{percent}%")
if percent < 50:
    print ("Joo rohkem vett, keha vajab seda!")
elif percent < 100:
    print ("Tubli, jätka samas vaimus!")
elif percent >= 100:
    print ("Suurepärane, oled oma päevase eesmärgi täitnud!")
