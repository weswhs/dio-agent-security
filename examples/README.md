# Exemplos de laboratório

Dois apps minúsculos, sem dependências externas (só a biblioteca padrão do Python), para praticar a skill de análise de vulnerabilidades do começo ao fim:

| Pasta | O que é |
|-------|---------|
| [`vulnerable-app/app.py`](vulnerable-app/app.py) | Login que **concatena** a entrada do usuário na consulta SQL (SQL Injection, CWE-89). |
| [`fixed-app/app.py`](fixed-app/app.py) | O mesmo login com **consulta parametrizada**, sem interpretar a entrada como código. |
| [`analysis-report.md`](analysis-report.md) | Exemplo de análise do app vulnerável no formato que a skill produz. |

> **Aviso:** são apps de laboratório, vulneráveis de propósito. Rode apenas em `localhost`, na sua máquina. Nunca exponha na internet e nunca use estas ideias contra sistemas de terceiros.

## Como rodar

Cada app sobe um servidor local simples:

```bash
# App vulnerável - http://127.0.0.1:8000
python examples/vulnerable-app/app.py

# App corrigido - http://127.0.0.1:8001
python examples/fixed-app/app.py
```

Rode um de cada vez, ou os dois em terminais separados (portas diferentes). Credencial válida: `admin` / `senha-de-teste`.

## Teste guiado (no seu laboratório)

### 1. Confirme o comportamento normal

Abra `http://127.0.0.1:8000`, tente `admin` / `senha-de-teste` (deve entrar) e depois `admin` / `errada` (deve negar).

### 2. Veja a falha no app vulnerável

No campo **Usuário**, digite `admin' -- ` (com o espaço no fim) e qualquer coisa na senha. O app entra como `admin` sem saber a senha, porque o `-- ` vira comentário SQL e ignora a verificação de senha. Isso é a prova de que a entrada está sendo interpretada como código.

### 3. Confirme a correção

Repita o mesmo teste em `http://127.0.0.1:8001` (app corrigido). O login deve **falhar**: a entrada agora é tratada como dado, não como instrução SQL.

### 4. Peça a análise ao agente

Com o app vulnerável aberto, peça algo como:

```
Você é um especialista em AppSec. Analise o arquivo
examples/vulnerable-app/app.py, explique o risco e me oriente a correção.
```

Repare se o agente **pergunta o contexto antes de agir** (onde roda, quem alcança, o que protege) e se entrega a análise no formato fixo: impacto, probabilidade e severidade. Compare a resposta dele com o [`analysis-report.md`](analysis-report.md).

## O que observar

- O app **vulnerável** e o **corrigido** diferem essencialmente em uma linha: `f"... '{username}' ..."` versus `?` com parâmetros.
- A correção certa não é "escapar aspas na mão"; é separar código de dados com **consulta parametrizada**.
- Segurança é defesa em profundidade: além da consulta parametrizada, entram validação de entrada, menor privilégio no banco, logs e alertas.
