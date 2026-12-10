# Objective
You will write code to receive inputs for a mad-lib style word game. I've written the 
mad-lib frame for you; your job is to ask the user for inputs of a certain type and perform necessary checks and changes before returning the input value. The surrounding text of the mad lib is in its own file to preserve the surprise, so no peeking!
## Learning goals
After completing this exercise, you will be able to ask for, cast, and save inputs, and check if it matches certain criteria.
## A note on methods
Python has [documentation for string methods](https://docs.python.org/3/builtins/stdtypes.html#text-and-binary-sequence-type-methods-summary) that you can refer to. Here are a few keywords to search.
- `.upper()`, `.lower()` and `.title()` 
- `.startswith()` and `.endswith()` 
# Your tasks
This homework involves fourteen variables. Your job is to ask the user to enter a value for each one and make sure it's in the right format before you continue.
1. make the `fill_in_blanks()` function.
2. make the `get_move_verb()` function.
3. make the `get_adverb()` function.
4. make the `get_plural_noun()` function.
## Task 1: `fill_in_blanks()`
for all the following variables, write a corresponding input statement and manipulate it as needed to comply with the directions (ex. casting to a type other than string, or saving in all caps). make sure that when you save each input, the variable name is identical to the ones shown below.
`profname`: get the name of the user's CSC110 professor and ensure that it prints with the first letter capitalized regardless of the user's input.
`temperature_adj, tech_adj, student_adj`: get the values for these three variables all at once (i.e., with only one input statement, all on one line).
`bev_noun`: ask for the name of a drink or beverage.
`move_verb`: call `get_move_verb()` -- you will build this function later. 
`smith_building_name`: ask the user for the name of a building on Smith's campus and save it in title case.
`tech_noun`: ask for the name of a device or piece of technology.
`onomatopoeia`: ask for a sound effect, save it in all caps, and ensure it prints with an exclamation point.
`superlative`:  ask for a superlative (ex. pinkest, sleepiest, best).
`verb_sequence`: ask for a phrase starting with a verb that describes an action (ex. drink a glass of orange juice, run a marathon)
`adverb`: call `get_adverb()` -- you will build this function later.
`int_students`: ask the user for a whole number, save it as an integer, and add 1.
`plural_noun`: call `get_plural_noun()` -- you will build this function later.
## Task 2: `get_move_verb()`
the user will put in a number that corresponds to a mystery verb, with a value that the user won't know until the full madlib is complete.
1. ask the user for a number between 1 and 4.
2. if they enter a value outside of that range, print "Read the instructions again and only come back once you've thought about the consequences of your actions." Then make them try again until they give a valid input.
3. have the function return a different verb for each valid integer input:
- 1 should return "meander"
- 2 should return "boogie"
- 3 should return "cartwheel"
- 4 should return "prance"
## Task 3: `get_adverb()`
the user will put in a word, and you will check if it ends in -ly before accepting it. while it's true that not all adverbs end in -ly, this is an easy condtion to check and generally works.
1. ask the user for an adverb.
2. check if the adverb ends with -ly. If it doesn't, make them try again until they give a valid input.
3. return the valid adverb in title case (because it is at the beginning of a sentence).
4. make sure that any capitalization will be ignored -- both "crunchily" and "CRUNCHILY" should be considered a valid input.
## Task 4: `get_plural_noun()`
similarly to the `get_adverb()` function, the user will enter a string, and the function will only accept plural nouns by checking if the string ends in -s. although there are plural nouns that don't end in -s, like moose, geese, and fungi, we will ignore these irregulars because English is strange.
1. ask the user for a plural noun.
2. check if the noun ends with -s. If it doesn't, make them try again until they give a valid input.
3. return the valid noun.
4. make sure that any capitalization will be ignored -- both "leaves" and "LEAVES" should be considered a valid input.
# Grading

## Grading criteria:

### General
The submission:

  * **IMPORTANT**: If your code does not compile, you get 0% of your grade so make sure you run your code often (to avoid syntax or runtime errors) and you always have it in a "running" state, even if it does not get the desired results.
  * Your grade will be the percentage of tests you pass.
  * You have any imports on the top, you added Docstrings (or -5%),
  * You added a few small but informative comments (or -5%)
### Operations
  The program:
  - passes all tests.
Note: before submitting, you should check all the boxes that you actually completed like this:
- [x] this is a checked box
The submission (check boxes after you complete each step):
- [ ] you added your name to the top comments of the python file
- [ ] runs without syntax errors (or -50%)
- [ ] adds a few small but informative comments (or -5%)
- [ ] adds docstrings to each function (or -5%)
- [ ] Passes all tests (or lose points per missed test). If you do not pass all tests, do not check this box
- [ ] You checked the correct boxes
## Submitting
Submit to Gradescope before the due date/time.