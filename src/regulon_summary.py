import os
import argparse


def leer_argumentos():
    parser = argparse.ArgumentParser(
        description="Construye un resumen de regulon a partir de un archivo .tsv"
    )

    parser.add_argument("input_file", help="Nombre al archivo de interacciones")

    parser.add_argument("output_file", help="Nombre al archivo de salida")

    parser.add_argument(
        "--min_genes",
        type=int,
        default=0,
        help="Minimum number of regulated genes per TF",
    )

    args = parser.parse_args()

    return args


###############
# Lectura de archivo y extracción de interacciones
###############
# Responsabilidad: Leer interacciones desde archivo
# Entrada: Archivo
# Salida: Listas de interacciones (TF, gene, effect)
###############


def load_interactions(filename):
    """Loads interactions from a TSV file.

    Args:
        filename (str): The path to the TSV file containing interactions.

    Returns:
        list: A list of tuples, each containing (TF, gene, effect).
    """
    # Declarar lista de interacciones
    interactions = []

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


###############
# Generar el diccionario de regulon por cada TF
###############
# Responsabilidad: Generar el diccionario con claves
# Entrada: Interactions (TF, gene, effect)
# Salida: Diccionario Regulon
###############


def filter_regulon_by_min_genes(regulon, min_genes):
    """
    Filter TFs by minimum number of genes.
    """

    filtered_regulon = {}

    for tf, genes in regulon.items():

        if len(genes) >= min_genes:
            filtered_regulon[tf] = genes

    return filtered_regulon

    """Builds the regulon dictionary from interactions.

    Args:
        interactions (list): List of tuples (TF, gene, effect).

    Returns:
        dict: Dictionary with TF as keys and dicts containing 'genes', 'activados', 'reprimidos'.
    """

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


# Guardar solo los genes mayores a gen_min
#################
# Responsabilidad: Generar el diccionario filtrado con claves
# Entrada: Diccionario Regulon, número mínimo de genes
# Salida: Diccionario Regulon filtrado
###############


def filter_regulon_by_gene_count(regulon, min_genes):
    """Filtra el regulon para incluir solo TFs que regulan al menos un número mínimo de genes.

    Args:
        regulon (dict): Diccionario original
        min_genes (int): Numero mínimo de genes regulados para incluir un TF en el resumen

    Returns:
        dict: un regulon filtrado que solo incluye TFs con al menos min_genes regulados
    """
    filtered_regulon = {}
    for TF, data in regulon.items():
        gene_count = len(data["genes"])
        if gene_count >= min_genes:
            filtered_regulon[TF] = data
    return filtered_regulon


################
# Determinar el tipo de TF (activador, represor, dual)
# Entrada: Dccionario Regulon
# Salida: Tipo de TF (activador, represor, dual)
###############


def tf_type(data):
    """Determines the type of transcription factor based on activation and repression counts.

    Args:
        data (dict): Dictionary with 'activados' and 'reprimidos' counts.

    Returns:
        str: Type of TF ('activador', 'represor', or 'dual').
    """

    activados = data["activados"]
    reprimidos = data["reprimidos"]
    if activados > 0 and reprimidos == 0:
        tipo_tf = "activador"
    elif reprimidos > 0 and activados == 0:
        tipo_tf = "represor"
    elif activados > 0 and reprimidos > 0:
        tipo_tf = "dual"
    return tipo_tf


###############
# Imprimir el resumen de cada TF
###############
# Responsabilidad: Crear un archivo de resumen
# Entrada: Diccionario Regulon
# Salida: Archivo de resumen
###############


def write_summary(regulon, output_filename):
    """Writes the regulon summary to a TSV file.
    Args:
        regulon (dict): Dictionary with TF as keys and dicts containing 'genes', 'activados', 'reprimidos'.
        output_filename (str): Path to the output file.
    """

    with open(output_filename, "w") as f:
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


#######
# Main
#######


def main():

    def main():
        """Main function to load interactions, build regulon, and write summary."""

        argumentos = leer_argumentos()

        filename = argumentos.input_file
        output_filename = argumentos.output_file

        interactions = load_interactions(filename)

        regulon = build_regulon(interactions)

        regulon = filter_regulon_by_min_genes(regulon, argumentos.min_genes)

        write_summary(regulon, output_filename)


if __name__ == "__main__":
    main()
