import unittest
from src.lexer import Lexer
from src.parser import Parser
from src.ast_builder import ASTBuilder
from src.semantic import SemanticAnalyzer
from src.optimizer import ASTOptimizer
from src.codegen import CodeGenerator

class TestCodegen(unittest.TestCase):
    def _generate(self, source: str) -> str:
        lexer = Lexer(source)
        parser = Parser(lexer.tokenize())
        cst = parser.parse_program()
        builder = ASTBuilder()
        ast = builder.build(cst)
        analyzer = SemanticAnalyzer()
        analyzer.analyze(ast)
        optimizer = ASTOptimizer()
        ast = optimizer.optimize(ast)
        codegen = CodeGenerator()
        return codegen.generate(ast)

    def test_print_generation(self):
        """ngomong harus dadi print"""
        code = self._generate('ngomong("Assalamualaikum")')
        self.assertIn('print("Assalamualaikum")', code)

    def test_assignment_generation(self):
        """Assignment harus di-generate kanthi bener"""
        code = self._generate('x = 10')
        self.assertIn('x = 10', code)

    def test_function_generation(self):
        """Fungsi harus di-generate dadi def Python"""
        source = '''
        gawe tambah(a, b) {
            balekaken a + b
        }
        '''
        code = self._generate(source)
        self.assertIn('def tambah(a, b):', code)
        self.assertIn('return', code)

    def test_if_generation(self):
        """nek harus dadi if"""
        source = '''
        x = 10
        nek (x > 5) {
            ngomong("Gedhe")
        }
        '''
        code = self._generate(source)
        self.assertIn('if', code)
        self.assertIn('print("Gedhe")', code)

    def test_while_generation(self):
        """selagi harus dadi while"""
        source = '''
        x = 0
        selagi (x < 3) {
            ngomong(x)
            x = x + 1
        }
        '''
        code = self._generate(source)
        self.assertIn('while', code)

    def test_for_generation(self):
        """kanggo ... nang harus dadi for ... in"""
        source = '''
        kanggo (i nang rentang(5)) {
            ngomong(i)
        }
        '''
        code = self._generate(source)
        self.assertIn('for i in range(5):', code)

    def test_constant_folding_in_codegen(self):
        """10 * 5 + 2 harus langsung dadi 52"""
        code = self._generate('x = 10 * 5 + 2')
        self.assertIn('x = 52', code)

    def test_builtin_translation(self):
        """Built-in Jaseng harus ditranslasi ke Python"""
        code = self._generate('x = dawane("test")')
        self.assertIn('len("test")', code)

if __name__ == '__main__':
    unittest.main()
