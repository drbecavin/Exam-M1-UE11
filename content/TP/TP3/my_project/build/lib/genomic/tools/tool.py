import os
    
"""
This is the genomic.tools module
"""
def read_file(filename):
    """
    Read a file and return its lines as a List.
    
    :param filename: Path of the file
    
    :return: List of lines in the file
    """
    if os.path.exists(filename) :
        print(f"{filename} a ete trouve")
        # Lecture du fichier
        file = open(filename, "r")
        lines = file.readlines()
        file.close()
        return lines

def is_identifiant(line):
    """
    Test if a line is a fasta identifier : contains '>'
    
    :param line: Line of text
    
    :return: True if it contains '>'
    """
    if ">" in line :
        return True
    else:
        return False