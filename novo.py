import json
import urllib.request

# URL de exemplo de onde vem o JSON com as receitas
url_receitas = "https://api.exemplo.com/receitas" 

try:
    # Faz a requisição para buscar o JSON
    requisicao = urllib.request.urlopen(url_receitas)
    dados = json.loads(requisicao.read().decode())

    # Salva as receitas em um arquivo local JSON
    with open("receitas_coletadas.json", "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)
    
    print("Receitas coletadas e salvas com sucesso!")

except Exception as e:
    print(f"Erro ao coletar receitas: {e}")