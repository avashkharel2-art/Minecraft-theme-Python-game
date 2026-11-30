room = 'Beginning'
coins = 0
game_running = True
while game_running:
  if room == 'Beginning':
    print("You just spawned in a jungle inside minecraft. To your left, there is a big home with a spruce door with two diamond slots. To your right, a congusted, stone cave")
    print("If you want to try to unlock the spruce door, enter '1'. To enter the congusted stone cave, enter '2'")

    answer = input("1-2: ")

    if answer == "1":
      room = "door"
    elif answer == "2":
      room = "congusted"
    else:
      print("Don't You understand the instructions? Enter '1' or '2' only!")
      
  elif room == "door":
    if coins >= 2:
      print("Bingo! You won the game!!!")
      game_running = False
    else:
      print("You need two diamonds to get through this door, but you only have " + str(coins) + "!")
      room = 'Beginning'

  elif room == "congusted":
    print("You have entered the congusted stone cave. To your left, you see a minecart track leading to a dark passage. To your right, you see a glimmer of light, possibly orange lava.")
    print("Enter '1' to explore the dark passage, enter '2' to investigate the glimmer of light, enter '3' to go back to the beginning room")

    answer = input("1-3: ")

    if answer == "1":
      room = "Dream SMP"
    elif answer == "2":
      room = "Donut SMP"
    elif answer == "3":
      room = "Beginning"
    else:
      print("Don't You understand the instructions? Enter '1', '2', or '3' only!")
      
  elif room == "Dream SMP":
    print("You see in front of you the following puzzle:")
    print("Who in the Dream SMP is known as The Blood God?")
    print("Choose your answer below:")
    print("a: Sapnap")
    print("b: Tommyinnit")
    print("c: Technoblade")
    print("d: Dream")

    answer = input("a-d: ").lower()

    if answer == "a" or answer == "b" or answer == "d":
      print("Sorry, that is incorrect")
    elif answer == "c":
      print("Blood for the blood god! You have been awarded 1 diamond")
      coins += 1
      room = "congusted"
    else:
      print("Don't You understand the instructions? You moron! You fool!")
      
  elif room == "Donut SMP":
    print("Who does Dr Donut ask to pull his pearl?")
    print("Type in small letters for the answer to the question above:")

    answer = input("Type out your answer: ").lower()

    if answer == "farex":
      print("Farex! Pull my pearl. One diamond has been awarded")
      coins += 1
      room = "congusted"
    else:
      print("Watch some minecraft vidoes kid. It makes you better at math.")
print("")