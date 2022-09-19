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

def swap(row, i):
    tmp = row[i]
    row[i] = row[i + 1]
    row[i + 1] = tmp
    return row

def bubble_sort(row):
    count = 0
    op = 0
    tmp = 0
    i = 0
    
    while i != (len(row) - 1):
        if (row[i] > row[i + 1]):
            swap(row, i)
            count += 1
            op+=1
        i += 1
        if (count != 0 and i == len(row) - 1):
            i = 0
            count = 0
            op += 1
    return row

def quick_sort():
    pass

def merge_sort():
    pass