from argostranslate import translate, package

import os
import sys

rouge = "\033[1m\033[91m"
simple = "\033[0m"
vert = "\033[1m\033[92m"

def arret() : 
    sys.exit(1)

def charge_texte() :
    if len(sys.argv) > 1 :
        nom_fichier = (sys.argv[1])
    else :
        print(f"{rouge} Erreur le script lancer seul ne sert pas.{simple}")
        arret()

    if not os.path.isfile(nom_fichier) :
        print(f"{rouge} le script ne prend pas en charge les dossiers.{simple}")
        arret()

    with open(nom_fichier, "r", encoding='utf-8') as f :
        texte = f.read()

    return texte

def traducteur(texte) : 
    print("traduction en cours...")
    texte_traduit = translate.translate(texte, "en", "fr")
    print("finish.\n")
    return texte_traduit


def main() :
    print("Traducteur : Anglais --> Français\n")
    texte = charge_texte()

    texte_traduit = traducteur(texte)
    print(f"{texte_traduit}")

if __name__=="__main__" :
    main()
