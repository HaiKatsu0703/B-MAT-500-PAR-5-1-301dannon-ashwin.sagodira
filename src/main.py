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
from src.init_list import *
from src.print import *

def main(argv):
    row = []
    try:
        error_management(len(argv), argv)
        row = create_list(argv[1])
        final_print(row)
    except FileNotFoundError:
        print("Invalid argument")
        sys.exit(84)

if (__name__ == "__main__"):
    main(sys.argv)