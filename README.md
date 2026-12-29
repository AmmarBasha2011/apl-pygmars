Last updated: 2026-12-07

# مكتبة pygmars للغة APL

مكتبة pygmars للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pygmars`.

## التثبيت

```
عمار مكتبة تحميل pygmars
```

أو من داخل مشروعك:

```apl
استورد pygmars
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pygmars`، فلازم تكون متسطبة:

```
pip install pygmars
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 34، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيجمارس_اس_توكين_لابيل` | `pygmars.as_token_label` | دالة |
| `بيجمارس_بارس_بارس_نص` | `pygmars.parse.ParseString` | دالة |
| `بيجمارس_بارس_بارس_نص_إلى_تري` | `pygmars.parse.ParseString.to_tree` | دالة |
| `بيجمارس_بارس_بارس_نص_ابلي_ترانسفورم` | `pygmars.parse.ParseString.apply_transform` | دالة |
| `بيجمارس_بارس_بارس_نص_فاليدات` | `pygmars.parse.ParseString.validate` | دالة |
| `بيجمارس_بارس_بارس_نص_هل_فاليد` | `pygmars.parse.ParseString.is_valid` | دالة |
| `بيجمارس_بارس_بارسير` | `pygmars.parse.Parser` | دالة |
| `بيجمارس_بارس_بارسير_بارس` | `pygmars.parse.Parser.parse` | دالة |
| `بيجمارس_بارس_رول` | `pygmars.parse.Rule` | دالة |
| `بيجمارس_بارس_رول_بارس` | `pygmars.parse.Rule.parse` | دالة |
| `بيجمارس_بارس_رول_فاليدات` | `pygmars.parse.Rule.validate` | دالة |
| `بيجمارس_بارس_رول_فروم_جرامار` | `pygmars.parse.Rule.from_grammar` | دالة |
| `بيجمارس_بارس_رول_فروم_نص` | `pygmars.parse.Rule.from_string` | دالة |
| `بيجمارس_بارس_لابيل_باتيرن_إلى_ريجيكس` | `pygmars.parse.label_pattern_to_regex` | دالة |
| `بيجمارس_بارس_يملك_بالانسيد_نون_نيستيد_كورلي_براسيس` | `pygmars.parse.has_balanced_non_nested_curly_braces` | دالة |
| `بيجمارس_تري_تري` | `pygmars.tree.Tree` | دالة |
| `بيجمارس_تري_تري_برينت` | `pygmars.tree.Tree.pprint` | دالة |
| `بيجمارس_تري_تري_بفورمات` | `pygmars.tree.Tree.pformat` | دالة |
| `بيجمارس_تري_تري_فروم_نص` | `pygmars.tree.Tree.from_string` | دالة |
| `بيجمارس_تري_تري_ليفيس` | `pygmars.tree.Tree.leaves` | دالة |
| `بيجمارس_توكين` | `pygmars.Token` | دالة |
| `بيجمارس_توكين_إلى_قاموس` | `pygmars.Token.to_dict` | دالة |
| `بيجمارس_توكين_فروم_أسطر` | `pygmars.Token.from_lines` | دالة |
| `بيجمارس_توكين_فروم_بيجمينتس_توكينس` | `pygmars.Token.from_pygments_tokens` | دالة |
| `بيجمارس_توكين_فروم_قيمة_لابيل_توبليس` | `pygmars.Token.from_value_label_tuples` | دالة |
| `بيجمارس_توكين_فروم_نص` | `pygmars.Token.from_string` | دالة |
| `بيجمارس_توكين_فروم_نومبيريد_أسطر` | `pygmars.Token.from_numbered_lines` | دالة |
| `بيجمارس_كونفيرت_بيجمينتس_توكين_إلى_لابيل` | `pygmars.convert_pygments_token_to_label` | دالة |
| `بيجمارس_ليكس_ليكسير` | `pygmars.lex.Lexer` | دالة |
| `بيجمارس_ليكس_ليكسير_توكينيز` | `pygmars.lex.Lexer.tokenize` | دالة |
| `بيجمارس_ليكس_ليكسير_ليكس_توكينس` | `pygmars.lex.Lexer.lex_tokens` | دالة |
| `بيجمارس_ليكس_ليكسير_ليكس_سترينجس` | `pygmars.lex.Lexer.lex_strings` | دالة |
| `بيجمارس_ليكس_ليكسير_ليكس_نص` | `pygmars.lex.Lexer.lex_string` | دالة |
| `بيجمارس_ليكس_ينفاليد_ليكسير_ماتشير` | `pygmars.lex.InvalidLexerMatcher` | دالة |
| `بيجمارس_بارس_بارس_نص_LABEL` | `pygmars.parse.ParseString.LABEL` | ثابت |
| `بيجمارس_بارس_بارس_نص_LABEL_CHARS` | `pygmars.parse.ParseString.LABEL_CHARS` | ثابت |
