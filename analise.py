conteudo = open('alerta_logistico.log').read()

palavras = conteudo.split()


print("O ID com problema é", palavras[2])

with open('conclusao.txt', 'w') as f:
	f.write(f"O problema no sistema de logistica foi o ID: {palavras[2]}")
