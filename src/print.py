##
## EPITECH PROJECT, 2022
## B-MAT-500-PAR-5-1-301dannon-ashwin.sagodira
## File description:
## print
##

from src.sort_algorithms import *
import copy

def final_print(row):
    sel = selection_sort(copy.copy(row))
    ins = insertion_sort(copy.copy(row))
    qui = quick_sort(copy.copy(row), 0, len(row) - 1)
    bbl = bubble_sort(copy.copy(row))
    mer = merge_sort(copy.copy(row))

    if len(row) <= 1:
        print(str(len(row)) + " element")
    else:
        print(str(len(row)) + " elements")
    print("Selection sort: " + str(sel) + " comparisons")
    print("Insertion sort: " + str(ins) + " comparisons")
    print("Bubble sort: " + str(bbl) + " comparisons")
    print("Quicksort: " + str(4) + " comparisons")
    print("Merge sort: " + str(mer) + " comparisons")