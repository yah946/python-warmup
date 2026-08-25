


def extractNotesFromFile():
    lNote = []
    with open('note.txt') as notes:
        for note in notes.readlines():
            lNote.append(float(note))
    return lNote
def noteMean(notes):
    sum = 0
    for note in notes:
        sum += note
    return sum/len(notes)

def main():
    notes = extractNotesFromFile()
    print(f"{noteMean(notes):.2f}")

main()
    