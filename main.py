import persistance
import utilisateur as user
import depenses as dep
from saisie import lire_texte, lire_entier, lire_montant, lire_date

# utilisateur = {}
# saisir_utilisateur(utilisateur)
# afficher_utilisateur(utilisateur)
# modifer_utilisateur(utilisateur)
# afficher_utilisateur(utilisateur)

# liste = []
# dep.ajouter_depenses(liste, 45.50, "Transport", "2026-12-01", "Essence")
# dep.ajouter_depenses(liste, 120.00, "alimentation", "2026-12-02", "Épicerie")
# dep.ajouter_depenses(liste, 15.25, "Transport", "2026-12-05", "Autobus")
# dep.afficher_depenses(liste)
# print(dep.total_depenses(liste))
# print(dep.total_par_categorie(liste))

def afficher_menu():
    print()
    print("===== Gestion des dépenses personnelles =====")
    print("1. Gérer l'utilisateur")
    print("2. Ajouter une dépense")
    print("3. Modifier une dépense")
    print("4. Supprimer une dépense")
    print("5. Afficher toutes les dépenses")
    print("6. Rechercher une dépense")
    print("7. Filtrer les dépenses")
    print("8. Afficher les statistiques")
    print("9. Sauvegarder les données")
    print("0. Quitter")


def action_utilisateur(utilisateur):
    print("----Action utilisateur---")
    if not utilisateur:
        print("Pas d'utilisateur : création.")
        user.saisir_utilisateur(utilisateur)
    user.afficher_utilisateur(utilisateur)
    choix = input("Modifier l'utilisateir ? (o/n) : ").strip().lower()
    if choix == "o":
        user.modifer_utilisateur(utilisateur)
        user.afficher_utilisateur(utilisateur)


def action_ajouter(liste):
    print("--- Ajouter une dépense ---")
    montant = lire_montant("Montant : ")
    categorie = lire_texte("Catégorie : ")
    date = lire_date("Date (AAAA-MM-JJ) : ")
    description = lire_texte("Description : ")
    nouvelle = dep.ajouter_depenses(liste, montant, categorie, date, description)
    print(f"Dépense n° {nouvelle['numero']} ajoutée.")


def recherche_numero(liste, message):
    numero = lire_entier(message, 1, 1_000_000)
    indice = dep.rechercher_depenses(liste, numero)
    if indice == -1:
        print(f"Aucune dépense avec le numéro {numero}.")
    return numero, indice


def action_modifier(liste):
    print("--- Modifier une dépense ---")
    if not liste:
        print("Aucune dépense à modifier.")
        return
    numero, indice = recherche_numero(liste, "Numéro de la dépense à modifier : ")
    if indice == -1:
        return
    actuelle = liste[indice]
    print("(N'entrez rien pour ne pas modifier)")
    montant = lire_montant("Entrez le nouveau montant :", actuelle["montant"])
    categorie = lire_texte("Entrez le nouveau categorie : : ", actuelle["categorie"])
    date = lire_date("Entrez le nouveau date : : ", actuelle["date"])
    description = lire_texte("Entrez le nouveau description :: ", actuelle["description"])
    dep.modifier_depenses(liste, numero, montant, categorie, date, description)
    print("Dépense modifiée.")


def action_supprimer(liste):
    print("--- Supprimer une dépense ---")
    if not liste:
        print("Aucune dépense à supprimer.")
        return
    numero, indice = recherche_numero(liste, "Numéro de la dépense à supprimer : ")
    if indice == -1:
        return
    confirmation = input(f"Supprimer la dépense n° {numero} ? (o/n) : ").strip().lower()
    if confirmation == "o":
        dep.supprimer_depenses(liste, numero)
        print("Dépense supprimée.")
    else:
        print("Suppression annulée.")


def action_rechercher(liste):
    print("\n--- Rechercher une dépense ---")
    numero, indice = recherche_numero(liste, "Numéro à rechercher : ")
    if indice != -1:
        print(f"Trouvé à l'indice {indice} :")
        dep.afficher_depenses([liste[indice]])


def action_filtrer(liste):
    print("--- Filtrer les dépenses par ---")
    print("1.période")
    print("2.catégorie")
    print("3.montant")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        debut = lire_date("Date de début (AAAA-MM-JJ) : ")
        fin = lire_date("Date de fin (AAAA-MM-JJ) : ")
        resultat = dep.filtre_par_periode(liste, debut, fin)
    elif choix == "2":
        categorie = lire_texte("Catégorie : ")
        resultat = dep.filtre_par_categorie(liste, categorie)
    elif choix == "3":
        minimum = lire_montant("Montant minimum : ")
        maximum = lire_montant("Montant maximum : ")
        resultat = dep.filtre_par_montant(liste, minimum, maximum)
    else:
        print("Choix invalide.")
        return
    print(f"{len(resultat)} dépenses trouvées.")
    dep.afficher_depenses(resultat)


def action_statistiques(liste):
    print("--- Statistiques ---")
    if not liste:
        print("Aucune dépense : pas de statistiques.")
        return
    print(f"Montant total        : {dep.total_depenses(liste):.2f} $")
    print(f"Dépense moyenne      : {dep.depense_moyenne(liste):.2f} $")
    plus_grand = dep.depense_max(liste)
    print(f"Dépense la plus élevée est : {plus_grand['montant']:.2f} $ "
          f"({plus_grand['description']}, n° {plus_grand['numero']})")
    print("Total par catégorie :")
    for categorie, total in dep.total_par_categorie(liste).items():
        print(f"  - {categorie:<15} {total:>9.2f} $")

def sauvegarder(utilisateur, liste):
    persistance.sauvegarder_utilisateur(utilisateur)
    persistance.sauvegarder_depenses(liste)
    print("Données sauvegardée dans", persistance.FICHIER)

def main():
    utilisateur = persistance.charger_utilisateur()
    liste = persistance.charger_depenses()
    print(f"{len(liste)} dépense(s) chargée(s).")

    choix = ""
    while choix != "0":
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            action_utilisateur(utilisateur)
        elif choix == "2":
            action_ajouter(liste)
        elif choix == "3":
            action_modifier(liste)
        elif choix == "4":
            action_supprimer(liste)
        elif choix == "5":
            dep.afficher_depenses(liste)
        elif choix == "6":
            action_rechercher(liste)
        elif choix == "7":
            action_filtrer(liste)
        elif choix == "8":
            action_statistiques(liste)
        elif choix == "9":
            sauvegarder(utilisateur, liste)
        elif choix == "0":
            sauvegarder(utilisateur, liste)
            print("Au revoir !")
        else:
            print("Choix invalide : entrez un chiffre de 0 à 9.")


if __name__ == "__main__":
    main()


