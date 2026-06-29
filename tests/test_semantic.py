import unittest
from src.lexer import Lexer
from src.parser import Parser
from src.ast_builder import ASTBuilder
from src.semantic import SemanticAnalyzer, SemanticError

class TestSemantic(unittest.TestCase):
    def _analyze(self, source: str):
        lexer = Lexer(source)
        parser = Parser(lexer.tokenize())
        cst = parser.parse_program()
        builder = ASTBuilder()
        ast = builder.build(cst)
        analyzer = SemanticAnalyzer()
        analyzer.analyze(ast)
        return analyzer

    def test_valid_program(self):
        """Program yang valid harus lolos tanpa error"""
        source = '''
        x = 10
        ngomong(x)
        '''
        analyzer = self._analyze(source)
        self.assertTrue(analyzer.symbol_table.lookup('x'))

    def test_undeclared_variable(self):
        """Make variabel yang durung dideklarasi harus error"""
        source = 'ngomong(variabel_ora_ana)'
        with self.assertRaises(SemanticError) as context:
            self._analyze(source)
        self.assertIn("durung dideklarasiaken", str(context.exception))

    def test_function_scope(self):
        """Parameter fungsi harus valid nang njero scope fungsi"""
        source = '''
        gawe salam(jeneng) {
            ngomong(jeneng)
        }
        '''
        self._analyze(source)  # Should not raise

    def test_break_outside_loop(self):
        """Break nang njaba loop harus error"""
        source = 'mandeg'
        with self.assertRaises(SemanticError) as context:
            self._analyze(source)
        self.assertIn("nang njaba perulangan", str(context.exception))

    def test_continue_outside_loop(self):
        """Continue nang njaba loop harus error"""
        source = 'terus_bae'
        with self.assertRaises(SemanticError) as context:
            self._analyze(source)
        self.assertIn("nang njaba perulangan", str(context.exception))

    def test_break_inside_loop(self):
        """Break nang njero loop harus valid"""
        source = '''
        x = 0
        selagi (x < 10) {
            mandeg
        }
        '''
        self._analyze(source)  # Should not raise

    def test_nested_scope(self):
        """Variabel nang scope njaba bisa diakses nang scope njero"""
        source = '''
        x = 10
        nek (x > 5) {
            ngomong(x)
        }
        '''
        self._analyze(source)  # Should not raise

    def test_class_declaration(self):
        """Kelas harus terdaftar nang symbol table"""
        source = '''
        kelas Jalma {
            gawe __init__(ingsun) {
                lewat
            }
        }
        '''
        analyzer = self._analyze(source)
        self.assertTrue(analyzer.symbol_table.lookup('Jalma'))

if __name__ == '__main__':
    unittest.main()
