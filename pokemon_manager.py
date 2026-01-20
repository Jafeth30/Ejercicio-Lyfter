import json

with open("pokemon.json", "r", encoding="utf-8") as file:
    pokemons = json.load(file)

print("Current pokemons in file :", pokemons)

name =input("Pokemon Name:")
type_ = input("Pokemon Type:")
level = int(input("Pokemon Level:"))

new_pokemon = {
    "name": name,
    "type": type_,
    "level": level
}

print("New pokemon (not saved yet):", new_pokemon)

updated_pokemons = pokemons + [new_pokemon]

print("updated list (about to be  saved):", updated_pokemons)

with open("pokemon.json", "w" , encoding = "utf-8")as file:
    json.dump(updated_pokemons, file, indent=4)

print("Pokemon saved .")

