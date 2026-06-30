# v1 problem 1-8 pokemon -----------------------------------------------------------------------------------------------------
class Pokemon:
    def __init__(self, name, types):
        self.name = name
        self.types = types
        self.is_caught = False

    def catch(self):
        self.is_caught = True

    def choose(self):
        if self.is_caught:
            print(f"{self.name} I choose you!")
        else:
            print(f"{self.name} is wild! Catch them if you can!")

    def add_type(self, new_type):
        self.types.append(new_type)

    def print_pokemon(self):
        print({
            "name": self.name,   
            "types": self.types, 
            "is_caught": self.is_caught 
        })

def get_by_type(my_pokemon, pokemon_type):
        result = []
        for pokemon in my_pokemon:
            if pokemon_type in pokemon.types:
                result.append(pokemon)
        return result

def get_evolutionary_line(starter_pokemon):
    line = []
    current = starter_pokemon
    while current is not None:
        line.append(current.name)
        current = current.evolution
    return line
    
my_pokemon = Pokemon("Pikachu", ["Electric"])
squirtle = Pokemon("Squirtle", ["water"])

#3
squirtle.is_caught = True
squirtle.print_pokemon()

#4
my_pokemon = Pokemon("rattata", ["Normal"])
my_pokemon.print_pokemon()

my_pokemon.catch()
my_pokemon.print_pokemon()

#5
my_pokemon = Pokemon("rattata", ["Normal"])
my_pokemon.print_pokemon()

my_pokemon.choose()
my_pokemon.catch()
my_pokemon.choose()

#6
jigglypuff = Pokemon("Jigglypuff", ["Normal"])
jigglypuff.print_pokemon()

jigglypuff.add_type("Fairy")
jigglypuff.print_pokemon()

#7
jigglypuff = Pokemon("Jigglypuff", ["Normal", "Fairy"])
diglett = Pokemon("Diglett", ["Ground"])
meowth = Pokemon("Meowth", ["Normal"])
pidgeot = Pokemon("Pidgeot", ["Normal", "Flying"])
blastoise = Pokemon("Blastoise", ["Water"])

my_pokemon = [jigglypuff, diglett, meowth, pidgeot, blastoise]
normal_pokemon = get_by_type(my_pokemon, "Normal")
print(normal_pokemon)

# v1 problem 9 node class -----------------------------------------------------------------------------------------------------


# v1 problem 10 linking nodes -----------------------------------------------------------------------------------------------------


# v1 problem 11 mario party -----------------------------------------------------------------------------------------------------
class Node:
	def __init__(self, value, next=None):
		self.value = value
		self.next = next
          
node4 = Node("Toad")
node3 = Node("Wario", node4)
node2 = Node("Luigi", node3)
node1 = Node("Mario", node2)

print(node1.value, "->", node1.next.value)
print(node2.value, "->", node2.next.value)
print(node3.value, "->", node3.next.value)
print(node4.value, "->", node4.next)

# v1 problem 12 printing linked list -----------------------------------------------------------------------------------------------------
def print_linked_list(head):
    current = head
    values = []

    while current is not None:
        values.append(current.value)
        current = current.next
    print(" -> ".join(values))

print_linked_list(node1)



