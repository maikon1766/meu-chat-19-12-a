import markdown

# Lê o arquivo .md
with open("manual.md", "r", encoding="utf-8") as f:
    texto_md = f.read()

# Transforma em HTML
texto_html = markdown.markdown(texto_md)

# Opcional: Adiciona um cabeçalho básico para ficar bonito
html_completo = f"""
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Manual</title>
    <link rel="stylesheet" href="style.css"> <!-- Se quiser usar o CSS do projeto -->
</head>
<body>
    {texto_html}
</body>
</html>
"""

# Salva como .html
with open("manual.html", "w", encoding="utf-8") as f:
    f.write(html_completo)

print("Convertido com sucesso!")