

temperature = int(input("Entrez la température en °C : "))

if temperature < 0:
    print(f"{temperature}°C : gel")
elif temperature < 15:
    print(f"{temperature}°C : froid")
elif temperature < 25:
    print(f"{temperature}°C : doux")
else:
    print(f"{temperature}°C : chaud")

annee = int(input("Entrez une année : "))

if (annee % 4 == 0 and annee % 100 != 0) or annee % 400 == 0:
    print(f"{annee} : bissextile")
else:
    print(f"{annee} : non bissextile")
