import json
import random
import sys
from pathlib import Path

if __package__:
    from .cm_timer import cm_timer_1
    from .field import field
    from .print_result import print_result
    from .unique import Unique
else:
    from cm_timer import cm_timer_1
    from field import field
    from print_result import print_result
    from unique import Unique


@print_result
def f1(data):
    return sorted(Unique(name for name in field(data, 'job-name') if len(name) > 10), key=str.lower)


@print_result
def f2(data):
    return list(filter(lambda name: name.lower().startswith('разработчик'), data))


@print_result
def f3(data):
    return list(map(lambda name: name + ' со знанием английского', data))


@print_result
def f4(data):
    salaries = (round(random.gauss(150000, 20000)) for _ in data)
    return [f'{name}, зарплата {salary} руб.' for name, salary in zip(data, salaries)]


if __name__ == '__main__':
    data_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('data_light.json')
    with data_path.open(encoding='utf-8') as file:
        vacancies = json.load(file)
    with cm_timer_1():
        f4(f3(f2(f1(vacancies))))
