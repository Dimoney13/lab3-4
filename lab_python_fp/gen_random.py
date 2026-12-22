import random


def gen_random(num_count, begin, end, step=1):
    if num_count < 0:
        raise ValueError('Количество чисел не может быть отрицательным')
    if step <= 0 or begin > end:
        raise ValueError('Шаг должен быть положительным, а минимум не больше максимума')

    last_index = (end - begin) // step
    middle = last_index / 2
    sigma = last_index / 6
    for _ in range(num_count):
        index = max(0, min(last_index, round(random.gauss(middle, sigma))))
        yield begin + index * step


if __name__ == '__main__':
    print('10 случайных чисел от 1 до 20 с шагом 3:')
    print(list(gen_random(10, 1, 20, 3)))
