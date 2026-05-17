import json

with open('products.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

products = data['products']

for product in products:
    print('название: ', product['name'])
    print('цена: ', product['price'])
    print('вес: ', product['weight'])

    if product['available'] == True:
        print('в наличии')
    else:
        print("нет в наличии!")

    print()