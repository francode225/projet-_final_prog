from saisie import lire_courriel, lire_texte, lire_entier

def saisir_utilisateur(utilisateur):
    utilisateur["prenom"] = lire_texte("Entrez le prenom dw utilisateur")
    utilisateur["nom"] = lire_texte("Entrez le nom de utilisateur")
    utilisateur["age"] = lire_entier("Entrez l'age de utilisateur", 0, 120)
    utilisateur["courriel"] = lire_courriel("Entrez le courriel de utilisateur")

def afficher_utilisateur(utilisateur):
    if not utilisateur:
        print("Ce utilisateur ne'xiste pas ")
        return
    print("-----Info utilisateur-----")
    print(f"Prenom: {utilisateur['prenom']}")
    print(f"Nom      : {utilisateur['nom']}")
    print(f"Âge      : {utilisateur['age']} ans")
    print(f"Courriel : {utilisateur['courriel']}")

def modifer_utilisateur(utilisateur):
    if not utilisateur:
        print("Ce utilisateur n'existe pas ")
        return
    print("Appuyez entree pour les elemetns que vous ne voulez pas modifier ")
    user = utilisateur
    user["prenom"] = lire_texte(f"Entrez le nouveau prenom si vous voulezx le modifier: ", user["prenom"])
    user["nom"] = lire_texte(f"Entrez le nouveau nom si vous voulez le modifier: ", user["nom"])
    user["age"] = lire_entier(f"Entrez le nouveau age si vous voulez le modifier: ", 0, 120, user["age"])
    user["courriel"] = lire_courriel(f"Entrez le nouveau couriel si vous voulez le modifier : ", user["courriel"])





