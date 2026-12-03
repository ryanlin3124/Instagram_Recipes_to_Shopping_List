# Instagram_Recipes_to_Shopping_List
PROJECT IDEA:
Instagram reels recipe vid to price estimator & shopping list

Will do in Python since main goal is to get better at Python

When Instagram link is plugged in, the bot will scan description for recipe

From recipe, user types in a store they want to use to look up price for

Will calc price from that

The easiest way and probably more accurate way to do this project would to be to prompt an AI once the captions are extracted and obtain list of ingredients that way. But that is boring, and skips the most interesting part of the project which is to somehow turn captions into an ingredient list.

The current idea is that I will train a text classifier ML model on ~50 captions, this bot will check if each line makes sense as a ingredient or something else. Then it will try to extract the ingredients from the captions. 

From there...
