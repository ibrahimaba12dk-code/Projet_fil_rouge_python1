# Application de gestion des étudiants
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
