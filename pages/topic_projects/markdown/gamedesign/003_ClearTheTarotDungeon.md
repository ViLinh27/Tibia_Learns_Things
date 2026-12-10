# <u>**Clear the Tarot Dungeon**</u>

- Text based python version of the clear the dungeon game (solitaire variant)
- This is an experiment to see if the rules work with tarot cards

---

## <u>The original rules</u>

- The original game is by Mark S. Ball
- I'll be using the rules found here as a template:
  - [link to rules](https://docs.google.com/document/d/1BBPusx0Q_UM7vo8i5Yzuk7UyrWBf3PvjdDsx_h-qHwQ/edit?tab=t.0)
- The goal of this game is to kill all the monsters in the dungeon. In this game, all face cards are the monsters so there are 12 of them.

### How the original game works with a standard deck of cards

- #### setup
  - seperate all face cards from the deck to use as the dungeon monsters
  - The rest of the deck (Aces - 10, Jokers), make up the power deck.
  - SHuffle the dungeon monster deck and eal out four columns face down with three cards in each column.
  - Flip top most card of each column to reveal first set of monsters.
  - Shuffle power deck and place it face down in front you
- #### Gameplay loop (primary)
  - Draw => Attack => Kill => Draw
- You draw three cards from the power deck for a hand.
  - Each monster has a point value
  - If the sum of two cards is = or > monster value, you can use the third card to defeat the monster, but the third card has to match the suit
  - if monster is defeated, you remove the defeated monster deck and the three attack cards and put into the clear pile
- jokers are wild cards that can be used from 1- 10 points or any suite for a trigger card
- the damage bar is for any card that cannot be played during a monster battle. If you get seven cards in the damage bar you lose the game
- #### you win when all monsters are defeated
- #### Scoring
  - cards you have left in the power deck summed up is your score. The three cards in your attack hand don't count.

### Variations

- There are variations explained in the original rules with special abilities but I'm not focusing on that for the tarot variation.

### Different Dungeon layouts

- The four columns of three cards each is the beginner layout
- There different variations to check out in the original rules to change up difficulty.
- layout change will probably be implemented more when i have a visual game of Clear the Tarot Dungeon
- To start out in this text based game, I'll probably just ignore layout for now.
  - Each monster will have to be defeated one by one

---

## <u>The goal of this project</u>

- The goal of this mini project is to make a tarot friendly version of the Clear the Dungeon Game.
- The challenge is to figure out how to use the major arcana in the game design.
- I'll start out in python for a text based game to see how the idea is playable.
  - if successful, I'll make a visual version of this idea.

### Game Design Concepts to take away from this

- adding rules to an existing game means I can analyze how this game was designed without needing to start from scratch.

#### Secondary Gameplay loops

- When attacking
  - Draw => add up number => Draw

#### Player goal

- Defeat all the monsters in the dungeon

#### Opposition/ Challenge to player goal

- chance that cards drawn won't be enough to defeat a monster

---

## <u>Notes</u>

- I'll be testing out different use cases for the major arcana with this project.
- Below are some of the ideas I'll be testing and how they would fair in a Tarot friendly CLear the Dungeon style game.
- Consider that because this is text based and a project with the purpose of experimenting, I have elected to ignore the layouts option for Clear the DUngeon for now.
  - So the gameplay will involve defeating the monsters one by one.

---

### Variation 1: Major Arcana are more advanced bosses

- Since we're defeating eadch monster one by one for now, with no special card layout, this simplifies the software design. I can't worry about the layout until I get the gamplay to work (especially in text based).
- I'm going through the gameplay iteratively, but something I've noticed is that it's not too enjoyable in a text based game when some mechanics are automatic and the player doesn't do much, so I'll need to at least make the user press enter to go the next stage of the game (for example).

#### Debug log

- The biggest bug I had so far was naming one of my files the same thing as a variable.
  - I had moved some methods dealing with monsters from the play file to a separate file called monsters, but the issue was there was a variable called monsters that acted as the deck of face cards and major arcana cards. So when I'm calling on a method inside monsters.py that involves popping from a list, python looks at the variable called monsters first.
  - I renamed the monsters.py file into monsters_play.py
    - This holds the methods for drawing a monster card and looking for what points you need to beat said monster.
- So far my bugs mainly involve typos, some of the names I give to my variables are pretty similar so it's easy for me to miss something like a missing or extra "s".
- Another bug was trying to figure out how to pass the right deck of cards effectively from the original start menu onto the play.py file to make sure the attack loop works correctly.
- This bug involves the fact that the trigger card drawn does not match a suit of a major arcana card. The issue is that major arcana cards are supposed to be wild card monsters that can match any suit
  - I need to get the power deck cards to all match suit of the major arcana card monsters
  - The way I tested it was changing the checkers inside suit_matcher() to look more like this:

    ```
    def suit_matcher(trigger_card, drawn_monster):
      if trigger_card and drawn_monster:
          trigger_suit = trigger_card.split("_")[0]
          monster_suit = drawn_monster.split("_")[0]
          print(f"Trigger card suit: {trigger_suit}, Monster suit: {monster_suit}")  # Debugging line
          suit =  trigger_suit == monster_suit

          if drawn_monster not in cards.majorArcana:
              if suit:
                  return True
              else:
                  return False
          elif drawn_monster in cards.majorArcana:
              return True
      return False
    ```

- The checker for making sure you lose when damage bar reaches 7 cards doesn't seem to work
  - I tried adding an extra checker inside the attack_round() to account for the attack loop (the only other time I have a damage bar checker is during the first round of attack)
- Another bug encountered: What to do when the suit of teh trigger card does not match the monster suit (minor arcana)
  - I'm trying to see if i need to make a mechanic where player can come back to this dungeon while adding the unsuccessful cards to the damage bar
    - I probably need to move the checker to it's own method in case recursion is needed
- I forgot to clear the damage bar after quitting or losing because replaying doesn't work (I have too many cards in the damage bar).

---

### Variation 2: Major arcana are health potions to help with damage bar

#### Debug log

---

### Variation 3: Major Arcana act as wildcards like jokers in standard playing card decks

#### Debug log

---

### Variation 4: Combining the rules

#### Debug log

---
