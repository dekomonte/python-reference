# ========== REGEX ==========

# Uma expressão regular especifica um conjunto de strings que corresponde a ela;
# as funções neste módulo permitem que você verifique se uma determinada string corresponde a uma determinada expressão regular

import re

#Compila um padrão de expressão regular em um objeto expressão regular, que pode ser usado para correspondência em outros métodos
pattern = re.compile("this")

string = "search this inside of this text please this!"

# Percorre a string procurando o primeiro local onde o padrão pattern de expressão regular produz uma correspondência e retorna um Match correspondente
a = pattern.search(string)

# Retorna todas as correspondências não sobrepostas do padrão pattern em string, como uma lista de strings ou tuplas.
b = pattern.findall(string)

# Retorna um Match se a string corresponder ao padrão pattern da expressão regular
c = pattern.fullmatch(string)


print("search: ", a)
print("findall: ", b)
print("fullmatch: ", c)

