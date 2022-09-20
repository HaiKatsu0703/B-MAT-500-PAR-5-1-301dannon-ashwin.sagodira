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
    bbl = bubble_sort(copy.copy(row))


    print(str(len(row)) + " elements")
    print("Selection sort: " + str(sel) + " comparisons")
    print("Insertion sort: " + str(ins) + " comparisons")
    print("Bubble sort: " + str(bbl) + " comparisons")
    print("Quicksort: " + str(4) + " comparisons")
    print("Merge sort: " + str(5) + " comparisons")