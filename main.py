import json

with open("data/pokemon_gen1.json", "r") as file:
    pokemon = json.load(file)

search_type = input("What type to search: ")
filtered_pokemon = []

for p in pokemon:
    if search_type in p["type"]:
        filtered_pokemon.append(p)

for p in filtered_pokemon:
    print(p["name"])
