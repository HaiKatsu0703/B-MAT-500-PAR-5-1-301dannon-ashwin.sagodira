##
## EPITECH PROJECT, 2022
## B-MAT-500-PAR-5-1-301dannon-ashwin.sagodira
## File description:
## init_list
##

import sys

def check_list(row):
    for i in range (len(row)):
        for y in range (len(row[i])):
            if row[i][y].isdigit() == False and row[i][y] != '-' and row[i][y] != '.':
                print("Not a number")
                sys.exit(84)
    return 0

def check_line(file, tmp_row):
    count = 1
    for i in file:
        tmp_row.append(i)
        count += 1
    if (len(tmp_row) == 0):
        print("Wrong number of elements")
        sys.exit(84)
    return tmp_row

def check_is_number(nb):
    if str(nb).isnumeric() == False and str(nb).find('.') == False and str(nb).find('-') == False:
        print("Not a number")
        sys.exit(84)
    else:
        return 0

def create_list(filepath):
    file = open(filepath)
    tmp_row = []
    row = []
    new = ""

    tmp_row = check_line(file, tmp_row)

    
    for i in range (len(tmp_row[0])):
        if tmp_row[0][i] != ' ':
            new += tmp_row[0][i]
        else:
            new += " "
    test = new.split(" ")

    for i in range (len(test)):
        check_is_number(test[i])
    row = test
    check_list(row)
    try:
        for i in range(len(row)):
            if row[i].find('.'):
                row[i] = float(row[i])
            else:
                row[i] = int(row[i])
    except ValueError:
        print("Not a number")
        sys.exit(84)
    return row