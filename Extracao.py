from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
import re

arquivos = [
    "locafacil1.html",
    "locafacil2.html"
]

dados = []

# =========================
# EXTRAÇÃO
# =========================
for arquivo in arquivos:
    with open(arquivo, "r", encoding="utf-8") as file:
        soup = BeautifulSoup(file, "html.parser")

        cards = soup.find_all("article", class_="listing-card")

        for card in cards:
            # TÍTULO
            titulo_tag = card.find("h2", class_="listing-title")
            titulo = titulo_tag.text.strip() if titulo_tag else None

            # PREÇO
            preco_tag = card.find(class_="listing-price")
            preco_texto = preco_tag.text.strip() if preco_tag else None

            if preco_texto and "R$" in preco_texto:
                preco = re.sub(r"[^\d]", "", preco_texto)
                preco = int(preco) if preco != "" else None
            else:
                preco = None

            # CIDADE
            cidade_tag = card.find("span", class_="city")
            cidade = cidade_tag.text.strip() if cidade_tag else None

            # ÁREA
            area_tag = card.find("li", class_="spec area")
            if area_tag:
                area_texto = area_tag.text
                area = re.sub(r"[^\d]", "", area_texto)
                area = int(area) if area != "" else None
            else:
                area = None

            # TIPO (EXTRA)
            tipo = card.get("data-tipo")

            dados.append({
                "titulo": titulo,
                "preco": preco,
                "cidade": cidade,
                "area": area,
                "tipo": tipo,
                "origem": arquivo
            })

# =========================
# CSV BRUTO
# =========================
df = pd.DataFrame(dados)
df.to_csv("dados_brutos.csv", index=False)

print("CSV bruto criado!")

# =========================
# TRATAMENTO
# =========================
df_tratado = df.copy()

# remover linhas sem preço ou cidade
df_tratado = df_tratado.dropna(subset=["preco", "cidade"])

# padronizar cidade
df_tratado["cidade"] = df_tratado["cidade"].replace({
    "Londrina": "Londrina/PR"
})

# remover duplicados
df_tratado = df_tratado.drop_duplicates()

# =========================
# CSV TRATADO
# =========================
df_tratado.to_csv("dados_tratados.csv", index=False)

print("CSV tratado criado!")

# =========================
# GRÁFICO 1 - PIZZA (CIDADES)
# =========================
contagem_cidade = df_tratado["cidade"].value_counts()

plt.figure()
plt.pie(contagem_cidade.values, labels=contagem_cidade.index, autopct="%1.1f%%")

plt.title("Distribuição de imóveis por cidade")
plt.savefig("grafico_pizza_cidades.png")
plt.show()

# =========================
# GRÁFICO 2 - PREÇO MÉDIO POR CIDADE
# =========================
media_preco = df_tratado.groupby("cidade")["preco"].mean()

plt.figure()
plt.bar(media_preco.index, media_preco.values)

plt.title("Preço médio por cidade")
plt.xlabel("Cidade")
plt.ylabel("Preço médio (R$)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("grafico_preco_medio.png")
plt.show()

# =========================
# GRÁFICO 3 - TIPOS DE IMÓVEIS
# =========================
contagem_tipo = df_tratado["tipo"].value_counts()

plt.figure()
plt.bar(contagem_tipo.index, contagem_tipo.values)

plt.title("Quantidade por tipo de imóvel")
plt.xlabel("Tipo")
plt.ylabel("Quantidade")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("grafico_tipos.png")
plt.show()

print("Gráficos gerados com sucesso!")