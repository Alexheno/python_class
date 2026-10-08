from outils import convertir_note, moyenne, mention

notes_brutes = ["12,5", "15", "abc", "9", "18,25"]
notes = [convertir_note(texte) for texte in notes_brutes]
notes_valides = [note for note in notes if note is not None]
moyenne_notes = moyenne(notes_valides)

print("Nombre de notes invalides :", len(notes_brutes) - len(notes_valides))
print("Moyenne :", moyenne_notes)
print("Mention :", mention(moyenne_notes))