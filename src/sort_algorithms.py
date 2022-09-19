##
## EPITECH PROJECT, 2022
## 301dannon
## File description:
## sort_algorithms
##


def selection_sort(lst: list[int]) -> list[int] and int:
    for i in range(0, len(lst) - 1):
        index_min = i
        for j in range(i+ 1, len(lst)):
            if lst[j] < lst[index_min]:
                index_min = j
        tmp = lst[index_min]
        lst[index_min] = lst[i]
        lst[i] = tmp
        print("one swap")
    return lst

def insertion_sort(lst):
    for i in range(len(lst) - 1):
        while i >= 0 and lst[i] > lst[i + 1]:
        # if i > i + 1:
            tmp = lst[i]
            lst[i] = lst[i + 1]
            lst[i + 1] = tmp
    return lst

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

def quick_sort(lst, low , high):
    # for i in range(len(lst)):
    pi = partition(lst, min(lst), max(lst))
    quick_sort(lst, low, pi - 1)
    quick_sort(lst, pi + 1, high)



def partition(lst, low, high):
    pivot = lst[0]
    i = low - 1
    for j in range(low, high - 1):
        if lst[j] < pivot:
            i += 1
            tmp = lst[i]
            lst[i] = lst[j]
            lst[j] = tmp
        tmp = lst[i + 1]
        lst[i + 1] = lst[high]
        lst[high] = tmp
        return i + 1


def merge_sort():
    pass