##
## EPITECH PROJECT, 2022
## B-CCP-400-PAR-4-1-theplazza-pierre.tran
## File description:
## Makefile
##

SRC			=	src/main.py	\

NAME		=	 301dannon

all:    $(NAME)

$(NAME):
		cp $(SRC) ./
		mv main.py $(NAME) 

clean:
	rm -f $(NAME)

fclean: clean

re:	fclean all

.PHONY: all clean fclean re