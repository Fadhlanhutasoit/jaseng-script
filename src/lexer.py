import re
from typing import List
from src.token import Token, TokenType

# Himpunan keyword yang dipetakan dari REFERENSI_BAHASA.md (Jawa Serang)
KEYWORDS = {
    'Bener', 'Salah', 'Kosong',  # Boolean / Nilai Khusus
    'lan', 'utawa', 'dudu', 'nek', 'nek_maneh', 'liyane', 'kanggo', 'selagi',
    'nang', 'mandeg', 'terus_bae', 'lewat', 'gawe', 'balekaken', 'hasilaken',
    'fungsi_cilik', 'kelas', 'ingsun', 'sepuh', 'cobaken', 'kajaba', 'akhire',
    'uncalaken', 'pastiaken', 'gawa', 'saking', 'dadi', 'karo', 'bareng',
    'enteni', 'cocogaken', 'kasus', 'kabeh', 'dudu_lokal', 'busek', 'yaiku'
}

# Himpunan fungsi bawaan (built-in functions)
BUILTINS = {
    'ngomong', 'takon', 'angka', 'desimal', 'tembung', 'logika', 'kompleks',
    'daptar', 'kumpulan', 'himpunan', 'kamus', 'himpunan_baku', 'mutlak',
    'bulataken', 'pangkataken', 'bagisisa', 'jumlah', 'paleng_gedhe', 'paleng_cilik',
    'dawane', 'rentang', 'daptaraken', 'gabungaken', 'ulang', 'seteruse',
    'balekaken_urut', 'urutaken', 'kabeh_e', 'salahsiji', 'jenis', 'uji_jenis',
    'uji_turunan', 'tanda', 'bisa_dipake', 'hurup', 'urutan', 'aski', 'biner',
    'oktal', 'heksa', 'njukut_sipat', 'atur_sipat', 'ana_sipat',
    'busek_sipat', 'globale', 'lokale', 'variabele', 'arah',
    'evaluasi', 'jalanaken', 'kompilasi', 'buka', 'bait', 'susunan_bait',
    'deleng_memori', 'petaaken', 'saringaken', 'properti', 'metode_statis',
    'metode_kelas', '__gawa__', 'titik_mandeg', 'format',
    'wakia', 'acak', 'tulung', 'potong', 'objek'
}

class LexerError(Exception):
    def __init__(self, message: str, line: int, column: int):
        super().__init__(f"LexerError nang baris {line}, kolom {column}: {message}")

class Lexer:
    def __init__(self, source_code: str):
        self.source_code = source_code
        self.pos = 0
        self.line = 1
        self.column = 1
        
        # Spesifikasi Regex (berurutan, rule terpanjang didahulukan)
        self.rules = [
            ('SKIP', r'[ \t]+'),
            ('COMMENT', r'#.*'),
            ('NEWLINE', r'\n'),
            ('STRING', r'"[^"]*"|\'[^\']*\''),
            ('NUMBER', r'\d+\.\d+|\d+'),
            ('ID', r'[a-zA-Z_][a-zA-Z0-9_]*'),
            ('OPERATOR', r'==|!=|<=|>=|<|>|\+|-|\*|/|='),
            ('LBRACE', r'\{'),
            ('RBRACE', r'\}'),
            ('LPAREN', r'\('),
            ('RPAREN', r'\)'),
            ('COMMA', r','),
            ('MISMATCH', r'.')
        ]
        
        self.regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in self.rules)
        self.scanner = re.compile(self.regex)

    def tokenize(self) -> List[Token]:
        tokens = []
        for match in self.scanner.finditer(self.source_code):
            kind = match.lastgroup
            value = match.group()
            
            if kind == 'SKIP' or kind == 'COMMENT':
                self.column += len(value)
                continue
            elif kind == 'NEWLINE':
                self.line += 1
                self.column = 1
                continue
            elif kind == 'MISMATCH':
                raise LexerError(f"Karakter Ora Valid '{value}'", self.line, self.column)
            
            token_type = self._determine_token_type(kind, value)
            tokens.append(Token(token_type, value, self.line, self.column))
            self.column += len(value)
            
        tokens.append(Token(TokenType.EOF, "", self.line, self.column))
        return tokens
        
    def _determine_token_type(self, kind: str, value: str) -> TokenType:
        if kind == 'ID':
            if value in KEYWORDS:
                return TokenType.KEYWORD
            elif value in BUILTINS:
                return TokenType.BUILTIN
            else:
                return TokenType.IDENTIFIER
                
        mapping = {
            'STRING': TokenType.STRING,
            'NUMBER': TokenType.NUMBER,
            'OPERATOR': TokenType.OPERATOR,
            'LBRACE': TokenType.LBRACE,
            'RBRACE': TokenType.RBRACE,
            'LPAREN': TokenType.LPAREN,
            'RPAREN': TokenType.RPAREN,
            'COMMA': TokenType.COMMA
        }
        return mapping[kind]
