def _get(item, key):
    if isinstance(item, dict):
        return item.get(key)
    return getattr(item, key, None)


def field(items, *args):
    assert len(args) > 0, 'Укажите хотя бы одно имя поля'
    for item in items:
        if len(args) == 1:
            value = _get(item, args[0])
            if value is not None:
                yield value
        else:
            result = {key: value for key in args if (value := _get(item, key)) is not None}
            if result:
                yield result


if __name__ == '__main__':
    functions = [
        {'name': 'arcsin(x)', 'derivative': '1 / sqrt(1 - x²)', 'domain': '[-1, 1]'},
        {'name': 'arccos(x)', 'derivative': '-1 / sqrt(1 - x²)', 'domain': '[-1, 1]'},
        {'name': 'Производная arcsin(x)', 'derivative': None, 'domain': '(-1, 1)'},
        {'name': None, 'derivative': None, 'domain': None},
    ]
    print('Названия функций:', list(field(functions, 'name')))
    print('Функции и производные:')
    for item in field(functions, 'name', 'derivative'):
        print(item)
