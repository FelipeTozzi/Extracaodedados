from bs4 import BeautifulSoup


with open("santamerica.html", "rb") as f: #Encontra o arquivo HTML e lê ele.
    soup = BeautifulSoup(f, "html.parser")

print("HTML carregado!")

imoveis = soup.find_all("div", class_="card-info-imovel") #Encontra todas as divs com a classe "card-info-imovel", que contém as informações dos imóveis.

print("Quantidade de imóveis:", len(imoveis)) 

# 3. Criar TXT
with open("DadosExtraidos.txt", "w", encoding="utf-8") as arquivo: #Cria um arquivo TXT para escrever os dados extraídos. O encoding "utf-8" é usado para garantir que caracteres especiais sejam corretamente salvos.

    for i, imovel in enumerate(imoveis, start=1):

        #Nome
        titulo_tag = imovel.find("h2")
        titulo = titulo_tag.get_text(strip=True) if titulo_tag else "N/A"

        #Local
        local_tag = imovel.find("div", class_="card-bairro-cidade-texto")
        local = local_tag.get_text(strip=True) if local_tag else "N/A"

        #Descrição
        desc_tag = imovel.find("p")
        descricao = desc_tag.get_text(strip=True) if desc_tag else "N/A"

        #Copia tudo
        arquivo.write(f"Imóvel {i}\n")
        arquivo.write(f"Título: {titulo}\n")
        arquivo.write(f"Localização: {local}\n")
        arquivo.write(f"Descrição: {descricao}\n")
        arquivo.write("-" * 50 + "\n")

print("TXT gerado com sucesso!") #comfirmação de execução