import json


def just_show():
    with open('products.json', 'r', encoding='utf-8') as file:
        data = json.load(file)

    products = data['products']
    for product in products:
        print('Название:', product['name'])
        print('Цена:', product['price'])
        print('Вес:', product['weight'])

        if product['available'] == True:
            print('В наличии')
        else:
            print('Нет в наличии!')

        print()


def add_new_stuff():
    name = input('Название: ')
    price = int(input('Цена: '))
    weight = int(input('Вес (в гр): '))

    nalichie = input('Есть ли в наличии? (да/нет): ')
    if nalichie == 'да':
        available = True
    else:
        available = False

    new_product = {
        'name': name,
        'price': price,
        'weight': weight,
        'available': available
    }

    with open('products.json', 'r', encoding='utf-8') as file:
        data = json.load(file)

    data['products'].append(new_product)

    with open('products.json', 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    print('Товар добавлен!')


choice = input('Что нужно сделать: показать товары (1) или добавить новый (2)?: ')

if choice == '1':
    just_show()
elif choice == '2':
    add_new_stuff()
    print('\nОбновленный список:')
    just_show()