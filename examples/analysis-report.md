# Relatório de análise - SQL Injection no login

Exemplo de análise do arquivo `examples/vulnerable-app/app.py`, no formato que a skill `vulnerability-analysis` produz. Serve como referência de saída e como evidência do caminho da análise.

## Resumo

O formulário de login monta a consulta SQL concatenando o que a pessoa digita. Isso permite SQL Injection (CWE-89): um atacante consegue entrar sem conhecer a senha e, dependendo do banco, ler ou alterar outros dados.

## Contexto considerado

- **Alvo:** aplicação de login em Python (biblioteca padrão + SQLite em memória), arquivo `examples/vulnerable-app/app.py`.
- **Onde roda:** servidor de laboratório em `127.0.0.1:8000`, na máquina do próprio estudante.
- **Quem alcança:** apenas o próprio estudante, em ambiente isolado. Não está exposto na internet.
- **Dados protegidos:** credenciais de usuários. Em um sistema real, haveria dados de clientes por trás da autenticação.
- **Premissa:** ambiente autorizado e de estudo. O risco aumenta muito se este código for para produção ou para uma máquina exposta.

## Vulnerabilidade

- **Tipo:** SQL Injection.
- **CWE:** CWE-89 (Improper Neutralization of Special Elements used in an SQL Command).
- **OWASP:** A03:2021 - Injection.
- **Causa:** a consulta é montada por concatenação de `username` e `password` na string SQL, em vez de usar parâmetros.

## Como a falha é explorada (conceitual)

O atacante envia, no campo de usuário, um valor que fecha a string SQL e adiciona um trecho que comenta o resto da consulta (por exemplo, começando a entrada com `admin' -- `). A consulta deixa de verificar a senha e devolve o usuário `admin`, mesmo sem a senha correta. Em bancos reais, variações permitem extrair outras tabelas, o que agrava o impacto. O ponto central: a entrada do usuário vira **código** SQL em vez de **dado**.

## MITRE ATT&CK

- **T1190 - Exploit Public-Facing Application:** aplicação web que recebe entrada não confiável e a interpreta como código. No laboratório é local, mas o mesmo padrão vale para apps expostas.
- **T1078 - Valid Accounts:** ao bypassar o login, o atacante passa a agir como um usuário válido.

## Avaliação de risco

- **Impacto: alto.** Compromete a confidencialidade e a integridade (acesso indevido e possível alteração de dados). Em produção, exporia dados de usuários.
- **Probabilidade: alta no cenário exposto, baixa no laboratório.** A exploração é simples e clássica, mas, no contexto atual (localhost, autorizado), não há atacante real alcançando o app.
- **Severidade: alta no contexto de produção; baixa no laboratório.** Estimativa qualitativa: CVSS próximo de 9.8 se exposto na internet sem autenticação prévia (vetor `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`), caindo bastante com o app restrito a `localhost`. Premissa: app público e sem controles compensatórios.

## Correção recomendada

### Imediata

Trocar a consulta concatenada por **consulta parametrizada**, separando código de dados. É a mudança feita em `examples/fixed-app/app.py`:

```python
sql = "SELECT id, username FROM users WHERE username = ? AND password = ?"
row = DB.execute(sql, (username, password)).fetchone()
```

### Causa raiz

Adotar um padrão único de acesso a dados que use parâmetros em todas as consultas, revisar o código em busca de outras concatenações e incluir essa checagem no processo de revisão (linters e testes de segurança).

### Defesa em profundidade

- Validação de entrada do lado do servidor (sem confiar só nela).
- Menor privilégio no usuário do banco: o app não precisa de permissão para apagar tabelas.
- Armazenar **hash** de senha (argon2 ou bcrypt) em vez de texto puro, e comparar o hash.
- Rate limiting e logs de tentativa de login, com alertas para padrões suspeitos.
- WAF como camada extra, nunca como única defesa.

## Validação

- Repetir o teste com `admin' -- ` no app corrigido: o login deve **falhar**.
- Confirmar no código que não há mais concatenação de entrada na consulta.
- Revisar o diff da mudança e, se possível, rodar um scanner de análise estática para confirmar que o padrão inseguro não voltou.

## Próximos passos

- Praticar o mesmo raciocínio em outras falhas: XSS (CWE-79), controle de acesso quebrado e segredos no código.
- Levar a análise para o fluxo de desenvolvimento: revisar cada alteração antes da produção (DevSecOps).
- Aprofundar em OWASP Top 10 e MITRE ATT&CK para ampliar o repertório de classificação e mapeamento.
