from utilisateur import saisir_utilisateur, afficher_utilisateur, modifer_utilisateur
import depenses as dep

# utilisateur = {}
# saisir_utilisateur(utilisateur)
# afficher_utilisateur(utilisateur)
# modifer_utilisateur(utilisateur)
# afficher_utilisateur(utilisateur)

liste = []
dep.ajouter_depenses(liste, 45.50, "Transport", "2026-12-01", "Essence")
dep.ajouter_depenses(liste, 120.00, "alimentation", "2026-12-02", "Épicerie")
dep.ajouter_depenses(liste, 15.25, "Transport", "2026-12-05", "Autobus")
dep.afficher_depenses(liste)
print(dep.total_depenses(liste))          # 180.75
print(dep.total_par_categorie(liste))