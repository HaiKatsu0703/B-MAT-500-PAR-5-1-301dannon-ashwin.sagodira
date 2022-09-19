##
## EPITECH PROJECT, 2022
## 301dannon
## File description:
## sort_algorithms
##


def selection_sort(lst: list[int]) -> list[int] and int:
    for i in lst:
        index_min = i
        for j in range(0, i):
            if lst[j] < lst[index_min]:
                index_min = j
        tmp = lst[index_min]
        lst[index_min] = lst[i]
        lst[i] = tmp
        # print("debug")
    return lst

def insertion_sort():
    pass

def bubble_sort():
    pass

def quick_sort():
    pass

def merge_sort():
    pass