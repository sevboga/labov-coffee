from main.models import MenuCategory, MenuItem

#!!!! i used this loadmenu in order to insert the data in the database
#it is not going to be used again, but i will keep it for proof of my work

# category: (name, icon, notes, (items))
# item:     (name, description, price, double price or None)

menu = [
    ("Coffees", "bi-cup-hot-fill", "Prices are single / double. Every coffee is served with a glass of water.", [
        ("Freddo espresso", "", 2.30, None),
        ("Freddo cappuccino", "", 2.40, None),
        ("Freddo cappuccino, flavored", "", 3.00, None),
        ("Espresso / lungo", "", 1.40, 1.50),
        ("Espresso macchiato", "", 1.40, 1.60),
        ("Cappuccino", "Espresso with milk foam", 1.60, 2.20),
        ("Cappuccino with whipped cream", "Espresso with whipped cream", 1.70, 2.40),
        ("Greek coffee", "", 1.60, 2.20),
        ("French (filter) coffee", "", 1.60, 2.20),
        ("Nescafé / frappé", "", 2.20, None),
        ("Nescafé latte / frappé latte", "", 2.50, None),
        ("Frappé with ice cream", "", 3.20, None),
    ]),
    ("Drinks", "bi-cup-straw", "", [
        ("Tea \"La Vie en Rose\"", "Large variety, prices start from", 2.20, None),
        ("Chamomile", "", 2.20, None),
        ("Fresh orange juice", "400 ml", 3.00, None),
        ("Smoothies", "400 ml", 3.50, None),
        ("Strawberry granita", "", 2.20, None),
        ("Watermelon granita", "", 2.20, None),
        ("Freddoccino", "", 3.20, None),
        ("Hot chocolate", "", 3.00, None),
        ("Cold chocolate", "", 3.00, None),
    ]),
    ("Extras for coffee & drinks", "bi-plus-circle-fill", "Added to the price of your coffee or drink.", [
        ("Whipped cream", "", 0.80, None),
        ("Baileys", "", 1.20, None),
        ("Ice cream", "", 1.00, None),
        ("Extra espresso shot", "", 1.00, None),
    ]),
    ("Pies & Pastries", "bi-basket2-fill", "", [
        ("Patsavouropita, extra 4 cheeses", "", 2.80, None),
        ("Patsavouropita, spinach & cheese", "", 2.80, None),
        ("Cheese pie, extra, half-moon", "", 1.80, None),
        ("Naxos graviera cheese pie", "", 2.20, None),
        ("Ioannina-style cheese pie", "", 2.60, None),
        ("Chicken pie", "", 3.20, None),
        ("Ham & cheese pie, pressed", "", 2.80, None),
        ("Sausage pie with sauce & cheese", "", 2.60, None),
        ("Croissant, ham & cheese special", "", 1.80, None),
        ("Croissant, giant praline", "", 1.80, None),
        ("French chocolate croissant", "", 1.60, None),
        ("French butter croissant", "", 1.30, None),
        ("Multigrain koulouri with anthotyro cheese", "", 1.90, None),
        ("Flogera (pastry roll) with Philadelphia", "", 1.90, None),
        ("Bougatsa, Thessaloniki style", "", 1.60, None),
        ("Kasseri pie", "", 1.70, None),
        ("Burger (bifteki) pie", "", 2.40, None),
        ("Pizza", "", 2.00, None),
    ]),
    ("Sandwiches", "bi-egg-fried", "Baguette: \"Gabazin\" or multigrain. Extra ham, turkey or salami +€0.30, egg +€0.50.", [
        ("Baguette", "Ham, gouda cheese, tomato, iceberg", 2.80, None),
        ("Baguette", "Gouda cheese, roast turkey, tomato, iceberg", 2.80, None),
        ("Baguette", "Feta, olive paste, tomato, iceberg", 3.00, None),
        ("Baguette", "Air-dried salami, gouda cheese, tomato, iceberg, mayonnaise", 2.80, None),
        ("Baguette", "Fresh chicken, parmesan, sauce, tomato, iceberg", 3.40, None),
        ("Dinkel bread sandwich", "Philadelphia, smoked turkey, iceberg", 2.00, None),
        ("Arabic pita", "Turkey, Philadelphia cheese, iceberg", 3.00, None),
        ("Arabic pita", "Fresh roast chicken, sauce, edam cheese, iceberg, tomato", 3.40, None),
        ("Brioche, large", "Tuna, egg, homemade mayonnaise, iceberg", 3.30, None),
        ("Brioche, small", "Ham, cheese, sauce", 1.80, None),
        ("Brioche, small", "Turkey, Philadelphia cheese", 1.80, None),
        ("Brioche, small", "Tuna, egg, sauce, iceberg", 1.80, None),
        ("Toast, whole wheat or white", "Ham & cheese / turkey & cheese", 1.50, None),
    ]),
    ("Salads", "bi-flower1", "Also available: handmade cereal bars, koulouria, breadsticks and dunking biscuits.", [
        ("Caesar's", "French lettuce, chicken, parmesan, croutons, olive oil, vinegar or Caesar's sauce, corn", 4.30, None),
        ("Chef", "French lettuce, egg, ham, tomato, gouda cheese, chef sauce", 4.30, None),
        ("Tuna salad", "French lettuce, cucumber, tuna, carrot, corn, olive oil, vinegar or chef sauce", 4.30, None),
        ("Greek salad", "Tomato, cucumber, pepper, onion, olive oil, feta", 3.60, None),
    ]),
    ("Savory Crepe Fillings", "bi-plus-circle-fill", "We can also make sandwiches with these ingredients, on a bread of your choice.", [
        ("Gouda", "Cheese", 1.00, None),
        ("Mozzarella", "Cheese", 1.00, None),
        ("Edam", "Cheese", 1.00, None),
        ("Roquefort", "Cheese", 1.00, None),
        ("Philadelphia", "Cheese", 1.00, None),
        ("Tomato", "Vegetables", 0.50, None),
        ("Pepper", "Vegetables", 0.50, None),
        ("Corn", "Vegetables", 0.50, None),
        ("Olives", "Vegetables", 0.50, None),
        ("Lettuce", "Vegetables", 0.50, None),
        ("Mushrooms", "Vegetables", 0.50, None),
        ("Tyrosalata", "Cheese spread", 0.50, None),
        ("Tyrokafteri", "Spicy cheese spread", 0.50, None),
        ("Garden salad", "Salads & spreads", 0.50, None),
        ("Ham salad / Hungarian salad", "Salads & spreads", 0.50, None),
        ("Russian salad", "Salads & spreads", 0.50, None),
        ("Ham", "Cold cuts", 0.50, None),
        ("Bacon", "Cold cuts", 1.00, None),
        ("Turkey", "Cold cuts", 1.00, None),
        ("Smoked pork", "Cold cuts", 1.00, None),
        ("Air-dried salami", "Cold cuts", 1.00, None),
        ("Village sausage", "Sausages", 1.00, None),
        ("Frankfurter sausage", "Sausages", 1.00, None),
        ("Mayonnaise", "Sauces", 0.50, None),
        ("BBQ", "Sauces", 0.50, None),
        ("Mustard, ketchup, Tabasco", "Sauces", 0.70, None),
        ("Egg", "Extra", 0.50, None),
        ("Potato chips", "Extra", 0.50, None),
        ("Sticks", "Extra", 0.50, None),
    ]),
]

# run once if the menu is already in the database it doesnt do nothing
if MenuCategory.objects.exists():
    print("The menu is already loaded, nothing was added.")
else:
    for category_name, icon, notes, items in menu:
        # create category
        category = MenuCategory(name=category_name, icon=icon, notes=notes)
        category.save()
        # create items
        for name, description, price, price_double in items:
            item = MenuItem(category=category, name=name, description=description, price=price, price_double=price_double)
            item.save()
    print(f"Done: {MenuCategory.objects.count()} categories and {MenuItem.objects.count()} items added.")
