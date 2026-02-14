import pandas as pd
from utils import *
import scipy.stats as stats

def processus_automatique(fichier_entrer, fichier_sorti="rapport_journalier.txt"):
    try :

    # red and clenne data
        df = pd.read_csv(fichier_entrer , encoding="latin-1")
        pd.set_option('display.max_columns', None)
        df_A = df.dropna().drop_duplicates().copy()

        # Nettoyer les noms
        df_A["nom_etudiant"] = df_A["nom_etudiant"].apply(netwaye_nome)
        # Convertir les notes en numérique
        df_A["note"] = pd.to_numeric(df_A["note"], errors='coerce')
        # Garder uniquement les notes valides
        df_A = df_A[df_A["note"].apply(note_invalide)]
        # Normaliser les notes /20
        df_A["note_normalise"] = (df_A["note"] / df_A["note_max"]) * 20
        # Catégoriser les étudiants
        df_A["niveu_etudiant"] = df_A["note_normalise"].apply(categori_niveu)
        # Exporter
        df_A.to_csv("data_netwayes.csv", index=False)


        print("\n****************ÉTAPE 2 — Produire des indicateurs clés****************")
        indicateurs_niveau = df_A.groupby('niveu_etudiant').agg(
            # nomber des etudiant par niveu
            nb_etudiants=('nom_etudiant','count'),
            # moyyen note par niveu
            moyenne=('note_normalise','mean'),
            # max note par niveu
            meilleure_note=('note_normalise','max'),
            # moyyen des absence par niveu
            taux_presence=('absence','mean')
        ).reset_index()
        print(indicateurs_niveau)


        print("\n****************ÉTAPE 3 — Mettre en avant l’important****************")
        # etudiant de top notes
        top_etudiants = df_A.sort_values(by='note_normalise', ascending=False
        ).head(3)[["nom_etudiant", "note_normalise", "niveu_etudiant"]]
        # etudiant difficulte
        etudiants_difficulte = df_A[(df_A['note_normalise'] < 10) | (df_A['absence'] > 0 )
                        ][["nom_etudiant", "note_normalise", "absence", "niveu_etudiant"]]
        print(top_etudiants)
        print(etudiants_difficulte)


        print("\n****************ÉTAPE 4 — Créer le rapport journalier****************")
        # moyeen des note
        moy_generale = df_A["note_normalise"].mean()
        # max des notes
        max_note = df_A["note_normalise"].max()
        # nomber de présence
        nb_present = df_A[df_A["absence"] == 0 ]["nom_etudiant"].count()

        # exporter data en fichier .txt
        with open(fichier_sorti, "w", encoding="utf-8") as f:
            f.write("***** RAPPORT JOURNALIER *****\n")
            f.write(f"Moyenne générale : {moy_generale.round(2)}/20\n")
            f.write(f"Meilleure note : {max_note.round(2)}/20\n")
            f.write(f"Nombre d étudiants présents : {nb_present}\n\n")
            f.write("Répartition par niveau :\n")
            f.write(indicateurs_niveau.to_string(index=False))
            f.write("\n\nÉtudiants en difficulté :\n")
            f.write(etudiants_difficulte.to_string(index=False))
            f.write("\n\nMeilleurs étudiants :\n")
            f.write(top_etudiants.to_string(index=False))
        with open("rapport_journalier.txt", "r", encoding="utf-8") as f:
            print(f.read())



    except Exception as e :
        print("Erreur : ", e)
