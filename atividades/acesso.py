# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    acesso.py                                          :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: gustaoli <gustaoli@student.42sp.org.br>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/04 16:02:17 by gustaoli          #+#    #+#              #
#    Updated: 2026/03/04 16:03:06 by gustaoli         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

login = input("Usuário:	")
senha = input("Senha:		")

if login == "admin" and senha == "1234" :
    print("Acesso liberado!")
else :
    print("Acesso negado.")
