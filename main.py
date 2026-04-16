import random
import matplotlib.pyplot as plt


population_saine = 500
personne_infectee = 1

nb_jour = 100
list_polulation_saine = [population_saine]


list_resultat_infecte = [personne_infectee]

personne_guerie = 0

list_guerie = [0]



for jour in range(nb_jour):
    guerisons_du_jour = int(personne_infectee * 0.05)
    personne_infectee -= guerisons_du_jour
    personne_guerie += guerisons_du_jour
    # chaque personne infecté a une chance de transmettre le virus à une personne saine
    nouveau_infectes = 0
    for p in range(personne_infectee):
        if random.random() < 0.1:
            if population_saine > 0:
                population_saine -= 1
                nouveau_infectes += 1
    personne_infectee += nouveau_infectes
    list_polulation_saine.append(population_saine)
    list_resultat_infecte.append(personne_infectee)
    list_guerie.append(personne_guerie)
        

plt.plot(list_resultat_infecte, label="infecté")
plt.plot(list_polulation_saine, label= "non infecté")
plt.plot(list_guerie, label='personnes gueris')
plt.xlabel("nombre de jour")
plt.ylabel("nombre de d'infectés / Non infectés")
plt.legend()
plt.show()
