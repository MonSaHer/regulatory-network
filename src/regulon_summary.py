# Programa regulon_summary que por cada TF obtiene
# Arac 2 araA, araB

# Algoritmo
# 1. Leer el archivo de texto y almacenar su contenido en una variable.
# 2. Crear una estrucutra para almacenar la información de cada TF.
# 3. Leer la inoformacion de ese TF

interactions = [
    ("AraC", "araA", "+"),
    ("AraC", "araB", "-"),
    ("LacI", "lacZ", "-"),
    ("CRP", "lacZ", "+"),
    ("CRP", "lacY", "+"),
]

# Creamos la estructura para almacenar la información de cada TF
# "AraC --> ["araC", "araB"]
regulon = {}
for tf, gene, effect in interactions:
    if tf not in regulon:
        regulon[tf] = []
    regulon[tf].append(gene)


# Imprimimos el resumen de cada TF
print("TF\tTotal genes\tGenes activados\tLista de genes")

for tf in sorted(regulon):
    total_genes = len(regulon[tf])
    lista_genes = ", ".join(regulon[tf])
    genes_activados = sum(1 for t, g, e in interactions if t == tf and e == "+")
    print(f"{tf}\t{total_genes}\t{genes_activados}\t{lista_genes}")
