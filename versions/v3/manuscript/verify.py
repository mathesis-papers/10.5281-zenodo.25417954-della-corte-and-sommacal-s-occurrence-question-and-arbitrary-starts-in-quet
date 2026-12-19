"""Finite checks for the divisibility-count sequences; Python 3.9+."""
from argparse import ArgumentParser
from collections import Counter
from itertools import product
from math import isqrt
from pathlib import Path


def terms(length, initial=(1,)):
    values = list(initial)
    counts = Counter(values)
    while len(values) < length:
        previous = values[-1]
        following = 0
        for divisor in range(1, isqrt(previous) + 1):
            quotient, remainder = divmod(previous, divisor)
            if remainder == 0:
                following += counts[divisor]
                if quotient != divisor:
                    following += counts[quotient]
        values.append(following)
        counts[following] += 1
    return values


def direct_terms(length, initial):
    values = list(initial)
    while len(values) < length:
        values.append(sum(values[-1] % divisor == 0 for divisor in values))
    return values


def zero_variant(length):
    values = [0]
    while len(values) < length:
        previous = values[-1]
        if previous == 0:
            following = len(values) - 1
        else:
            following = sum(divisor > 0 and previous % divisor == 0
                            for divisor in values[:-1])
        values.append(following)
    return values


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--oeis-b-file', type=Path)
    args = parser.parse_args()
    values = terms(10_000)
    direct = direct_terms(1_000, (1,))
    if values[:1_000] != direct:
        raise ValueError('Direct and divisor-enumeration recurrences disagree.')
    print(f'A124056: direct recurrence and divisor enumeration agree for n = 1..1000; '
          f'first 10000 terms contain {values.count(3)} threes and have maximum {max(values)}.')
    zero = zero_variant(1_004)
    if zero[:9] != [0, 0, 1, 0, 3, 1, 1, 2, 3] or zero[8:] != direct[4:]:
        raise ValueError('Zero-start values or shifted tail disagree.')
    print('Zero-start variant: b[n+4] = a[n] for n = 5..1000.')
    for size in range(1, 4):
        for initial in product(range(1, 6), repeat=size):
            if terms(200, initial) != direct_terms(200, initial):
                raise ValueError(f'Recurrences disagree for initial list {initial}.')
    print('Positive starts: the two counts agree through index 200 for all '
          '155 initial lists of lengths 1 through 3 with entries in 1..5.')
    if args.oeis_b_file:
        expected = {}
        for raw in args.oeis_b_file.read_text(encoding='utf-8').splitlines():
            line = raw.split('#', 1)[0].strip()
            if line:
                position, value = map(int, line.split())
                if position in expected:
                    raise ValueError(f'Duplicate b-file index: {position}.')
                expected[position] = value
        if any(expected.get(position) != value for position, value in enumerate(values, 1)):
            raise ValueError('OEIS b-file disagrees with the recurrence.')
        print('OEIS b124056.txt agrees with all 10000 terms.')


if __name__ == '__main__':
    main()
