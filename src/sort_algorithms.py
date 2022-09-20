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
        #print("one swap")
    return op

def insertion_sort(lst):
    op = 0
    for i in range(len(lst) - 1):
        while i >= 0 and lst[i] > lst[i + 1]:
        # if i > i + 1:
    #        tmp = lst[i]
    #        lst[i] = lst[i + 1]
    #        lst[i + 1] = tmp
    #        op +=1
    #return op
            #print("swap occured")
            lst[i], lst[i + 1] = lst[i + 1], lst[i]
            op+=1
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
    if low < high:
        pi = partition(lst, min(lst), max(lst))
        quick_sort(lst, min(lst), pi - 1)
        quick_sort(lst, pi + 1, max(lst))
    return lst

def partition(lst, low, high):
    pivot = lst[-1]
    i = low - 1
    for j in range(low, high - 1):
        if lst[j] < pivot:
            i += 1
            lst[i], lst[j] = lst[j], lst[i]
    lst[i + 1], lst[lst.index(high)] = lst[lst.index(high)], lst[i + 1]
    return i + 1

def merge_sort():
    pass