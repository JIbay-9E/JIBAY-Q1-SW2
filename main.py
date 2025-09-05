from pyscript import display


restaurant_name = 'Mcdollibee' # String
owner_name = 'owner: Gino robert S. ibay' # String
year_established = 2001 # Integer
popular_item_price = 80 # Float
has_delivery = True # Boolean
product_names = ['Fries:5.99', 'burger:11.99', 'cokefloat:2.99','nuggets:3.99'] # List
common_allergens = ('gluten', 'soy', 'dairy') # Tuple
taxes = {'VAT': 0.12, 'Service tax': 0.05, 'Import tax': 0.07} # Dictionary
delivery_areas = {'Area 1': 'Manila', 'Area 2': 'Caloocan', 'Area 3': 'Makati'} # Dictionary





# Displaying the data types
opening_hours = {'Monday - friday': '8am - 9pm',}
display(restaurant_name, owner_name, year_established, target="div1")
display(popular_item_price, has_delivery, product_names, target="div2")
display(opening_hours, target="div3")
display(f'')



