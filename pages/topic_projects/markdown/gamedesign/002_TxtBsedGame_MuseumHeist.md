# I don't get payed enough for this

- a text based game with an original story

## The gamplay

### Story

- You work at the local metropolitan museum. You are on closing shift. You hear a noise that doesn't sound normal because it's just you and the on duty night guard left.
- You can either go home or investigate.

## what i apply from the reference material

- ### Gameplay Loops
  - Primary narrative loop
    - read narrative scene => (player) chooses narrative choices => choice changes stats and which narrative scene to go to => read narrative scene
    - read narrative scene
      - player reads story block
    - player choooses choice
      - player is given choice based on stats and narrative
    - choice changes stats/ where to go next
      - next story block will depend on stats and choice of player
  - Secondary exploration loop
    - Target => Nav => Survey => Survey
    - Target
      - looking for clues
    - Nav
      - look through the area to see if there are any clues
    - Survey
      - If area has been looked through, look for new area that could have clues

- ### Player Goal
  - Figure out the story mystery with reasonably intact stats (charisma, stealth)
- ### Opposition/ Challenge to player goal
  - Some choices will make certain stats go down and if they're too low, you can lose the game
  - Some areas will have clues to look for, others could be red herrings
- ### Branching Pattern.
  - The Branch and Bottleneck pattern or the Quest pattern seems to be the most practical.
    - Basically the story will branch out but rejoin into a common story beat for both patterns.
    - Both have state tracking (relatively)
    - but with Quest, you get small clusters of story beats where player has multiple ways to approach situation, and a few narrow branches that lead to winning story beats
    - According to heterogenoustasks, branch and bottleneck are better for time based games while quest is better for exploration based games
  - Based on info above, I'll have to choose the Quest pattern because of the exploration based gameplay

## How I will build this game

- ChoiceScript from choice of games will help me focus on the game first, and not get too distracted by the art.
- The syntax looks very similar to Ren'py (the visual novel game engine), so that helps in learning ChoiceScript quickly
