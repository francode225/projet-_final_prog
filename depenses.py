def numero_produit(depenses):
    plus_grand=0
    for depense in depenses:
        if depense["numero"] > plus_grand :
            plus_grand = depense["numero"]
    return plus_grand+1

def ajouter_depenses(depenses, montant, categorie, date, description):
    depense = {
        "numero": numero_produit(depenses),
        "montant": montant,
        "categorie": categorie.strip().capitalize(),
        "date": date,
        "description": description
    }
    depenses.append(depense)
    return depense

def rechercher_depenses(depenses, numero_depense):
    for i in range(len(depenses)):
        if depenses[i]["numero"] == numero_depense:
            return i
    return -1

def supprimer_depenses(depenses, numero_depense):
    indice = rechercher_depenses(depenses, numero_depense)
    if indice == -1:
        return False
    del depenses[indice]
    return True

def modifier_depenses(depenses, numero_depense, montant=None, categorie=None, date=None, description=None):
    indice = rechercher_depenses(depenses, numero_depense)
    if indice == -1:
        return False
    depense = depenses[indice]
    if montant is not None:
        depense["montant"] = montant
    if categorie is not None:
        depense["categorie"] = categorie.strip().capitalize()
    if date is not None:
        depense["date"] = date
    if description is not None:
        depense["description"] = description
    return True

def afficher_depenses(depenses):
    if not depenses:
        print("Aucune depense")
        return False
    print(f"{'N°':<10} {'Date°':<15} {'categorie':<10} {'Montant':>10} {'Description':>15}")
    print("-" * 60)

    for depense in depenses:
        print(f"{depense['numero']:>3}  {depense['date']:<10}  {depense['categorie']:<15}  "
              f"{depense['montant']:>8.2f} $  {depense['description']}")

# Filtres
def filtre_par_periode(depenses, debut, fin):
    resultat = []
    for depense in depenses:
        if debut <= depense["date"] <= fin:
            resultat.append(depense)
    return resultat

def filtre_par_categorie(depenses, categorie):
    resultat = []
    for depense in depenses:
        if depense["categorie"].lower() == categorie.lower().strip():
            resultat.append(depense)
    return resultat

def filtre_par_montant(depenses, minimum, maximum):
    resultat = []
    for depense in depenses:
        if minimum <= depense["montant"] <= maximum:
            resultat.append(depense)
    return resultat

#Statistiques
def total_depenses(depenses):
    total = 0
    for depense in depenses:
        total += depense["montant"]
    return round(total, 2)

def depense_moyenne(depenses):
    if not depenses:
        return 0
    return round(total_depenses(depenses) / len(depenses), 2)

def depense_max(depenses):
    if not depenses:
        return None
    maximum = depenses[0]
    for depense in depenses:
        if depense["montant"] > maximum["montant"]:
            maximum = depense
    return maximum

def total_par_categorie(depenses):
    totaux = {}
    for depense in depenses:
        categorie = depense["categorie"]
        totaux[categorie] = round(totaux.get(categorie, 0) + depense["montant"], 2)
    return totaux

# print(f"{'N°':<10} {'Date°':<15} {'categorie':<10} {'Montant':>10} {'Description':>15}")
# print("-" * 60)
#
# print(f"{'1234':3}  {'20-13-2026':<10}  {'Cat1':>15}  "
#         f"{15000:>8.2f} $  {'description':<15}")