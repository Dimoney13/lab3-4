from numbers import Real


class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get('ignore_case', False)
        self.seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        for item in self.items:
            if isinstance(item, Real):
                key = abs(item)
            elif isinstance(item, str) and self.ignore_case:
                key = item.casefold()
            else:
                key = item
            if key not in self.seen:
                self.seen.add(key)
                return item
        raise StopIteration


if __name__ == '__main__':
    print('Числа:', list(Unique([1, -1, -2, 2, 3, -3, 0])))
    print('Генератор:', list(Unique(x for x in [-4, 4, -5, 5, 6])))
    print('Без учёта регистра:', list(Unique(['Python', 'PYTHON', 'Java'], ignore_case=True)))
