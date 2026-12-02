import random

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


def check_sorting(fn, trials=100):
    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-100, 100) for _ in range(n)]
        original = list(nums)

        result = fn(nums)

        assert result == sorted(nums), (
            f"{fn.__name__} ошиблась на {nums}: {result}"
        )
        assert nums == original, (
            f"{fn.__name__} изменила исходный список"
        )


def check_search():
    for _ in range(100):
        n = random.randint(0, 50)
        nums = [random.randint(-20, 20) for _ in range(n)]
        x = random.randint(-20, 20)

        result = linear_search(nums, x)

        try:
            expected = nums.index(x)
        except ValueError:
            expected = -1

        assert result == expected, (
            f"linear_search ошиблась на {nums}, x={x}: {result}"
        )

        sorted_nums = sorted(nums)
        result = binary_search(sorted_nums, x)

        if x in sorted_nums:
            assert result != -1
            assert sorted_nums[result] == x
        else:
            assert result == -1

    edge_cases = [
        ([], 5),
        ([5], 5),
        ([5], 3),
        ([1, 2], 1),
        ([1, 2], 2),
        ([1, 2], 3),
    ]

    for nums, x in edge_cases:
        result = binary_search(nums, x)

        if x in nums:
            assert result != -1
            assert nums[result] == x
        else:
            assert result == -1


def check_two_sum(trials=100):
    for _ in range(trials):
        n = random.randint(0, 30)
        nums = [random.randint(-20, 20) for _ in range(n)]

        if n >= 2 and random.random() < 0.8:
            i = random.randint(0, n - 2)
            j = random.randint(i + 1, n - 1)
            target = nums[i] + nums[j]
        else:
            target = random.randint(-40, 40)

        brute = two_sum_brute(nums, target)
        fast = two_sum_fast(nums, target)

        if brute is None:
            assert fast is None, (
                f"two_sum_fast нашла ответ, которого нет: "
                f"nums={nums}, target={target}, result={fast}"
            )
        else:
            assert fast is not None, (
                f"two_sum_fast не нашла ответ: "
                f"nums={nums}, target={target}"
            )

            i, j = fast
            assert i < j
            assert nums[i] + nums[j] == target


def main():
    random.seed(42)

    checks = 0

    for fn in (bubble_sort, insertion_sort, selection_sort):
        check_sorting(fn)
        checks += 100

    check_search()
    checks += 100

    check_two_sum()
    checks += 100

    print(f"OK: {checks} проверок")


if __name__ == "__main__":
    main()