# ========== REGEX ==========

import re

string = '''Marina de Oliveira Sena (Taiobeiras, 26 de setembro de 1996) é uma cantora, compositora e produtora musical brasileira. 
Iniciou sua carreira como vocalista do grupo montes-clarense A Outra Banda da Lua, com apresentações em várias cidades do estado.'''

padrao = "Sena"

x = re.search(padrao, string)

print(x)
