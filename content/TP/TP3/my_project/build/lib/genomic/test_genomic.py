from .tools.tool import is_identifiant, read_file
from . import genomic

def test_isidentifiant():
    assert is_identifiant("> geneA") == True

def test_read_file():
    filename = "example/example.fa"
    lines = read_file(filename)
    assert len(lines) == 4

def test_parse_fasta():
    """
    Test de la methode genomic./parse_fasta()
    """
    print(genomic.__dict__)
    lines = ['>seq1\n', 'ATG\n', '>seq2\n', 'GTA']
    dict_seq = genomic.parse_fasta(lines)
    assert dict_seq == {'seq1': 'ATG', 'seq2': 'GTA'}