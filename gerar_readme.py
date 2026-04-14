titulo = "# Projeto de Automação de Logs de Logística\n\n"
descricao = "Este projeto utiliza Bash e Python para identificar erros críticos em logs de vendas e gerar relatórios automáticos.\n\n"
tecnologias = "## Tecnologias Utilizadas:\n* Linux/WSL\n* Bash Scripting\n* Python 3\n* Git & GitHub"

with open("README.md", "w", encoding="utf-8") as f:
    f.write(titulo + descricao + tecnologias)

print("README.md gerado com sucesso!")
