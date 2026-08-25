


def extractNotesFromFile():
    lNote = []
    with open('note.txt') as notes:
        for note in notes.readlines():
            lNote.append(float(note))
    return lNote

def admisOrRecale(note):
    if note >= 10: return "admis"
    else: return "recale"

def rewriteFileNote(notes):
    with open('notes2.txt','w') as f:
        for note in notes:
            f.write(f"{float(note)} {admisOrRecale(note)}\n")

def main():
    notes = extractNotesFromFile()
    rewriteFileNote(notes)
    

main()
    