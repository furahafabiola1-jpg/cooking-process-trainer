"""Recipe data and templates for StepCook."""
from typing import Dict


def _local_recipe_template(dish_name: str) -> dict | None:
    """Return a simple offline recipe dict for a few common dishes.

    Returns None when no template is available.
    """
    n = dish_name.lower()
    if 'pizza' in n:
        return {
            'name': 'Quick Margherita Pizza',
            'servings': '2-3',
            'prep_time': '15 min',
            'cook_time': '12-15 min',
            'ingredients': [
                '1 ready-made pizza base (or flatbread)',
                '3–4 tbsp tomato sauce',
                '100g shredded mozzarella',
                'Fresh basil leaves',
                '1 tbsp olive oil',
                'Salt and pepper to taste'
            ],
            'steps': [
                'Preheat oven to 230°C (450°F).',
                'Place the pizza base on a baking sheet or tray.',
                'Spread tomato sauce evenly over the base, leaving a small border.',
                'Sprinkle shredded mozzarella over the sauce.',
                'Bake for 12–15 minutes until cheese is melted and crust is golden.',
                'Remove, drizzle with olive oil, add fresh basil, slice and serve.'
            ],
            'tips': [
                'Use a hot oven for a crisp crust.',
                'Add vegetables or cooked protein before baking for variety.'
            ],
            'safety': [
                'Use oven mitts when handling hot trays.',
                'Ensure cheese and toppings reach safe temperatures.'
            ]
        }
    if 'pasta' in n:
        return {
            'name': 'Simple Tomato Pasta',
            'servings': '2',
            'prep_time': '10 min',
            'cook_time': '12 min',
            'ingredients': [
                '200g dried pasta',
                '1 cup tomato sauce',
                '1 small onion, chopped',
                '1 clove garlic, minced',
                '2 tbsp olive oil',
                'Salt and pepper'
            ],
            'steps': [
                'Boil pasta in salted water according to package instructions and drain.',
                'Heat oil in a pan, sauté onion and garlic until soft.',
                'Add tomato sauce, simmer 3–5 minutes and season.',
                'Toss pasta with sauce and serve.'
            ],
            'tips': ['Reserve some pasta water to loosen the sauce if needed.'],
            'safety': ['Be careful with hot boiling water.']
        }
    if 'egg' in n or 'omelette' in n or 'mayai' in n.lower():
        return {
            'name': 'Simple Omelette',
            'servings': '1',
            'prep_time': '3 min',
            'cook_time': '4 min',
            'ingredients': [
                '2 eggs',
                '1 tbsp milk (optional)',
                'Salt and pepper',
                '1 tsp butter or oil'
            ],
            'steps': [
                'Beat eggs with milk, salt and pepper.',
                'Heat butter in a non-stick pan over medium heat.',
                'Pour egg mix, cook until nearly set, fold and serve.'
            ],
            'tips': ['Cook on moderate heat to avoid browning too fast.'],
            'safety': ['Ensure eggs are cooked fully if concerned about raw eggs.']
        }
    if 'fish' in n or 'fry' in n and 'fish' in n:
        return {
            'name': 'Pan-Fried Fish Fillet',
            'servings': '1-2',
            'prep_time': '10 min',
            'cook_time': '8-12 min',
            'ingredients': [
                '1 fish fillet (tilapia, cod or similar)',
                'Salt and pepper',
                '1 tbsp oil',
                'Lemon wedges (optional)'
            ],
            'steps': [
                'Pat the fish dry and season both sides with salt and pepper.',
                'Heat oil in a non-stick pan over medium-high heat.',
                'Place the fillet skin-side down (if applicable) and cook 3-5 minutes until golden.',
                'Flip and cook the other side 2-4 minutes until cooked through.',
                'Serve with lemon wedges.'
            ],
            'tips': ['Do not overcrowd the pan; cook fillets in a single layer.'],
            'safety': ['Ensure fish reaches safe internal temperature and handle hot oil carefully.']
        }
    return None


# Full recipes copied from the Kivy app to keep parity
RECIPES: Dict[str, Dict[str, list]] = {
    "English": {
        "Fried Eggs": [
            "Gather ingredients — 2 eggs, salt, oil.",
            "Heat oil in a frying pan.",
            "Crack the eggs into the pan.",
            "Sprinkle salt and cook for 2–3 minutes.",
            "Flip the eggs if you like both sides cooked.",
            "Remove from pan and serve hot."
        ],
        "Boiled Rice": [
            "Rinse the rice in clean water.",
            "Add water (2 cups for 1 cup rice) to a pot.",
            "Add salt and bring to a boil.",
            "Reduce heat, cover, and simmer for 15 minutes.",
            "Turn off heat and let rest for 5 minutes.",
            "Fluff rice with a fork and serve."
        ],
        "Nsima": [
            "Boil water in a pot.",
            "Add 1 cup of maize flour and stir to make a porridge.",
            "Let it cook for 2–3 minutes.",
            "Gradually add more maize flour while stirring continuously.",
            "Keep stirring until thick and smooth.",
            "Cover and let it steam for 5 minutes before serving."
        ],
        "Chips / French Fries": [
            "Peel and cut potatoes into strips.",
            "Heat oil in a deep pan.",
            "Add potatoes and fry until golden and crispy.",
            "Sprinkle salt and serve hot."
        ],
        "Vegetable Stir-Fry": [
            "Chop vegetables (carrots, cabbage, onion, pepper).",
            "Heat oil in a pan.",
            "Add onions and fry 1 minute.",
            "Add vegetables and stir-fry 3–5 minutes.",
            "Add salt and serve warm."
        ],
        "Beans Stew": [
            "Soak beans overnight or use pre-cooked beans.",
            "Fry onions and tomatoes.",
            "Add beans, salt, and water.",
            "Simmer 10 minutes and serve."
        ],
        "Chicken Stew": [
            "Cut chicken into pieces and wash.",
            "Heat oil and fry onions until golden.",
            "Add tomatoes and cook to make sauce.",
            "Add chicken, salt, and spices.",
            "Add water and simmer 25-35 minutes.",
            "Serve with rice or nsima."
        ],
        "Mandazi": [
            "Mix flour, sugar, baking powder and milk.",
            "Knead dough until soft.",
            "Roll and cut into shapes.",
            "Heat oil and fry until golden.",
            "Serve warm."
        ]
    },

    "Swahili": {
        "Mayai ya Kukaanga": [
            "Tayarisha mayai 2, chumvi, mafuta.",
            "Pasha mafuta kwenye kikaangio.",
            "Vunja mayai ndani ya kikaangio.",
            "Nyunyiza chumvi na pika dakika 2–3.",
            "Geuza upande wa pili ukipenda.",
            "Toa na tumia moto."
        ],
        "Mchele wa Kuchemsha": [
            "Osha mchele vizuri.",
            "Weka maji (vikombe 2 kwa 1 cha mchele) sufuriani.",
            "Ongeza chumvi na chemsha.",
            "Funika na pika dakika 15 kwa moto mdogo.",
            "Zima moto na acha ipumzike dakika 5.",
            "Koroga na uma na tumia."
        ],
        "Nsima": [
            "Chemsha vikombe 4 vya maji.",
            "Ongeza kikombe 1 cha unga wa mahindi na koroga.",
            "Pika dakika 2–3.",
            "Ongeza unga kidogo kidogo ukikoroga.",
            "Koroga hadi iwe mzito.",
            "Funika uivuke dakika 5."
        ],
        "Chips": [
            "Menya na ukate viazi vipande virefu.",
            "Pasha mafuta mengi.",
            "Kaanga viazi hadi vya dhahabu.",
            "Nyunyiza chumvi na tumia moto."
        ],
        "Mboga za Kukaanga": [
            "Kata mboga (karoti, kabichi, kitunguu, pilipili).",
            "Pasha mafuta na kaanga kitunguu.",
            "Ongeza mboga na koroga dakika 3–5.",
            "Ongeza chumvi na tumia."
        ],
        "Maharage": [
            "Loweka maharage usiku kucha au tumia yaliyochemshwa.",
            "Kaanga kitunguu na nyanya.",
            "Ongeza maharage, chumvi na maji.",
            "Chemsha dakika 10 na tumia."
        ],
        "Kuku wa Mchuzi": [
            "Kata na osha vipande vya kuku.",
            "Kaanga kitunguu hadi kigae.",
            "Ongeza nyanya na upike mchuzi.",
            "Ongeza kuku, chumvi na viungo.",
            "Weka maji kidogo na pika dakika 25–35.",
            "Tumia na wali au ugali."
        ],
        "Mandazi": [
            "Changanya unga, sukari, baking powder na maziwa.",
            "Kanda unga hadi laini.",
            "Tandaza na kata umbo unalopenda.",
            "Kaanga hadi ziwe za kahawia ya dhahabu.",
            "Tumia moto."
        ]
    }
}
