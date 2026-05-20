correct_book = input()
counter_books = 0
while True:
    new_book = input()

    if new_book == 'No More Books':
        print('The book you search is not here!')
        print(f'You checked {counter_books} books.')
        break

    if new_book == correct_book:
        print(f'You checked {counter_books} books and found it.')
        break

    counter_books += 1
