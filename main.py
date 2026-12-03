taches = []  


def afficher_menu():
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche   2. Afficher   3. Rechercher   0. Quitter")


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        return
    taches.append(titre)
    print("Tâche ajoutée avec succès.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
        return
    for i in range(len(taches)):
        print(f"{i + 1}. {taches[i]}")
    print(f"Total : {len(taches)} tâche(s)")

def recherche():
    mot = input("Donner votre mot clé : ").strip().lower()
    if mot == "":
        print("Erreur : mot clé non valide")
        return
    ok = False
    for i in range(len(liste)):
        if mot in liste[i].lower():
            print(f"{i + 1}. {liste[i]}")
            ok = True
    if not ok:
        print("Aucune tâche trouvée.")

def main():
    choix = ""
    while choix != "0":
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            rechercher_tache()
        elif choix == "0":
            print("Au revoir !")
        else:
            print("Option invalide, choisissez 1, 2, 3 ou 0.")


if __name__ == "__main__":
    main()















import json
import os

FICHIER = "taches.json"
taches = []  # chaque tache : {"titre": str, "terminee": bool}


def charger():
    """Recharge les taches depuis le fichier JSON (extension)."""
    global taches
    if os.path.exists(FICHIER):
        try:
            with open(FICHIER, "r", encoding="utf-8") as f:
                taches = json.load(f)
        except (json.JSONDecodeError, OSError):
            print("Fichier de sauvegarde illisible, demarrage a vide.")
            taches = []


def sauvegarder():
    """Enregistre les taches dans le fichier JSON (extension)."""
    try:
        with open(FICHIER, "w", encoding="utf-8") as f:
            json.dump(taches, f, ensure_ascii=False, indent=2)
    except OSError:
        print("Impossible de sauvegarder les taches.")


def afficher_menu():
    print("\n=== GESTION DES TACHES (V2) ===")
    print("1. Ajouter une tache")
    print("2. Afficher les taches")
    print("3. Rechercher une tache")
    print("4. Modifier une tache")
    print("5. Supprimer une tache")
    print("6. Marquer une tache comme terminee")
    print("7. Quitter")


def etat(tache):
    return "Terminee" if tache["terminee"] else "A faire"


def ajouter():
    titre = input("Titre de la tache : ").strip()
    if not titre:
        print("Le titre ne peut pas etre vide.")
        return
    taches.append({"titre": titre, "terminee": False})
    sauvegarder()
    print("Tache ajoutee.")


def afficher():
    if not taches:
        print("Aucune tache.")
        return
    for i, t in enumerate(taches, start=1):
        print(f"{i}. [{etat(t)}] {t['titre']}")


def rechercher():
    mot = input("Mot a rechercher : ").strip().lower()
    trouve = False
    for i, t in enumerate(taches, start=1):
        if mot in t["titre"].lower():
            print(f"{i}. [{etat(t)}] {t['titre']}")
            trouve = True
    if not trouve:
        print("Aucune tache trouvee.")


def choisir_numero():
    """Demande un numero ; renvoie l'indice valide ou None."""
    if not taches:
        print("Aucune tache.")
        return None
    afficher()
    saisie = input("Numero de la tache : ").strip()
    if not saisie.isdigit():
        print("Veuillez saisir un numero valide.")
        return None
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print(f"Le numero {numero} n'existe pas.")
        return None
    return numero - 1


def modifier():
    i = choisir_numero()
    if i is None:
        return
    titre = input("Nouveau titre : ").strip()
    if not titre:
        print("Le titre ne peut pas etre vide.")
        return
    taches[i]["titre"] = titre
    sauvegarder()
    print("Tache modifiee.")


def supprimer():
    i = choisir_numero()
    if i is None:
        return
    rep = input(f"Supprimer '{taches[i]['titre']}' ? (o/n) : ").strip().lower()
    if rep == "o":
        taches.pop(i)
        sauvegarder()
        print("Tache supprimee.")
    else:
        print("Suppression annulee.")


def terminer():
    i = choisir_numero()
    if i is None:
        return
    if taches[i]["terminee"]:
        print("Cette tache est deja terminee.")
        return
    taches[i]["terminee"] = True
    sauvegarder()
    print("Tache marquee comme terminee.")


def main():
    charger()
    actions = {"1": ajouter, "2": afficher, "3": rechercher,
               "4": modifier, "5": supprimer, "6": terminer}
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "7":
            print("Au revoir.")
            break
        action = actions.get(choix)
        if action:
            action()
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
