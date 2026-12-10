from outils import convertir_note, mention, moyenne

notes_brutes = ["12,5", "15", "abc", "9", "18,25"]

notes = [convertir_note(texte) for texte in notes_brutes]
notes_valides = [note for note in notes if note is not None]
nb_notes_ignorees = len(notes) - len(notes_valides)
moyenne_notes = moyenne(notes_valides)

print(f"Notes ignorées : {nb_notes_ignorees}")
print(f"Moyenne : {moyenne_notes:.2f}")
print(f"Mention : {mention(moyenne_notes)}")
