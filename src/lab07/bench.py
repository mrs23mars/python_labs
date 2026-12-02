import random
import timeit

from src.lab04.io_txt_csv import write_csv
from src.lab07.search import (
    linear_search,
    binary_search,
    two_sum_brute,
    two_sum_fast,
)
from src.lab07.sorting import (
    bubble_sort,
    insertion_sort,
    selection_sort,
)


def make_data(n):
    return [random.randint(-100000, 100000) for _ in range(n)]


def bench_sorts(n):
    data = make_data(n)
    rows = []

    functions = [
        ("bubble_sort", bubble_sort),
        ("insertion_sort", insertion_sort),
        ("selection_sort", selection_sort),
    ]

    sorted_time = timeit.timeit(
        lambda: sorted(data),
        number=1,
    )
    rows.append(("sort", n, "sorted", sorted_time))

    for name, fn in functions:
        if n == 100000:
            rows.append(("sort", n, name, "> 60"))
            continue

        t = timeit.timeit(
            lambda fn=fn: fn(data),
            number=1,
        )
        rows.append(("sort", n, name, t))

    return rows


def bench_search():
    n = 100000
    data = make_data(n)
    sorted_data = sorted(data)

    queries = [random.randint(-100000, 100000) for _ in range(10000)]

    linear_time = timeit.timeit(
        lambda: [linear_search(data, x) for x in queries],
        number=1,
    )

    sort_time = timeit.timeit(
        lambda: sorted(data),
        number=1,
    )

    binary_time = timeit.timeit(
        lambda: [binary_search(sorted_data, x) for x in queries],
        number=1,
    )

    return [
        ("search", n, "linear_search_10000", linear_time),
        ("search", n, "sort_for_binary", sort_time),
        ("search", n, "binary_search_10000", binary_time),
    ]


def bench_two_sum(n):
    data = make_data(n)

    if n < 2:
        return []

    target = data[0] + data[1]

    rows = []

    brute_time = timeit.timeit(
        lambda: two_sum_brute(data, target),
        number=1,
    )

    fast_time = timeit.timeit(
        lambda: two_sum_fast(data, target),
        number=1,
    )

    rows.append(("two_sum", n, "brute", brute_time))
    rows.append(("two_sum", n, "fast", fast_time))

    return rows


def print_table(rows):
    print(f"{'task':<10} {'n':<10} {'impl':<25} {'seconds':>12}")
    print("-" * 62)

    for task, n, impl, seconds in rows:
        if isinstance(seconds, str):
            value = seconds
        else:
            value = f"{seconds:.6f}"

        print(f"{task:<10} {n:<10} {impl:<25} {value:>12}")


def main():
    random.seed(42)

    rows = []

    for n in (1000, 10000, 100000):
        rows.extend(bench_sorts(n))

    rows.extend(bench_search())

    for n in (1000, 10000):
        rows.extend(bench_two_sum(n))

    print_table(rows)

    csv_rows = []

    for task, n, impl, seconds in rows:
        csv_rows.append([
            task,
            n,
            impl,
            seconds,
        ])

    write_csv(
        csv_rows,
        "data/lab07/bench.csv",
        ("task", "n", "impl", "seconds"),
)


if __name__ == "__main__":
    main()