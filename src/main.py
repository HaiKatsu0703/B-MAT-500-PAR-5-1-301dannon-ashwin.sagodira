#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## test [WSL: Ubuntu-22.04]
## File description:
## main
##

import sys
from src.error_handling import *

def main(argv):
    if (check_argument(len(argv), argv) == 84):
        exit(84)
    return 0

if (__name__ == "__main__"):
    main(sys.argv)