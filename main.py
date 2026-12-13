# Application de gestion des étudiants
etudiants = []
# Partie 4 : tuple des filieres
FILIERES = ("GELO", "SRT", "DevWeb")
print("Filieres existantes :")
for f in FILIERES:
    print("-", f)
print("Nombre de filieres :", len(FILIERES))
matricule_existant = "ETU000"  # matricule de test
etudiant_enregistre = False

matricule = input("Matricule : ").strip().upper()
nom = input("Nom : ").strip().upper()
prenom = input("Prénom : ").strip().title()
age_saisi = input("Age : ").strip()
filiere = input("Filière : ").strip()

if matricule == "":
    print("Erreur : le matricule est obligatoire.")
elif matricule == matricule_existant:
    print("Erreur : ce matricule existe déjà.")
elif not age_saisi.isdigit():
    print("Erreur : l'âge doit être un nombre entier.")
elif int(age_saisi) < 16:
    print("Erreur : l'âge doit être au moins 16 ans.")
elif filiere not in FILIERES:
    print("Erreur : filiere inconnue (GELO, SRT ou DevWeb).")
else:
    age = int(age_saisi)
    etudiant_enregistre = True
    print("Étudiant enregistré avec succès.")


if etudiant_enregistre:
    print("\n===== RESUME =====")
    print(f"Matricule : {matricule}")
    print(f"Nom       : {nom}")
    print(f"Prénom    : {prenom}")
    print(f"Age       : {age} ans")
    print(f"Filière   : {filiere}")
    # Partie 3 : dictionnaire
    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere
    }
    print(etudiant)
    # Partie 5 : liste
    etudiants.append(etudiant)
    print("Liste des etudiants :", etudiants)

choix = ""
while choix != "7":
    print("\n" + "=" * 40)
    print(" GESTION DES ETUDIANTS")
    print("=" * 40)
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("=" * 40)
    choix = input("Votre choix : ").strip()

    if choix == "7":
        print("Au revoir !")

    elif choix == "1":
        m = input("Matricule : ").strip().upper()
        n = input("Nom : ").strip().upper()
        p = input("Prenom : ").strip().title()
        a = input("Age : ").strip()
        f = input("Filiere : ").strip()
        existe = False
        for e in etudiants:
            if e["matricule"] == m:
                existe = True
        if m == "" or existe or not a.isdigit() or int(a) < 16 or f not in FILIERES:
            print("Erreur : informations invalides ou matricule existant.")
        else:
            etudiants.append({"matricule": m, "nom": n, "prenom": p, "age": int(a), "filiere": f})
            print("Etudiant ajoute.")

    elif choix == "2":
        for i in range(len(etudiants)):
            print(i, etudiants[i])
        print("Total :", len(etudiants))
        indice = input("Indice a afficher (Entree pour passer) : ")
        if indice.isdigit() and int(indice) < len(etudiants):
            print(etudiants[int(indice)])
        if input("Trier par nom ? (o/n) : ") == "o":
            for i in range(len(etudiants) - 1):
                for j in range(len(etudiants) - 1 - i):
                    if etudiants[j]["nom"] > etudiants[j + 1]["nom"]:
                        etudiants[j], etudiants[j + 1] = etudiants[j + 1], etudiants[j]
            print(etudiants)

    elif choix == "3":
        m = input("Matricule : ").strip().upper()
        trouve = None
        for e in etudiants:
            if e["matricule"] == m:
                trouve = e
        if trouve in etudiants:
            print("Il appartient a la liste :", trouve)
        else:
            print("Etudiant introuvable.")

    elif choix in ("4", "5", "6"):
        print("Fonctionnalité bientôt disponible.")

    else:
        print("Choix invalide.")