from eshop.models import Product

#like load_menu used once
#the photos are media/img/eshop/

# product: (name, description, price, quantity, photo file name)
products = [
    ("LaBov T-shirt, black", "100% cotton t-shirt with the LaBov logo.", 18.00, 15, "01-black-tshirt.jpg"),
    ("LaBov T-shirt, white", "100% cotton t-shirt with the LaBov logo.", 18.00, 15, "02-white-tshirt.jpg"),
    ("LaBov T-shirt, green", "100% cotton t-shirt with the LaBov logo.", 18.00, 10, "03-green-tshirt.jpg"),
    ("LaBov T-shirt, beige", "100% cotton t-shirt with the LaBov logo.", 18.00, 0, "04-beige-tshirt.jpg"),
    ("LaBov Hoodie, grey", "Warm cotton hoodie with a front pocket and the LaBov logo.", 35.00, 8, "05-grey-hoodie.jpg"),
    ("LaBov Polo shirt, white", "Cotton polo shirt with a small LaBov logo on the chest.", 25.00, 10, "06-white-polo-shirt.jpg"),
    ("LaBov Sweatshirt, black", "Crew-neck cotton sweatshirt with the LaBov logo.", 30.00, 8, "07-black-sweatshirt.jpg"),
    ("LaBov Bottle, stainless steel", "Stainless steel bottle with the LaBov logo, 500 ml.", 15.00, 12, "08-stainless-steel-bottle.jpg"),
    ("LaBov Bottle, white", "Insulated bottle with the LaBov logo, 500 ml.", 16.00, 12, "09-white-bottle.jpg"),
    ("LaBov Bottle, black", "Insulated bottle with the LaBov logo, 500 ml.", 16.00, 12, "10-black-bottle.jpg"),
]

# run once: if there are already products, do nothing
if Product.objects.exists():
    print("The products are already loaded, nothing was added.")
else:
    for name, description, price, quantity, photo in products:
        product = Product(name=name, description=description, price=price,
                          quantity=quantity, image="img/eshop/" + photo)
        product.save()
    print(f"Done: {Product.objects.count()} products added.")