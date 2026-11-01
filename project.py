from random import randint

def viewing(array):
    '''Функция просмотра массива.'''
    for array_line in array:
        str_array_line = f'{array_line[0]:<4}'
        for column_element in array_line[1:]:
            str_array_line += f' {column_element:<4}'
        print(str_array_line)

def array_creation(height, width, input_array):
    '''Функция создания массива с возможностью выбора способа создания.'''
    if height == 0 or width == 0:
        print('Не задан размер массива.')
        return input_array
    action = '0'
    print('Меню создания массива.')
    print('1. Ввести все элементы вручную.')
    print('2. Заполнить массив автоматически.')
    print('3. Назад.')
    while action not in ('1', '2', '3'):
        action = input()
    if action == '1':
        input_array = array_creation_by_user(height, width)
    elif action == '2':
        input_array = array_creation_by_comp(height, width)
    return input_array

def array_creation_by_comp(height, width):
    '''Функция создаёт, заполняет и возвращает массив.'''
    array = []
    for _ in range(height):
        array_row = [randint(0, 100) for _ in range(width)]
        array.append(array_row)
    return array

def array_creation_by_user(height, width):
    '''Функция создаёт и возвращает массив, который заполняет человек.'''
    array = []
    for line in range(height):
        array_row = []
        for column in range(width):
            print(f'Введите элемент строки {line + 1} столбца {column + 1}.')
            input_data = ''
            while not is_int(input_data):
                input_data = input()
            array_row.append(int(input_data))
        array.append(array_row)
    return array

def size_entry():
    '''Функция введения размера массива.'''
    print('Введите ширину массива.')
    input_data = ''
    while not is_natural_num(input_data):
        input_data = input()
    width = int(input_data)
    print('Введите высоту массива.')
    input_data = ''
    while not is_natural_num(input_data):
        input_data = input()
    height = int(input_data)
    return width, height

def is_natural_num(number_to_check):
    '''Проверка, что строка number_to_check - натуральное число.'''
    if is_int(number_to_check):
        if int(number_to_check) > 0:
            return True
    return False

def is_int(number_to_check):
    '''Проверка, что строку number_to_check можно преобразовать в int.'''
    try:
        number = int(number_to_check)
        return True
    except OverflowError:
        return False
    except ValueError:
        return False

def main():
    width = 0
    height = 0
    array = []
    while True:
        action = '0'
        print('Меню')
        print('1. Ввод размера массива.')
        print('2. Создание массива.')
        print('3. Просмотр созданного массива.')
        print('4. Выполнение функций.')
        print('5. Выход.')
        while action not in ('1', '2', '3', '4', '5'):
            action = input()
        if action == '1':
            width, height = size_entry()
        elif action == '2':
            array = array_creation(height, width, array)
        elif action == '3':
            viewing(array)
        elif action == '4':
            ...
        else:
            break
    print('Выполнение программы завершено.')

main()
