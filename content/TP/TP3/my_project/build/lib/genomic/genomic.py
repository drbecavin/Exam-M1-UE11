import os
import sys
import argparse

# Marche pour exécution en ligne de commande
#from tools import tool
# Marche pour tester depuis jupyter
from .tools import tool

"""
This is the genomic module
"""
         

def parse_fasta(lines) :
    """
    Parcourir les lignes du fasta pour créer un dictionnaire {identifiant : séquence} 
    
    :param lines: Liste contenant toutes les lignes du fichier
    
    :return: dictionnaire contenant les séquences {identifiant : séquence} 
    """
    i = 0
    dict_seq = {}
    identifiant = ""
    # Parcours des lignes
    while i < len(lines) :
        line = lines[i].strip()
        # Recupere l'identfiant de séquence
        if tool.is_identifiant(line) :
            identifiant = line
        else :
            # Si la sequence est sur plusieurs lignes, ajoute la nouvelle ligne de sequence à la  sequence existante
            if identifiant in dict_seq :
                dict_seq[identifiant] = dict_seq[identifiant] + line
            # Crée une nouvelle entrée dans le dictionnaire
            else :
                identifiant = identifiant.replace('>','')
                dict_seq[identifiant] = line
        i = i+1
    return dict_seq


def convert_RNA(dict_seq):
    """
    Convertir les séquences d'ADN en séquence d'ARN
    
    :param dict_seq: Le dictiionnaire de séquence à convertir.
    
    :return: Un dictionnaire de séquence converties
    """
    new_dict_seq = {}
    for key, seq in dict_seq.items():
        seq_rna = seq.replace('T', 'U')
        new_dict_seq[key] = seq_rna
    return(new_dict_seq)

    
def parse(filename):
    """
    Parser un fasta trouver dans filename
    
    :param filename: Chemin du fichier fasta
    
    :return: None
    """
    lines = read_file(filename)
    if len(lines) != 0:
        dict_seq = parse_fasta(lines)
        print(dict_seq)


def run():
    """
    Run fonction du module genomic
    """
    parser = argparse.ArgumentParser(
        prog="my-genomic",
        usage="my-genomic filename --RNA",
        description="Parse un fichier fasta"
    )

    parser.add_argument(
        "filename",
        type=str,
        help="Required argument: le chemin du fichier fasta",
    )
    parser.add_argument(
        "--RNA",
        action='store_true',
        help="Argument optionnel : Si présent, les séquences vont etre converties en ARN."
    )
    
    # Parse all args
    args = parser.parse_args()
    filename = args.filename
    
    lines = tool.read_file(filename)
    dict_seq = parse_fasta(lines)
    if args.RNA :
        dict_seq = convert_RNA(dict_seq)
    print(dict_seq)


if __name__ == "__main__":
    print("je suis ici")
    run()
    
