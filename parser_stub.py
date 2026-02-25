# Parser stub for Martin grammar using ANTLR4 runtime (Python)
# Requires: antlr4-python3-runtime
# This file demonstrates how to invoke the generated parser and print the parse tree.

from antlr4 import FileStream, CommonTokenStream
# from MartinLexer import MartinLexer
# from MartinParser import MartinParser
# from antlr4.tree.Trees import Trees

import sys

def parse_file(path):
    print('This stub shows how to run the ANTLR parser after generating the runtime artifacts.')
    print('Install antlr4-python3-runtime and generate parser with:')
    print('  java -jar /path/to/antlr-4.9.2-complete.jar -Dlanguage=Python3 Martin.g4')
    print('\nThen run this script with the generated MartinLexer and MartinParser available.')
    # Example (commented since generated files are not present in this repo):
    # input_stream = FileStream(path, encoding='utf-8')
    # lexer = MartinLexer(input_stream)
    # stream = CommonTokenStream(lexer)
    # parser = MartinParser(stream)
    # tree = parser.program()
    # print(Trees.toStringTree(tree, None, parser))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python parser_stub.py examples/sample.mart')
        sys.exit(1)
    parse_file(sys.argv[1])
