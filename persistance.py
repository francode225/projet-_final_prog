import json

FICHIER = "donnees.json"


def lire_fichier(fichier):
    try:
        with open(fichier, "r", encoding="utf-8") as f:
            contenu = json.load(f)
    except FileNotFoundError :
        return {}
    except json.decoder.JSONDecodeError:
        print("Le fichier a un probleme")
        return {}

    return contenu
    if not isinstance(contenu, dict):
        return {}
    return contenu


def ecrire_fichier(fichier, contenu):
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(contenu, f, indent=4, ensure_ascii=False)


def sauvegarder_utilisateur(utilisateur, fichier=FICHIER):
    contenu = lire_fichier(fichier)
    contenu["utilisateur"] = utilisateur
    ecrire_fichier(fichier, contenu)


def charger_utilisateur(fichier=FICHIER):
    return lire_fichier(fichier).get("utilisateur", {})


def sauvegarder_depenses(depenses, fichier=FICHIER):
    contenu = lire_fichier(fichier)
    contenu["depenses"] = depenses
    ecrire_fichier(fichier, contenu)


def charger_depenses(fichier=FICHIER):
    return lire_fichier(fichier).get("depenses", [])