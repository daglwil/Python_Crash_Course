colours = ['red', 'blue', 'yellow']
message = "My favourite colour is " + colours[-1] + "."
print(message)

colours.append('green')
print(colours)

colours.insert(0, 'pink')
print(colours)

del colours[0]
print(colours)

popped_colour = colours.pop()
print(colours)
print(popped_colour)

colours.remove('blue')
print(colours)


