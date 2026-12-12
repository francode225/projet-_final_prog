import math
from datetime import date

def lire_texte(message, texte_par_defaut=None):
    while True:
        texte = input(message).strip()
        if texte == "" and texte_par_defaut is not None:
            return texte_par_defaut
        if texte != "" :
            return texte
        print("Erreur : ce champ ne doit pas etre vide")

def lire_entier(message, minimum, maximum, entier_par_defaut=None):
    while True:
        entier = input(message).strip()
        if entier == "" and entier_par_defaut is not None:
            return entier_par_defaut
        if not entier.isdigit():
            print("Erreur : entrez un nombre entier")
        else:
            valeur = int(entier)
            if valeur < minimum or valeur > maximum:
                print (f"Erreur : la valeur doit etre entre {minimum} et {maximum} ")
            else:
                return valeur

def lire_montant(message, defaut=None):
    while True:
        saisie = input(message).strip().replace(",", ".")
        if saisie == "" and defaut is not None:
            return defaut

        try:
            montant = float(saisie)
        except :
            print("Erreur : entrez un nombre")
            continue
        if montant <= 0:
            print("Erreur : le montant doit être positif.")
        else:
            return round(montant, 2)


# print(lire_montant("Entrez le montant"))

def lire_date(message, date_par_defaut=None):
    while True:
        saisie = input(message).strip()
        if saisie == "" and date_par_defaut is not None:
            return date_par_defaut
        try:
            return date.fromisoformat(saisie).isoformat()
        except ValueError:
            print("Erreur : date invalide, veuillez utiliser ce format: annee-mois-jour")

def courriel_valide(courriel):
    if " " in courriel or courriel.count("@") != 1:
        return False
    avant, apres = courriel.split("@")
    if avant == "" or "." not in apres:
        return False
    return not (apres.startswith(".") or apres.endswith("."))

def lire_courriel(message, courriel_par_defaut=None):
    while True:
        saisie = input(message).strip()
        # si on ne saisi rien et qu'on met un valeur par d
        if saisie == "" and courriel_par_defaut is not None:
            return courriel_par_defaut
        if courriel_valide(saisie):
            return saisie
        print("Erreur : courriel invalide format attendu nom@domaine.com")

