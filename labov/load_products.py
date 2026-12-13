from eshop.models import Category, SubCategory, Product

#used only it once creates the categories
#their photos must already are in media/img/eshop/

if Category.objects.exists():
    print("The categories are already loaded, nothing was added.")
else:
    #categories
    clothing = Category(name="Clothing")
    clothing.save()
    drinkware = Category(name="Drinkware")
    drinkware.save()
    accessories = Category(name="Accessories")
    accessories.save()

    #sub-categories
    tshirts = SubCategory(category=clothing, name="T-shirts")
    tshirts.save()
    hoodies = SubCategory(category=clothing, name="Hoodies & Jackets")
    hoodies.save()
    sweatshirts = SubCategory(category=clothing, name="Sweatshirts")
    sweatshirts.save()
    polos = SubCategory(category=clothing, name="Polo shirts")
    polos.save()
    bottles = SubCategory(category=drinkware, name="Bottles")
    bottles.save()
    cups = SubCategory(category=drinkware, name="Cups")
    cups.save()
    keychains = SubCategory(category=accessories, name="Keychains")
    keychains.save()

    #the 10 products already in the database: (name, sub-category, color)
    existing = [
        ("LaBov T-shirt, black", tshirts, "Black"),
        ("LaBov T-shirt, white", tshirts, "White"),
        ("LaBov T-shirt, green", tshirts, "Green"),
        ("LaBov T-shirt, beige", tshirts, "Beige"),
        ("LaBov Hoodie, grey", hoodies, "Grey"),
        ("LaBov Polo shirt, white", polos, "White"),
        ("LaBov Sweatshirt, black", sweatshirts, "Black"),
        ("LaBov Bottle, stainless steel", bottles, "Silver"),
        ("LaBov Bottle, white", bottles, "White"),
        ("LaBov Bottle, black", bottles, "Black"),
    ]
    for name, subcategory, color in existing:
        product = Product.objects.get(name=name)
        product.subcategory = subcategory
        product.color = color
        product.save()

    #the 13 new products: (sub-category, name, description, price, quantity, color, photo)
    new = [
        (hoodies, "LaBov Hoodie, green", "Warm cotton hoodie with a front pocket and the LaBov logo.", 35.00, 8, "Green", "11-green-hoodie.jpg"),
        (hoodies, "LaBov Hoodie, white", "Warm cotton hoodie with a front pocket and the LaBov logo.", 35.00, 8, "White", "12-white-hoodie.jpg"),
        (polos, "LaBov Polo shirt, black", "Cotton polo shirt with a small LaBov logo on the chest.", 25.00, 10, "Black", "13-black-polo-shirt.jpg"),
        (polos, "LaBov Polo shirt, green", "Cotton polo shirt with a small LaBov logo on the chest.", 25.00, 10, "Green", "14-green-polo-shirt.jpg"),
        (hoodies, "LaBov Zip jacket, black", "Zip-up hooded jacket with the LaBov logo.", 40.00, 6, "Black", "15-black-jacket.jpg"),
        (hoodies, "LaBov Zip jacket, white", "Zip-up hooded jacket with the LaBov logo.", 40.00, 6, "White", "16-white-jacket.jpg"),
        (sweatshirts, "LaBov Sweatshirt, green", "Crew-neck cotton sweatshirt with the LaBov logo.", 30.00, 8, "Green", "17-green-sweatshirt.jpg"),
        (sweatshirts, "LaBov Sweatshirt, white", "Crew-neck cotton sweatshirt with the LaBov logo.", 30.00, 8, "White", "18-white-sweatshirt.jpg"),
        (bottles, "LaBov Bottle, cream", "Insulated bottle with the LaBov logo, 500 ml.", 16.00, 12, "Cream", "19-cream-bottle.jpg"),
        (cups, "LaBov Tumbler, black", "Insulated travel tumbler for your coffee on the go, 500 ml.", 18.00, 15, "Black", "20-black-tumbler.jpg"),
        (keychains, "LaBov Keychain, black round", "Round keychain with the LaBov logo.", 4.00, 30, "Black", "21-black-keychain.jpg"),
        (keychains, "LaBov Keychain, leather", "Brown leather keychain with the LaBov logo.", 6.00, 20, "Brown", "22-leather-keychain.jpg"),
        (keychains, "LaBov Keychain, green", "Green rubber keychain with the LaBov logo.", 4.00, 30, "Green", "23-green-keychain.jpg"),
    ]
    for subcategory, name, description, price, quantity, color, photo in new:
        product = Product(subcategory=subcategory, name=name, description=description, price=price,
                          quantity=quantity, color=color, image="img/eshop/" + photo)
        product.save()

    print(f"Done: {Category.objects.count()} categories, {SubCategory.objects.count()} sub-categories, {Product.objects.count()} products.")