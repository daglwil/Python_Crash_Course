players = ['bob','jim','tom','sam']
print(players[-2:])
print("Here are the first 3 players in the team: ") 
for player in players[:3]:
	print(player.title())

my_fruits = ['apples','pears','bananas','mangoes']
friend_fruits = my_fruits[:]

my_fruits.append('oranges')
print("My favourite fruits are:")
print(my_fruits)
print("His favourite fruits are:")
print(friend_fruits)



