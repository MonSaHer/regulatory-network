import os

# Declarar lista
interactions = []

filename = "data/raw/NetworkRegulatorGene.tsv"

if not os.path.exists(filename):
    print("Error: archivo no encontrado")
    exit(1)
else:
    with open(filename) as f:

        for line in f:

            line = line.strip()

            # Ignorar líneas vacías
            if not line:
                continue

            # Ignorar comentarios
            if line.startswith("#"):
                continue

            # Ignorar encabezado
            if line.startswith("1)regulatorId"):
                continue

            # Agregar tabulacion por columna
            fields = line.split("\t")

            # Validar número mínimo de columnas
            if len(fields) <= 6:
                continue

            # Declarar columnas a utilizar
            TF = fields[1]
            gene = fields[4]
            effect = fields[5]

            # Validar existencia deeffect
            if effect not in ["+", "-", "-+"]:
                continue

            # Agregar interacción a la lista
            interactions.append((TF, gene, effect))


# Crear iccionario con lista de genes
regulon = {}

# Agregar genes al diccionario
for TF, gene, effect in interactions:

    # Validar existencia de TF en el diccionario
    if TF not in regulon:
        regulon[TF] = {"genes": [], "activados": 0, "reprimidos": 0}
    regulon[TF]["genes"].append(gene)

    # Validar si la interacción es positiva
    if effect == "+":
        regulon[TF]["activados"] += 1

    # Validar si la interacción es negativa
    elif effect == "-":
        regulon[TF]["reprimidos"] += 1

    # Validar si la interacción es mixta
    elif effect == "-+":
        regulon[TF]["reprimidos"] += 1
        regulon[TF]["activados"] += 1

# Crear archivo de salida
output_filename = "data/results/regulon_summary.tsv"
with open(output_filename, "w") as f:
    f.write(
        "TF\tTotal de genes regulados\tActivados\tReprimidos\tTipo TF\tLista de genes\n"
    )
    for TF in sorted(regulon):
        total_genes = len(regulon[TF]["genes"])
        lista_genes = " | ".join(regulon[TF]["genes"])
        activados = regulon[TF]["activados"]
        reprimidos = regulon[TF]["reprimidos"]

        # Determinar tipo del TF
        if activados > 0 and reprimidos == 0:
            tipo_tf = "activador"
        elif reprimidos > 0 and activados == 0:
            tipo_tf = "represor"
        elif activados > 0 and reprimidos > 0:
            tipo_tf = "dual"
        f.write(
            f"\n{TF}\t{total_genes}\t{activados}\t{reprimidos}\t{tipo_tf}\t{lista_genes}\n"
        )
