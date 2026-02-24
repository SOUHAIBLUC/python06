#!/usr/bin/env python3

def validate_ingredients(ingredients: str) -> str:

    ingredients_lower = ingredients.lower()

    valid_elements = ['fire', 'water', 'earth', 'air']

    is_valid = any(element in ingredients_lower
                   for element in valid_elements)

    if is_valid:
        return f"{ingredients} - VALID"
    else:
        return f"{ingredients} - INVALID"
