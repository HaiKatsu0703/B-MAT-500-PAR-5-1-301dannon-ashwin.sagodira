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
    return tmp_row
    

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
        if test[i].find("."):
            row.append(float(test[i]))
        else:    
            row.append(int(test[i]))
    #check_list(row)
    return row