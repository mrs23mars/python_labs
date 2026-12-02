# ЛР7 — Поиск, сортировка и измерение времени

## Задание А — Поиск

### Линейный поиск

```python
def linear_search(nums, x):
    for i in range(len(nums)):
        if nums[i] == x:
            return i
    return -1
```

Проходим по всем элементам списка и сравниваем их с x. Если находим совпадение, возвращаем индекс элемента. Если ничего не нашли, возвращаем -1

### Бинарный поиск

```python
def binary_search(sorted_nums, x):
    lo = 0
    hi = len(sorted_nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_nums[mid] == x:
            return mid
        elif sorted_nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```

Работаем с уже отсортированным списком. Находим середину и сравниваем её с искомым элементом. Если элемент больше, продолжаем поиск в правой половине, если меньше - в левой. Так постепенно сокращаем область поискаю.

### Two Sum — перебор

```python
def two_sum_brute(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return i, j
    return None
```

Перебираем все возможные пары элементов и проверяем, равна ли их сумма target. Если подходящая пара найдена, возвращаем её индексы. Если решения нет, возвращаем None.

### Two Sum — словарь

```python
def two_sum_fast(nums, target):
    seen = {}
    for i in range(len(nums)):
        needed = target - nums[i]
        if needed in seen:
            return seen[needed], i
        seen[nums[i]] = i
    return None
```

Создаём словарь, в котором храним уже просмотренные числа и их индексы. Для каждого элемента вычисляем, какое число нам ещё нужно для получения target. Если оно уже есть в словаре, возвращаем индексы найденной пары.

## Задание Б — Сортировки

### Сортировка пузырьком

```python
def bubble_sort(nums):
    result = list(nums)
    for i in range(len(result) - 1):
        swapped = False
        for j in range(len(result) - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result
```

Создаём копию исходного списка, чтобы не изменять его. Сравниваем соседние элементы и меняем их местами, если они стоят в неправильном порядке. Если за проход обменов не было, значит список уже отсортирован.

### Сортировка вставками

```python
def insertion_sort(nums):
    result = list(nums)
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and result[j] > current:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result
```

Берём очередной элемент и сравниваем его с предыдущими. Пока предыдущие элементы больше, сдвигаем их вправо. После этого вставляем текущий элемент на подходящее место.

### Сортировка выбором

```python
def selection_sort(nums):
    result = list(nums)
    for i in range(len(result)):
        min_index = i
        for j in range(i + 1, len(result)):
            if result[j] < result[min_index]:
                min_index = j
        result[i], result[min_index] = result[min_index], result[i]
    return result
```

На каждом шаге ищем минимальный элемент в оставшейся части списка и меняем его местами с текущим. Все три сортировки возвращают новый список и не изменяют исходный.

## Задание В — Проверка корректности

Для проверки алгоритмов создан файл `check.py`. С помощью assert сравниваем результаты сортировок с результатом sorted, линейный поиск — с list.index, а также проверяем оба решения Two Sum.

Запуск:
![scr_check](/images/lab07/scr_check.png)

Все проверки прошли успешно, ошибок не обнаружено.

## Задание Г — Измерение времени

Для измерения времени создан файл `bench.py`. Используем timeit, а для воспроизводимости результатов задаём random.seed(42). Сравниваем время работы алгоритмов на списках разного размера.

### Результаты бенчмарка

![scr_bench](/images/lab07/scr_bench.png)

Для сортировок на 100 000 элементов указано > 60 секунд, так как их выполнение занимает слишком много времени.

В Two Sum подходящая сумма составляется из первых двух элементов списка, поэтому оба алгоритма находят пару практически сразу. Из-за этого результаты не показывают разницу во времени в худшем случае.