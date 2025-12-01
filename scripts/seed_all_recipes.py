#!/usr/bin/env python
"""Comprehensive script to seed famous Indian, Bihari, and international recipes into the database"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'recipeapp.settings')
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
django.setup()

from django.contrib.auth.models import User
from recipes.models import Recipe

# Get or create demo chef user
demo_user, created = User.objects.get_or_create(
    username='master_chef',
    defaults={
        'email': 'masterchef@recipeapp.com',
        'first_name': 'Master',
        'last_name': 'Chef'
    }
)

all_recipes = [
    # INDIAN CLASSICS
    {
        'title': 'Butter Chicken (Murgh Makhani)',
        'description': 'Creamy and aromatic butter chicken with tender chicken pieces in a rich tomato-based gravy. A classic Indian restaurant favorite.',
        'ingredients': 'Chicken breast\nButter\nCream\nTomato puree\nOnions\nGarlic\nGinger\nCumin\nCoriander\nGaram masala\nChili powder',
        'instructions': 'Marinate chicken in yogurt and spices\nCook in tandoor or grill\nPrepare tomato gravy with onions, garlic, ginger\nAdd butter and cream\nCombine chicken with gravy\nSimmer for 10 minutes\nGarnish with cilantro',
        'calories': 350,
        'protein': 35.0,
        'fat': 18.0,
        'carbs': 12.0,
        'dietary_type': 'none',
        'is_shared': True,
    },
    {
        'title': 'Palak Paneer',
        'description': 'Soft paneer cheese cubes in a creamy spinach sauce. A nutritious Indian vegetarian delight loaded with iron and protein.',
        'ingredients': 'Paneer cheese\nSpinach\nCream\nOnions\nGarlic\nGinger\nTomatoes\nGaram masala\nCumin seeds\nChili powder',
        'instructions': 'Blanch and puree spinach\nCut paneer into cubes\nFry paneer until light golden\nPrepare onion-tomato base\nAdd spinach puree\nStir in cream and spices\nAdd paneer\nCook gently for 5 minutes',
        'calories': 280,
        'protein': 18.0,
        'fat': 20.0,
        'carbs': 10.0,
        'dietary_type': 'vegetarian',
        'is_shared': True,
    },
    {
        'title': 'Tandoori Chicken',
        'description': 'Marinated and roasted chicken with aromatic tandoori spices. A popular Indian appetizer with vibrant colors and bold flavors.',
        'ingredients': 'Chicken drumsticks\nYogurt\nTandoori masala\nLemon juice\nGarlic paste\nGinger paste\nGreen chilies\nCilantro\nSalt\nOil',
        'instructions': 'Cut chicken and make slits\nMarinate in yogurt, tandoori masala, and spices for 2-4 hours\nArrange on skewers\nCook in tandoor or oven at 425F for 25-30 minutes\nBaste with butter halfway\nCook until charred and fully cooked',
        'calories': 200,
        'protein': 28.0,
        'fat': 8.0,
        'carbs': 4.0,
        'dietary_type': 'none',
        'is_shared': True,
    },
    {
        'title': 'Chana Masala',
        'description': 'Spiced chickpea curry, a hearty and protein-rich vegetarian Indian dish perfect for lunch or dinner.',
        'ingredients': 'Chickpeas\nOnions\nTomatoes\nGinger-garlic paste\nGreen chilies\nCumin\nCoriander\nGaram masala\nTurmeric\nCilantro',
        'instructions': 'Soak and cook chickpeas or use canned\nHeat oil and add cumin seeds\nSauté onions until golden brown\nAdd ginger-garlic paste\nAdd tomatoes and spices\nAdd cooked chickpeas\nCook for 20 minutes\nGarnish with cilantro',
        'calories': 220,
        'protein': 12.0,
        'fat': 4.0,
        'carbs': 35.0,
        'dietary_type': 'vegan',
        'is_shared': True,
    },
    {
        'title': 'Aloo Gobi',
        'description': 'Crispy fried potato and cauliflower with aromatic spices. A popular Indian side dish that is dry and flavorful.',
        'ingredients': 'Potatoes\nCauliflower\nOnions\nTomatoes\nGinger-garlic paste\nTurmeric\nCumin\nCoriander\nGreen chilies\nCilantro',
        'instructions': 'Cut potatoes and cauliflower into florets\nHeat oil in large pan\nAdd cumin seeds and let splutter\nAdd onions and cook until golden\nAdd ginger-garlic paste and tomatoes\nAdd turmeric and chili powder\nAdd vegetables\nCook until tender, stirring frequently',
        'calories': 180,
        'protein': 5.0,
        'fat': 8.0,
        'carbs': 25.0,
        'dietary_type': 'vegan',
        'is_shared': True,
    },
    {
        'title': 'Rogan Josh',
        'description': 'Aromatic lamb curry with yogurt and spices. A Kashmiri-inspired Indian classic with deep, complex flavors.',
        'ingredients': 'Lamb meat\nYogurt\nOnions\nTomatoes\nGinger-garlic paste\nCumin\nCoriander\nCardamom\nCinnamon\nBay leaf\nCloves',
        'instructions': 'Cut lamb into cubes\nMarinate in yogurt and spices for 30 minutes\nHeat ghee and sauté onions until golden\nAdd ginger-garlic paste and cook\nAdd marinated lamb with marinade\nAdd tomatoes and spices\nCover and cook until lamb is tender (45 minutes)',
        'calories': 380,
        'protein': 42.0,
        'fat': 20.0,
        'carbs': 8.0,
        'dietary_type': 'none',
        'is_shared': True,
    },
    {
        'title': 'Khichdi',
        'description': 'Comfort food rice and lentil dish, often served with ghee and vegetables. A light and easily digestible meal.',
        'ingredients': 'Basmati rice\nMoong dal\nGhee\nOnions\nGinger\nGreen chilies\nCumin seeds\nTurmeric\nCilantro\nSalt',
        'instructions': 'Wash rice and dal thoroughly\nHeat ghee in pot\nAdd cumin seeds and let splutter\nAdd onions and cook until soft\nAdd ginger and chilies\nAdd rice and dal\nAdd water in 2:1 ratio\nAdd turmeric and salt\nCook until everything is soft and mushy',
        'calories': 250,
        'protein': 8.0,
        'fat': 6.0,
        'carbs': 44.0,
        'dietary_type': 'vegetarian',
        'is_shared': True,
    },
    {
        'title': 'Biryani (Hyderabadi)',
        'description': 'Fragrant rice dish with meat or vegetables layered with basmati rice and spices. A royal Indian one-pot meal.',
        'ingredients': 'Basmati rice\nMeat or vegetables\nYogurt\nOnions\nGinger-garlic paste\nSaffron\nMilk\nGhee\nCardamom\nCinnamon\nBay leaf',
        'instructions': 'Marinate meat in yogurt and spices for 1 hour\nParcook rice\nFry onions until golden and crispy\nLayer rice and marinated meat in pot\nAdd saffron soaked in milk\nDot with ghee\nCover and cook on high heat for 2 minutes\nReduce to low heat for 45 minutes\nLet rest for 5 minutes before serving',
        'calories': 420,
        'protein': 38.0,
        'fat': 16.0,
        'carbs': 38.0,
        'dietary_type': 'none',
        'is_shared': True,
    },

    # BIHARI SPECIALTIES
    {
        'title': 'Bihari Litti-Chokha',
        'description': 'Traditional Bihari stuffed bread with roasted vegetable curry. A wholesome, flavorful breakfast or lunch meal.',
        'ingredients': 'Wheat flour\nRoasted gram flour\nSpices\nPotato\nBrinjal\nTomato\nOnion\nGinger\nGarlic\nGreen chilies\nOil',
        'instructions': 'Prepare dough with wheat flour\nMake filling with roasted gram flour, onions, and spices\nStuff and shape into balls\nBake or roast over open flame until golden\nFor chokha: roast potato, brinjal, and tomato over flame\nMash and season with onion, ginger, garlic, and chilies',
        'calories': 320,
        'protein': 10.0,
        'fat': 8.0,
        'carbs': 52.0,
        'dietary_type': 'vegetarian',
        'is_shared': True,
    },
    {
        'title': 'Bihari Sattu Paratha',
        'description': 'Stuffed flatbread with roasted gram flour filling. A traditional Bihari breakfast favorite, nutritious and filling.',
        'ingredients': 'Wheat flour\nSattu (roasted gram flour)\nOnions\nGreen chilies\nGinger\nSpices\nGhee\nSalt\nWater',
        'instructions': 'Prepare dough with wheat flour and water\nMake filling with sattu, onions, green chilies, and spices\nRoll out dough circle\nSpread filling on one half\nFold and seal edges\nRoll into paratha shape\nCook on hot griddle with ghee until golden brown on both sides',
        'calories': 310,
        'protein': 12.0,
        'fat': 12.0,
        'carbs': 40.0,
        'dietary_type': 'vegetarian',
        'is_shared': True,
    },
    {
        'title': 'Bihari Dal-Puri',
        'description': 'Spiced lentil curry with puffed fried bread. A classic Bihari breakfast combination that is hearty and satisfying.',
        'ingredients': 'Masoor dal (red lentils)\nAll-purpose flour\nOnions\nTomatoes\nSpices\nCumin\nTurmeric\nGinger\nGarlic\nOil\nSalt',
        'instructions': 'Cook red lentils until soft and mushy\nPrepare dough with flour and salt\nFry puri in hot oil until puffed and golden\nFor dal: heat oil, add cumin seeds\nAdd onions and cook until golden\nAdd ginger-garlic paste\nAdd tomatoes and spices\nAdd cooked lentils\nCook until well combined',
        'calories': 300,
        'protein': 12.0,
        'fat': 10.0,
        'carbs': 42.0,
        'dietary_type': 'vegetarian',
        'is_shared': True,
    },
    {
        'title': 'Bihari Thekua',
        'description': 'Traditional Bihari sweet treat made with wheat flour and jaggery. A crunchy, aromatic dessert perfect for festivals.',
        'ingredients': 'Wheat flour\nJaggery\nGhee\nSeeds (fennel, sesame)\nGinger powder\nCardamom powder\nSalt\nWater',
        'instructions': 'Crumble jaggery\nHeat ghee in pan\nAdd wheat flour and roast until aromatic\nAdd seeds and ginger-cardamom powder\nAdd jaggery and mix well\nAdd salt\nCook on low heat until well combined\nShape into balls while warm\nCool and store in airtight container',
        'calories': 240,
        'protein': 4.0,
        'fat': 10.0,
        'carbs': 34.0,
        'dietary_type': 'vegetarian',
        'is_shared': True,
    },
    {
        'title': 'Bihari Kadhi',
        'description': 'Tangy yogurt-based gravy with vegetable dumplings. A comfort food loved throughout Bihar.',
        'ingredients': 'Yogurt\nBesan (gram flour)\nGinger-garlic paste\nGreen chilies\nOnions\nTurmeric\nAsafoetida\nCumin\nFenugreek\nCilantro',
        'instructions': 'Whisk yogurt with besan and water\nHeat ghee, add cumin seeds, let splutter\nAdd ginger-garlic paste and onions\nAdd yogurt mixture slowly while stirring\nAdd turmeric and salt\nFor pakora: mix besan with onions and spices, drop in gravy\nCook until pakora are done\nGarnish with cilantro',
        'calories': 200,
        'protein': 8.0,
        'fat': 10.0,
        'carbs': 20.0,
        'dietary_type': 'vegetarian',
        'is_shared': True,
    },

    # INTERNATIONAL DISHES
    {
        'title': 'Spaghetti Carbonara',
        'description': 'Classic Italian pasta with creamy egg sauce, pancetta, and parmesan cheese. Simple yet elegant comfort food.',
        'ingredients': 'Spaghetti\nEggs\nPancetta or guanciale\nParmesan cheese\nBlack pepper\nSalt\nGarlic (optional)',
        'instructions': 'Cook spaghetti in salted boiling water until al dente\nCut pancetta into small pieces and cook until crispy\nWhisk eggs with grated parmesan and freshly ground black pepper\nDrain pasta, reserve some pasta water\nToss hot pasta with pancetta and fat\nRemove from heat, add egg mixture, toss quickly\nAdd pasta water as needed for creamy sauce',
        'calories': 380,
        'protein': 16.0,
        'fat': 18.0,
        'carbs': 40.0,
        'dietary_type': 'none',
        'is_shared': True,
    },
    {
        'title': 'Margherita Pizza',
        'description': 'Traditional Italian pizza with fresh mozzarella, tomatoes, basil, and olive oil. Simple and authentic.',
        'ingredients': 'Pizza dough\nTomato sauce\nFresh mozzarella\nFresh basil\nOlive oil\nSalt\nGarlic',
        'instructions': 'Prepare pizza dough and let rise\nSpread tomato sauce thinly\nAdd fresh mozzarella pieces\nBake in preheated 475F oven for 12-15 minutes until crust is golden\nTop with fresh basil leaves\nDrizzle with olive oil\nSeason with salt',
        'calories': 320,
        'protein': 14.0,
        'fat': 12.0,
        'carbs': 40.0,
        'dietary_type': 'vegetarian',
        'is_shared': True,
    },
    {
        'title': 'Fish and Chips',
        'description': 'Classic British dish of battered and fried fish with crispy chips. Comfort food at its finest.',
        'ingredients': 'White fish (cod, haddock)\nFlour\nBaking powder\nEgg\nMilk\nPotatoes\nVegetable oil\nSalt\nVinegar\nTartar sauce',
        'instructions': 'Cut potatoes into fries, soak in water\nPrepare batter with flour, baking powder, egg, and milk\nHeat oil to 350F\nFry potatoes until golden and crispy\nDip fish in batter\nFry until golden, about 4-5 minutes\nDrain on paper towels\nServe with tartar sauce and vinegar',
        'calories': 520,
        'protein': 24.0,
        'fat': 28.0,
        'carbs': 45.0,
        'dietary_type': 'none',
        'is_shared': True,
    },
    {
        'title': 'Tacos al Pastor',
        'description': 'Mexican-style marinated pork served in corn tortillas with pineapple and cilantro. Street food classic.',
        'ingredients': 'Pork shoulder\nChilies\nCumin\nOregano\nGarlic\nVinegar\nPineapple\nCorn tortillas\nOnion\nCilantro\nLime',
        'instructions': 'Blend chilies, cumin, oregano, garlic, and vinegar into paste\nMarinate pork shoulder in paste overnight\nStack on vertical spit and roast until edges are charred\nSlice thinly\nCook pineapple chunks on griddle\nWarm corn tortillas\nAssemble with pork, pineapple, onion, and cilantro\nServe with lime',
        'calories': 310,
        'protein': 32.0,
        'fat': 14.0,
        'carbs': 18.0,
        'dietary_type': 'none',
        'is_shared': True,
    },
    {
        'title': 'Thai Green Curry',
        'description': 'Aromatic Thai curry with green chilies, coconut milk, and vegetables. Spicy, creamy, and flavorful.',
        'ingredients': 'Green chilies\nGarlic\nGinger\nLemongrass\nGalangal\nCoconut milk\nFish sauce\nBroth\nVegetables\nBasil\nLime',
        'instructions': 'Blend green chilies, garlic, ginger, lemongrass, and galangal into paste\nHeat coconut milk and cook curry paste\nAdd broth and fish sauce\nAdd vegetables of choice\nCook until vegetables are tender\nAdd basil leaves\nFinish with lime juice\nServe with jasmine rice',
        'calories': 280,
        'protein': 18.0,
        'fat': 15.0,
        'carbs': 20.0,
        'dietary_type': 'none',
        'is_shared': True,
    },
    {
        'title': 'Beef Bourguignon',
        'description': 'French braised beef in red wine with vegetables. A hearty, warming dish perfect for cold evenings.',
        'ingredients': 'Beef chuck\nRed wine\nBeef broth\nCarrots\nCelery\nOnion\nGarlic\nBay leaf\nThyme\nMushrooms\nTomato paste',
        'instructions': 'Brown beef chunks in pot\nRemove and set aside\nSauté onion, carrot, celery\nAdd tomato paste and cook\nAdd red wine and broth\nReturn beef, add bay leaf and thyme\nCover and braise in 325F oven for 2.5-3 hours\nAdd mushrooms in last 30 minutes\nSeason to taste\nServe over egg noodles',
        'calories': 420,
        'protein': 44.0,
        'fat': 18.0,
        'carbs': 12.0,
        'dietary_type': 'none',
        'is_shared': True,
    },
    {
        'title': 'Sushi Rolls',
        'description': 'Japanese sushi rolls with rice, vegetables, and fish. Fresh, elegant, and customizable.',
        'ingredients': 'Sushi rice\nNori (seaweed sheets)\nSalmon or tuna\nCucumber\nAvocado\nCarrot\nRice vinegar\nSugar\nWasabi\nSoy sauce\nGinger',
        'instructions': 'Cook sushi rice and season with vinegar and sugar\nLay nori on bamboo mat\nSpread thin layer of rice\nAdd fillings in center\nRoll tightly using mat\nSlice into pieces\nServe with wasabi, soy sauce, and pickled ginger',
        'calories': 250,
        'protein': 14.0,
        'fat': 4.0,
        'carbs': 42.0,
        'dietary_type': 'none',
        'is_shared': True,
    },
    {
        'title': 'Pad Thai',
        'description': 'Thai stir-fried noodle dish with shrimp, tofu, or vegetables. Quick, tasty, and balanced.',
        'ingredients': 'Rice noodles\nShrimp or tofu\nEggs\nBeans sprouts\nGarlic\nGinger\nFish sauce\nTamarind paste\nLime\nPeanuts\nGreen onions',
        'instructions': 'Soak rice noodles in warm water until soft\nHeat oil in wok or large pan\nAdd garlic and ginger\nAdd shrimp or tofu, cook until done\nPush to side, scramble eggs\nAdd drained noodles\nAdd fish sauce, tamarind paste, and sugar\nToss everything together\nAdd bean sprouts and green onions\nTop with crushed peanuts and lime juice',
        'calories': 350,
        'protein': 18.0,
        'fat': 12.0,
        'carbs': 44.0,
        'dietary_type': 'none',
        'is_shared': True,
    },
    {
        'title': 'Greek Salad',
        'description': 'Fresh Mediterranean salad with tomatoes, cucumber, feta cheese, and olives. Light and healthy.',
        'ingredients': 'Tomatoes\nCucumber\nRed onion\nFeta cheese\nBlack olives\nOlive oil\nRed wine vinegar\nOregano\nSalt\nBlack pepper',
        'instructions': 'Dice tomatoes and cucumber\nSlice red onion thinly\nCombine vegetables in bowl\nAdd crumbled feta cheese\nAdd pitted olives\nDrizzle with olive oil and red wine vinegar\nSprinkle oregano, salt, and pepper\nToss gently\nServe immediately',
        'calories': 220,
        'protein': 10.0,
        'fat': 14.0,
        'carbs': 18.0,
        'dietary_type': 'vegetarian',
        'is_shared': True,
    },
]

print("Starting comprehensive recipe seeding...")
print("=" * 60)

count = 0
for recipe_data in all_recipes:
    recipe, created = Recipe.objects.get_or_create(
        user=demo_user,
        title=recipe_data['title'],
        defaults=recipe_data
    )
    if created:
        print(f"✓ Created: {recipe.title}")
        count += 1
    else:
        print(f"→ Already exists: {recipe.title}")

print("=" * 60)
print(f"\nSeeding complete! {count} new recipes added out of {len(all_recipes)} total.")
print(f"Total recipes in database: {Recipe.objects.count()}")
