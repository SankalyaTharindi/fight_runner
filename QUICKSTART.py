"""
QUICK START GUIDE - Follow these steps in order
================================

Note: This guide uses Python. Each file has comments (lines starting with #)
that explain what the code does. READ THEM!

STEP 1: Install Python Dependencies
====================================
Open terminal/command prompt and navigate to the project folder:
  
  cd /home/sankalya/Documents/Projects/fighter_game
  
Then install pygame:

  pip install -r requirements.txt

STEP 2: Run the Game
====================
From the same folder, run:

  python src/game.py

You should see a dark window with a menu. Press SPACE to start!

STEP 3: Learn the Game Controls
================================
- Arrow Keys (or A/D): Move left/right
- W or SPACE: Jump
- X: Attack
- P: Pause
- ESC: Quit

STEP 4: Understand the Code
============================
Open the files in order and read the comments:

1. src/game.py         - The main game loop (start here!)
2. src/player.py       - The player character class
3. src/obstacle.py     - Fireball obstacles
4. src/ui.py           - UI/menu rendering
5. src/weapon.py       - Weapon system (not yet used in game)

STEP 5: Make Your First Change
===============================
Try modifying these values in player.py:

1. Find: self.speed = 5
   Change to: self.speed = 10
   (Player will move faster!)

2. Find: self.health = 100
   Change to: self.health = 200
   (Player starts with more health!)

3. Save the file and run: python src/game.py
   See your changes!

STEP 6: Understanding Python Basics
====================================
As you read through the code, you'll encounter:

VARIABLES:
  self.health = 100  # Stores a number
  self.name = "Player"  # Stores text
  self.velocity = [5, 0]  # Stores a list

FUNCTIONS:
  def update(self):  # Does something when called
      print("Updating!")
  
  update()  # Call it like this

CLASSES:
  class Player:  # Groups related code together
      def __init__(self):
          self.health = 100

IF STATEMENTS:
  if self.health > 0:
      print("Still alive!")
  elif self.health == 0:
      print("Dead!")

LOOPS:
  for weapon in weapons:
      print(weapon.name)

STEP 7: Common Modifications to Try
====================================
1. Change the colors:
   In player.py, find: self.color = (100, 200, 255)
   Change to: self.color = (255, 100, 50)

2. Change the difficulty:
   In obstacle.py, find: self.speed = 6
   Change to: self.speed = 5

3. Change the damage:
   In game.py, inside check_collisions(), find: 10 or 5
   Change the numbers!

STEP 8: Next Features to Add (Challenge Yourself!)
===================================================
1. Add points for defeating enemy (it's partially there!)
2. Add multiple levels
3. Implement weapon system from weapon.py
4. Add sound effects
5. Add combo attacks
6. Add health pickups
7. Create a shop to buy weapons

TROUBLESHOOTING
===============
Error: "No module named 'pygame'"
- Run: pip install -r requirements.txt
- Make sure you're in the right folder

Error: "ModuleNotFoundError: No module named 'src'"
- Make sure you're running from the fighter_game folder
- Run: python src/game.py

Window doesn't respond:
- Check the terminal for error messages
- Common issue: forgetting to call pygame.display.flip()

Questions to Ask Yourself While Reading Code
==============================================
1. What does this line do?
2. Why do we use self.x instead of just x?
3. What would happen if I change this number?
4. How does this class relate to other classes?
5. Where is this function/variable used?

Remember: Learning to code is like learning anything - be patient with yourself,
experiment, try things, break things, fix them, and learn!
"""

print(__doc__)
