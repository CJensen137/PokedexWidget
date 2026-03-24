import random
import tkinter as tk

pokedex = "C:\\Users\\chamb\\OneDrive\\Documents\\Pokemon\\List_of_Pokemon\\pokemon_names.txt"
input_text = ""

def select_pokemon():
    with open(pokedex, 'r') as file:
        pokemon = file.readlines()
    return random.choice(pokemon).strip()

def on_select():
    pokemon = select_pokemon()
    result_label.config(text=f"Your random Pokémon is: {pokemon}")

def on_find(entry):
    entry_value = entry.get()
    try:
        index = int(entry_value) - 1
        with open(pokedex, 'r') as file:
            pokemon = file.readlines()
        if 0 <= index < len(pokemon):
            selected_pokemon = pokemon[index].strip()
            result_label.config(text=f"Pokémon #{index + 1} is: {selected_pokemon}")
        else:
            result_label.config(text="Index out of range. Please enter a valid number.")
    except ValueError:
        result_label.config(text="Invalid input. Please enter a number.")

def on_find_name(entry):
    entry_value = entry.get().strip().lower()
    with open(pokedex, 'r') as file:
        pokemon = [line.strip().lower() for line in file.readlines()]
    if entry_value in pokemon:
        index = pokemon.index(entry_value) + 1
        result_label.config(text=f"{entry_value.title()} is Pokémon #{index}.")
    else:
        result_label.config(text="Pokémon not found. Please enter a valid name.")

def enter_input(entry):
    if entry.get().isdigit():
        entry.bind("<Return>", lambda event: on_find(entry))
    else:
        entry.bind("<Return>", lambda event: on_find_name(entry))

def create_gui():
    window = tk.Tk()
    window.title("Pokémon Selector")

    instruction_label = tk.Label(window, text="Click the button to select a random Pokémon, or type a number to find a pokemon:")
    instruction_label.pack(pady=10)

    select_button = tk.Button(window, text="Select Random Pokémon", command=on_select)
    select_button.pack(pady=5)

    entry = tk.Entry(window)
    entry.pack(pady=5)

    keyboardenter_label = tk.Label(window, text="(Press Enter after typing a number or name)")
    keyboardenter_label.pack(pady=5)

    entry.bind("<KeyRelease>", lambda event: enter_input(entry))

    global result_label
    result_label = tk.Label(window, text="")
    result_label.pack(pady=10)

    select_button = tk.Button(window, text="Quit", command=window.quit)
    select_button.pack(pady=5)

    window.mainloop()

if __name__ == "__main__":
    create_gui()