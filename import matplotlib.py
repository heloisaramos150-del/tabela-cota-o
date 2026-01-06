import matplotlib.pyplot as plt

# Dados
produtos = [
    "Açúcar Refinado", "Xarope Cola", "Dióxido de Carbono", "Garrafas PET 2L", 
    "Tampas Plásticas", "Rótulos Impressos", "Paletes de Madeira", 
    "Luvas de Segurança", "Produtos de Limpeza", "Papel A4"
]
cot1 = [140000, 180000, 30000, 120000, 15000, 25000, 32500, 24000, 25000, 8400]
cot2 = [165000, 210000, 38750, 141600, 16800, 31200, 36300, 27500, 29400, 9625]

# Configurar gráfico
x = range(len(produtos))
plt.figure(figsize=(12,6))
plt.bar([i-0.15 for i in x], cot1, width=0.3, label="Cotação 1", color="blue")
plt.bar([i+0.15 for i in x], cot2, width=0.3, label="Cotação 2", color="orange")
plt.xticks(x, produtos, rotation=45, ha="right")
plt.ylabel("Valor Total (R$)")
plt.title("Comparativo de Valores Totais por Produto - Cotação 1 vs Cotação 2")
plt.legend()
plt.tight_layout()
plt.show()
