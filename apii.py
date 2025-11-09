import requests

base_url ="https://pokeapi.co/api/v2/"


def get_pokemon_info(name):
  url = f"{base_url}/pokemon/{name}"
  response = requests.get(url)

  if response.status_code==200:
    pokemon_data=response.json()
    return pokemon_data
    # print(pokemon_data)

  else:
    print(f"failed to retrive data {response.status_code}")

# pokemon_name="pikachu"
pokemon_name="typhlosion"
# this is dictionary of pokemon info
pokemon_info= get_pokemon_info(pokemon_name)

# print(get_pokemon_info("pikachu"))

if pokemon_info:
  print(f"Name:{pokemon_info["name"]}")
  # print(f"Age:{pokemon_info["age"]}")
  print(f"Height:{pokemon_info["height"]}")
  print(f"Weight:{pokemon_info["weight"]}")