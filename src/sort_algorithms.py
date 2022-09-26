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
        tmp = lst[i + 1]
        j = i
        while j >= 0 and lst[j] > tmp:
            lst[j + 1] = lst[j]
            j -= 1
            op+=1
        lst[j + 1] = tmp
        
    # print("lst sorted after insertion sort", lst)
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

def quick_sort(lst, left , right):
    if len(lst) == 1:
        return lst
    if left < right:
        pi = partition(lst, left, right)
        quick_sort(lst, left, pi - 1)
        quick_sort(lst, pi + 1, right)
    return lst

def partition(lst, left, right):
    pivot = lst[right]
    ptr = left
    for j in range(left, right):
        if lst[j] <= pivot:
            lst[ptr], lst[j] = lst[j], lst[ptr]
            ptr += 1
    lst[ptr], lst[right] = lst[right], lst[ptr]
    return ptr

def merge_sort():
    pass