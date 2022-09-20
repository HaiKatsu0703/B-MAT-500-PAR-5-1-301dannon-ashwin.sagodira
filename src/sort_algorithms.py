##
## EPITECH PROJECT, 2022
## 301dannon
## File description:
## sort_algorithms
##

import math as m

def selection_sort(lst: list[int]) -> list[int] and int:
    op = 0
    for i in range(0, len(lst) - 1):
        index_min = i
        for j in range(i+ 1, len(lst)):
            if lst[j] < lst[index_min]:
                index_min = j
                op += 1
            else:
                op+=1
        tmp = lst[index_min]
        lst[index_min] = lst[i]
        lst[i] = tmp
    return op

def insertion_sort(lst):
    op = 0
    for i in range(len(lst) - 1):
        while i >= 0 and lst[i] > lst[i + 1]:
        # if i > i + 1:
            tmp = lst[i]
            lst[i] = lst[i + 1]
            lst[i + 1] = tmp
            op +=1
    return op

def swap(row, i):
    tmp = row[i]
    row[i] = row[i + 1]
    row[i + 1] = tmp
    return row

def bubble_sort(row):
    count = 0
    op = 0
    i = 0
    list_size = len(row) - 1
    res = 0
    
    #while i != (list_size):
    #    if (row[i] > row[i + 1]):
    #        swap(row, i)
    #    i += 1
    #    if (count != 0 and i == list_size):
    #        i = 0
    #        count = 0
    for z in range (list_size):
        op += (list_size - z)
    return op

def quick_sort(lst, low , high):
    # for i in range(len(lst)):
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


def partition():
    pass

def merge_sort(row):
    pass