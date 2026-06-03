from selenium import webdriver
from selenium.webdriver.common.by import By
import os
from time import sleep

driver = webdriver.Chrome()
driver.get("https://lista.mercadolivre.com.br/ps5")
input("Pressione Enter para continuar...")
sleep(5)

produtos = driver.find_elements(By.XPATH, "//h3[@class='poly-component__title-wrapper']")
precos   = driver.find_elements(By.XPATH, "//span[@class='andes-money-amount__fraction']")

print(f"Produtos: {len(produtos)} | Preços: {len(precos)}")

with open("produtos.csv", "a", encoding="utf-8") as arquivo:
    for produto, preco in zip(produtos, precos):
        linha = f"{produto.text};{preco.text}{os.linesep}"
        arquivo.write(linha)
        print(linha.strip())

print("✅ Salvo em produtos.csv")
driver.quit()