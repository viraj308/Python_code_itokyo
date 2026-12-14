game_title = "Snakes and Ladders\nTwo Players Race To Square 100"
print(game_title)


first_player_name = input("Enter The First Player Name: ")
second_player_name = input("Enter The Second Player Name: ")

print("First Player: ", first_player_name)
print("Second Player: ", second_player_name)

first_player_position = 0
second_player_position = 0

player_die_value = int(input("Enter Player Die [1-6]: "))
print("Player Roll: ", player_die_value)

computer_die_value = int(input("Enter Player Die [1-6]: "))
print("Computer Roll: ", computer_die_value)

print()

print("Setup and Rolls")
print("First Player: ", first_player_name)
print("Second Player: ", second_player_name)
print("Player Roll: ", player_die_value)
print("Computer Roll: ", computer_die_value)

print("Matchup: ",first_player_name, " vs ", second_player_name)
