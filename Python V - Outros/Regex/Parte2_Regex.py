# ========== REGEX ==========

import re

string = """Marina de Oliveira Sena (Taiobeiras, 26 de setembro de 1996) é uma cantora, compositora e produtora musical brasileira. 
Iniciou sua carreira como vocalista do grupo montes-clarense A Outra Banda da Lua, com apresentações em várias cidades do estado."""


x = re.search("Sena", string)
y = re.findall("[a-z]", string)

# Verifica se a string comeca com uma palavra especifica
z = re.findall("^Marina", string)
w = re.findall("^Caio", string)

# Verifica se a string termina com uma palavra especifica
a = re.findall(".$", string)
b = re.findall("Caio$", string)


print("x: ", x)
print("y: ", y)
print("z: ", z)
print("w: ", w)
print("a: ", a)
print("b: ", b)
