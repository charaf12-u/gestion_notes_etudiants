#function pur netwayer les nom des etudiant
def netwaye_nome(nome) :
    return str(nome).strip().lower()

#function par netwayer les note 
def note_invalide(note) :
    if isinstance(note , (int , float)) and note >= 0 and note <= 20 :
        return True
    else :
        return False

#function par Catégorisation du niveau des étudiants
def categori_niveu(note) :
    if note < 10:
        return "Faible performance"
    elif note < 12:
        return "Performance moyenne"
    else:
        return "Excellente performance"
    