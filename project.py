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
            ...
        elif action == '2':
            ...
        elif action == '3':
            ...
        elif action == '4':
            ...
        else:
            break
    print('Выполнение программы завершено.')

main()