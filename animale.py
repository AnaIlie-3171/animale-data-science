animale = [
    {"nume": "Rex", "greutate": 30},
    {"nume": "Mia", "greutate": 5},
    {"nume": "Bruno", "greutate": 45},
    {"nume": "Luna", "greutate": 12},
    {"nume": "Max", "greutate": 25}
]

print("Lista animalelor:")
for a in animale:
    print(a["nume"], "-", a["greutate"], "kg")

# media
total = 0
for a in animale:
    total += a["greutate"]

media = total / len(animale)
print("\nGreutatea medie:", media, "kg")

# cel mai greu
cel_mai_greu = animale[0]

for a in animale:
    if a["greutate"] > cel_mai_greu["greutate"]:
        cel_mai_greu = a

print("\nCel mai greu animal este:", cel_mai_greu["nume"])
