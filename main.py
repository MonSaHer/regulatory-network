# Declarar la lista
interactions = []

# Abrir el archivo desde data, ignorar encabeado y
with open("data/raw/NetworkRegulatorGene.tsv", "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        if line.startswith("#"):
            continue

        if line.startswith("regulatorid"):
            continue

        fields = line.strip().split("\t")
        if len(fields) < 6:
            continue

        TF = fields[1]
        gene = fields[3]
        effect = fields[4]
        if effect not in ["+", "-"]:
            continue

        interactions.append((TF, gene, effect))
        print(interactions)
