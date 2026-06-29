# Tabel Simbol & Grammar JasengScript

Dokumen ini mendefinisikan **Tabel Simbol** dan **Context-Free Grammar (CFG)** yang menjadi fondasi seluruh pipeline kompilasi JasengScript.

---

## 1. Tabel Simbol (Symbol Table)

Tabel simbol menyimpan informasi tentang setiap entitas yang dikenali oleh kompilator.

### Kategori Token

| Kategori Token | Simbol / Pola | Contoh |
|----------------|---------------|--------|
| `NUMBER` | `\d+\.?\d*` | `42`, `3.14` |
| `STRING` | `"..."` atau `'...'` | `"Halo Jaseng"` |
| `IDENTIFIER` | `[a-zA-Z_][a-zA-Z0-9_]*` | `x`, `jumlah_data` |
| `KEYWORD` | Kata kunci bahasa | `nek`, `gawe`, `selagi` |
| `BUILTIN` | Fungsi bawaan | `ngomong`, `takon`, `dawane` |
| `OPERATOR` | Simbol operator | `+`, `-`, `*`, `/`, `=`, `==`, `!=`, `<`, `>`, `<=`, `>=` |
| `LBRACE` | `{` | Buka blok |
| `RBRACE` | `}` | Tutup blok |
| `LPAREN` | `(` | Buka kurung |
| `RPAREN` | `)` | Tutup kurung |
| `COMMA` | `,` | Pemisah |
| `EOF` | End of File | Akhir input |

### Tabel Simbol Runtime (Scope-based)

| Properti | Deskripsi |
|----------|-----------|
| `name` | Nama identifier (variabel/fungsi/kelas) |
| `type` | Jenis: `variable`, `function`, `class`, `parameter`, `builtin`, `module` |
| `scope` | Level scope (0 = global, 1+ = nested) |

Contoh isi tabel simbol saat runtime:

```text
Scope 0 (Global):
  ngomong   → builtin
  dawane    → builtin
  tambah    → function
  x         → variable

Scope 1 (Function: tambah):
  a         → parameter
  b         → parameter
  hasil     → variable
```

---

## 2. Context-Free Grammar (CFG)

Grammar ini mendefinisikan sintaksis JasengScript menggunakan notasi BNF (*Backus-Naur Form*).

### Program
```bnf
<program>         ::= <statement>*

<statement>       ::= <assignment_stmt>
                    | <if_stmt>
                    | <while_stmt>
                    | <for_stmt>
                    | <function_def>
                    | <class_def>
                    | <try_stmt>
                    | <import_stmt>
                    | <from_import_stmt>
                    | <with_stmt>
                    | <async_stmt>
                    | <match_stmt>
                    | <return_stmt>
                    | <simple_ctrl_stmt>
                    | <unary_ctrl_stmt>
                    | <expression_stmt>
```

### Assignment
```bnf
<assignment_stmt> ::= IDENTIFIER "=" <expression>
```

### Percabangan (If Statement)
```bnf
<if_stmt>         ::= "nek" "(" <expression> ")" <block>
                      ("nek_maneh" "(" <expression> ")" <block>)*
                      ("liyane" <block>)?
```

### Perulangan (Loop)
```bnf
<while_stmt>      ::= "selagi" "(" <expression> ")" <block>

<for_stmt>        ::= "kanggo" "(" IDENTIFIER "nang" <expression> ")" <block>
```

### Fungsi
```bnf
<function_def>    ::= "gawe" IDENTIFIER "(" <params>? ")" <block>

<params>          ::= IDENTIFIER ("," IDENTIFIER)*

<return_stmt>     ::= "balekaken" <expression>?
```

### Kelas (Class)
```bnf
<class_def>       ::= "kelas" IDENTIFIER ("(" IDENTIFIER ")")? <block>
```

### Exception Handling
```bnf
<try_stmt>        ::= "cobaken" <block>
                      ("kajaba" (IDENTIFIER ("dadi" IDENTIFIER)?)? <block>)*
                      ("akhire" <block>)?
```

### Import
```bnf
<import_stmt>     ::= "gawa" IDENTIFIER ("dadi" IDENTIFIER)?

<from_import_stmt>::= "saking" IDENTIFIER "gawa" IDENTIFIER
```

### Context Manager
```bnf
<with_stmt>       ::= "karo" <expression> ("dadi" IDENTIFIER)? <block>
```

### Async
```bnf
<async_stmt>      ::= "bareng" (<function_def> | <for_stmt> | <with_stmt>)
```

### Pattern Matching
```bnf
<match_stmt>      ::= "cocogaken" <expression> "{" ("kasus" <expression> <block>)* "}"
```

### Kontrol Alur Sederhana
```bnf
<simple_ctrl_stmt>::= "mandeg" | "terus_bae" | "lewat"

<unary_ctrl_stmt> ::= ("uncalaken" | "pastiaken" | "busek" | "kabeh" | "dudu_lokal" | "hasilaken") <expression>
```

### Blok Kode
```bnf
<block>           ::= "{" <statement>* "}"
```

### Ekspresi (Expression) — Operator Precedence
```bnf
<expression>      ::= <logical>

<logical>         ::= <equality> (("lan" | "utawa") <equality>)*

<equality>        ::= <comparison> (("==" | "!=" | "yaiku") <comparison>)*

<comparison>      ::= <term> (("<" | "<=" | ">" | ">=") <term>)*

<term>            ::= <factor> (("+" | "-") <factor>)*

<factor>          ::= <unary> (("*" | "/") <unary>)*

<unary>           ::= ("dudu" | "-" | "+") <unary>
                    | "enteni" <unary>
                    | "fungsi_cilik" <params> "{" <expression> "}"
                    | <primary>

<primary>         ::= NUMBER
                    | STRING
                    | IDENTIFIER ("(" <arguments>? ")")?
                    | BUILTIN ("(" <arguments>? ")")?
                    | "Bener" | "Salah" | "Kosong"
                    | "ingsun" | "sepuh"
                    | "(" <expression> ")"

<arguments>       ::= <expression> ("," <expression>)*
```

### Pemanggilan Fungsi
```bnf
<function_call>   ::= (IDENTIFIER | BUILTIN) "(" <arguments>? ")"
```

---

## 3. Diagram Alur Operator Precedence

```text
Prioritas Tertinggi ↑
  ├── primary      : angka, string, identifier, literal
  ├── unary        : -x, +x, dudu x
  ├── factor       : *, /
  ├── term         : +, -
  ├── comparison   : <, <=, >, >=
  ├── equality     : ==, !=, yaiku
  └── logical      : lan, utawa
Prioritas Terendah ↓
```
