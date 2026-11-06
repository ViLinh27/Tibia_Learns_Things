# Important ChoiceScript Commands and Techniques

- url: https://www.choiceofgames.com/make-your-own-games/important-choicescript-commands-and-techniques/

## Other Important Commands

- `*title`
- `*author`
- `*ifid`
- `*temp`
- `*comment`
- `*page_break`
- `*input_text`
- `*fake_choice`
- `*image`
- `*save_checkpoint`

## Percentile Stats and Fairmath

- stats are between 0 and 100 usually
- Here's some commands that help keep between 0 and 100
  - `*set leadership %+20`
  - `*set strength %-10`
  - The `%+` and `%-` are the 'fairmath' operators
    - So as the leadeship example gets higher, it gets harder to increase and easier to decrease.
- More on fairmath
  - basically big scores are harder to increase while small scores are easy to increase
  - Ex:
    - (90 %+ 20) = (90 + 2) = 92
    - (10 %+ 20) = (10 + 18) = 28
  - Same thing goes for subtraction but other wawy: big scores easy to decrease, small are easy to decrease
    - (90 %- 20) = (90 - 18) = 72
    - (10 %- 20) = (10 - 2) = 8
  - 50 doesn't have that difference so it's just as easy to increase or decrease
- Recommendation: only use Fairmath to update **<u>percentages</u>**
  - pointers for how to allocate points using Fairmath
    - Fairmath usually has half effect of simple addition
      - %+ 20 is basically +10
    - small bump do %+10, large bump do %+40
    - player with 50% skill has average ability
    - skill of 60% is good, 70% is excellent
    - 80% is almost impossible

## Types of \*if statements

- Equality and inequality works like python from the looks of it (and some javascript), it's not exactly like python
  - =40, !=40 , >40,<40, <=40
- And/ or etc need paranthesis and look more like python
  - (expression) and (expression)
  - (expression) or (expression)
  - not (expression)
- You can compare text with a basic =
  - name = "Jamie"
  - "2" = 2 is apparently true here
- This is how you set vars to true or false
  - `*set finished false`
  - `*set correct guess = "blue"`

## multireplace with @{}

## Conidtional Options

## Subroutines with *gosub and *gosub_scene
