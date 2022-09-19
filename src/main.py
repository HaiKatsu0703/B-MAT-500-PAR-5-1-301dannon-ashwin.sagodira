#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## test [WSL: Ubuntu-22.04]
## File description:
## main
##

import sys
from src.error_handling import *
from src.sort_algorithms import *

def main(argv):
    if (check_argument(len(argv), argv) == 84):
        exit(84)
    temp_list = [1, 3, 2]
    # print("debug1")
    lst_sorted = selection_sort(temp_list)
    # print(lst_sorted)
    return 0

if (__name__ == "__main__"):
    main(sys.argv)