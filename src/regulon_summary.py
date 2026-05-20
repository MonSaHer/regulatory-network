import os

# Declarar lista
interactions = []

filename = "data/raw/NetworkRegulatorGene.tsv"


# Crear función para cargar interacciones
def load_interactions(filename):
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

                # Validar existencia de effect
                if effect not in ["+", "-", "-+"]:
                    continue

                # Agregar interacción a la lista
                interactions.append((TF, gene, effect))

    return interactions


# Crear función para construir regulón
def build_regulon(interactions):

    # Crear diccionario con lista de genes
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
    return regulon


# Crear función para determinar tipo de TF
def tf_type(data):

    activados = data["activados"]
    reprimidos = data["reprimidos"]
    if activados > 0 and reprimidos == 0:
        tipo_tf = "activador"
    elif reprimidos > 0 and activados == 0:
        tipo_tf = "represor"
    elif activados > 0 and reprimidos > 0:
        tipo_tf = "dual"
    return tipo_tf


def write_summary(regulon, output_file):
    """Writes the regulon summary to a TSV file.
    Args:
        regulon (dict): Dictionary with TF as keys and dicts containing 'genes', 'activados', 'reprimidos'.
        output_file (str): Path to the output file.
    """

    with open(output_file, "w") as f:
        f.write("TF\tTotal de Genes\t Activados\t Reprimidos\tTipo\tLista de genes\n")

        for TF in sorted(regulon):
            total_genes = len(regulon[TF]["genes"])
            lista_genes = " | ".join(regulon[TF]["genes"])
            activados = regulon[TF]["activados"]
            reprimidos = regulon[TF]["reprimidos"]

            # Determinar tipo del TF
            tipo_tf = tf_type(regulon[TF])
            f.write(
                f"\n{TF}\t{total_genes}\t{activados}\t{reprimidos}\t{tipo_tf}\t{lista_genes}\n"
            )


def main():
    """Main function to load interactions, build regulon, and write summary."""
    filename = "data/raw/NetworkRegulatorGene.tsv"
    interactions = load_interactions(filename)

    regulon = build_regulon(interactions)

    output_filename = "data/results/regulon_summary.tsv"
    write_summary(regulon, output_filename)


if __name__ == "__main__":
    main()
