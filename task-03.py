    # # Python має дві вбудовані функції сортування: sorted і sort. Функції сортування Python використовують Timsort — гібридний алгоритм сортування, що поєднує в собі сортування злиттям і сортування вставками.

    # # Порівняйте три алгоритми сортування: злиттям, вставками та Timsort за часом виконання. Аналіз повинен бути підтверджений емпіричними даними, отриманими шляхом тестування алгоритмів на різних наборах даних. Емпірично перевірте теоретичні оцінки складності алгоритмів, наприклад, сортуванням на великих масивах. Для заміру часу виконання алгоритмів використовуйте модуль timeit.

    # # Покажіть, що поєднання сортування злиттям і сортування вставками робить алгоритм Timsort набагато ефективнішим, і саме з цієї причини програмісти, в більшості випадків, використовують вбудовані в Python алгоритми, а не кодують самі. Зробіть висновки.

import timeit
import random

def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i-1
        while j >=0 and key < lst[j] :
                lst[j+1] = lst[j]
                j -= 1
        lst[j+1] = key 
    return lst

def merge_sort(lst):
    if len(lst) > 1:
        mid = len(lst) // 2
        L = lst[:mid]
        R = lst[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0
        
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                lst[k] = L[i]
                i += 1
            else:
                lst[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            lst[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            lst[k] = R[j]
            j += 1
            k += 1
    return lst

 # 1. Виконано порівняльний аналіз алгоритмів за часом виконання шляхом їх тестування на різних наборах даних.

    # 2. Емпірично перевірено теоретичні оцінки складності алгоритмів та доведено, що поєднання сортування злиттям і сортування вставками робить алгоритм Timsort набагато ефективнішим.

    # 3. Зроблено висновки щодо ефективності алгоритмів для даного випадку. Висновки оформлено у вигляді файлу readme.md до домашнього завдання.
    
def main():
    sizes = [100, 1000, 10000]
    results =[]
    for size in sizes:
        lst = [random.randint(1, 10000) for _ in range(size)]
        
        # Measure time for insertion sort
        insertion_time = timeit.timeit(lambda: insertion_sort(lst.copy()), number=10)
        
        # Measure time for merge sort
        merge_time = timeit.timeit(lambda: merge_sort(lst.copy()), number=10)
        
        # Measure time for Timsort (built-in sorted)
        timsort_time = timeit.timeit(lambda: sorted(lst), number=10)
        
        results.append((size, insertion_time, merge_time, timsort_time))
        
    print(f"{'Size':<10} | {'Insertion Sort':<20} | {'Merge Sort':<20} | {'Timsort':<20}")
    print("-" * 80)
    for size, insertion_time, merge_time, timsort_time in results:
        print(f"{size:<10} | {insertion_time:<20.6f} | {merge_time:<20.6f} | {timsort_time:<20.6f}")

if __name__ == "__main__":
    main()
