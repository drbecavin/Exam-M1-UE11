import setuptools

setuptools.setup(
    name="my-genomic",
    version="0.0.1",
    description="Un module pour lire les fichiers fasta",
    author="christophe becavin",
    packages=['genomic/','genomic/tools/'],
    entry_points={"console_scripts": ["my-genomic = genomic.genomic:run"]},
)