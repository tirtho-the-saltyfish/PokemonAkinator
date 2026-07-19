# How can I fetch data from a Pokémon website like Bulbapedia for all Gen 1 Pokémon

pokemon = [
    {"name": "Bulbasaur", "type1": "grass",   "type2": "poison", "evolves": True,  "legendary": False, "starter": True},
    {"name": "Charizard", "type1": "fire",    "type2": "flying", "evolves": False, "legendary": False, "starter": False},
    {"name": "Mewtwo",    "type1": "psychic", "type2": None,     "evolves": False, "legendary": True,  "starter": False},
]

print(pokemon[0]["name"])
print(pokemon[0]["starter"])
print(pokemon[2]["type2"])