ventes = [
    {"produit": "café", "prix": 2.5, "quantité": 120},
    {"produit": "thé", "prix": 2.0, "quantité": 80},
    {"produit": "jus", "prix": 3.5, "quantité": 45},
]

ca_par_produit = {}

for vente in ventes:
    ca_par_produit[vente["produit"]] = vente["prix"] * vente["quantité"]

print(ca_par_produit)
print("Produit qui rapporte le plus :", max(ca_par_produit, key=ca_par_produit.get))

chiffre_affaires_total = sum(ca_par_produit.values())
print("Chiffre d'affaires total :", chiffre_affaires_total)