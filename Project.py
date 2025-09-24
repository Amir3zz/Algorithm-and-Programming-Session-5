def make_recipe(name, ingredients, steps, qty, cooking_time=None, difficulty=None):
    recipe = {
        "Name": name,
        "Ingredients": ingredients,  
        "Steps": steps,              
        "Quantity": qty,
        "Cooking Time": cooking_time,
        "Difficulty": difficulty
    }
    return recipe

ingredients1 = [
    {"name": "Chicken", "qty": "500g"},
    {"name": "Butter", "qty": "50g"},
    {"name": "Garlic", "qty": "2 cloves"}
]
steps1 = [
    "Cut the chicken into pieces.",
    "Melt butter in a pan.",
    "Add garlic and chicken, cook until done."
]

ingredients2 = [
    {"name": "Pasta", "qty": "200g"},
    {"name": "Tomato Sauce", "qty": "100ml"},
    {"name": "Cheese", "qty": "50g"}
]
steps2 = [
    "Boil the pasta.",
    "Heat tomato sauce.",
    "Mix pasta with sauce and top with cheese."
]

recipe1 = make_recipe("Butter Chicken", ingredients1, steps1, 1, "30 min", "Medium")
recipe2 = make_recipe("Pasta", ingredients2, steps2, 2, "20 min", "Easy")

print(recipe1)
print(recipe2)