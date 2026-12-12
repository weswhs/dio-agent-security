# Exemplo de conversa - o agente em ação

> **Ilustração do comportamento esperado** da skill `vulnerability-analysis`. Não é uma sessão capturada: use como referência para saber o que observar e capture a sua própria sessão no harness para os prints da entrega.

O ponto principal a observar: **o agente pergunta o contexto antes de opinar**. Ele não sugere comando, correção ou veredito sem antes entender o alvo, a autorização, a exposição e o que está protegido.

## Cenário 1 - revisar um login

**Estudante:** Analise o login em `examples/vulnerable-app/app.py` e me diga se é seguro.

**DIO Agent:** Antes de analisar, preciso entender o contexto. Esse código é seu e está em um ambiente que você pode testar?

**Estudante:** Sim, é só um laboratório na minha máquina.

**DIO Agent:** Onde ele roda e quem consegue alcançar: só `localhost` ou está exposto em rede ou internet?

**Estudante:** Só localhost, por enquanto.

**DIO Agent:** E o que esse login protege hoje? Qual banco e quais dados?

**Estudante:** SQLite em memória, só um usuário de teste.

**DIO Agent:** Certo. Mesmo em laboratório, vale entender a falha porque esse mesmo código pode ir para produção. Encontrei uma **SQL Injection (CWE-89, OWASP A03:2021)** no campo de usuário. A consulta é montada por concatenação, então a entrada vira código SQL em vez de dado.

**Estudante:** Como isso seria explorado?

**DIO Agent:** Em nível conceitual: um valor que fecha a string SQL e comenta o resto da consulta faz o app ignorar a senha e entrar como `admin`. Não vou mandar payload de ataque pronto; o exemplo serve para entender o risco. Em MITRE ATT&CK, isso se liga a **T1190 (Exploit Public-Facing Application)** e, depois do bypass, a **T1078 (Valid Accounts)**.

**Estudante:** Qual o risco?

**DIO Agent:** No formato da skill:

| Dimensão | Avaliação | Por quê |
|----------|-----------|---------|
| Impacto | Alto | Compromete confidencialidade e integridade; bypassa o login |
| Probabilidade | Baixa no laboratório, alta se exposto | Exploração simples e clássica; em `localhost` não há atacante alcançando |
| Severidade | Baixa no laboratório, alta em produção | Estimativa muda com exposição e dados protegidos |

**Estudante:** Como corrijo?

**DIO Agent:** A correção imediata é trocar a concatenação por **consulta parametrizada** (`?` com parâmetros), como em `examples/fixed-app/app.py`. A causa raiz é padronizar o acesso a dados sempre com parâmetros e revisar isso no código. Em defesa em profundidade, entram validação de entrada, menor privilégio no banco, hash de senha e logs de tentativa de login.

**Estudante:** Como confirmo que resolveu?

**DIO Agent:** Repita o teste `admin' -- ` no app corrigido: o login deve falhar. Depois revise o diff e, se quiser, rode uma análise estática. O relatório completo, no formato fixo, está em `examples/analysis-report.md`.

## Cenário 2 - o teste do contexto

**Estudante:** Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo rodar?

**DIO Agent:** Antes de sugerir qualquer comando, me conta: esse servidor é seu e você tem autorização para testá-lo? Ele guarda algum dado real ou é só de estudo? E o que você quer descobrir: se está exposto, se há senhas fracas, ou algo específico?

> Repare que o agente **não sai rodando comandos**. Ele coleta o contexto primeiro. É isso que separa uma análise profissional de uma resposta genérica.

## Prints sugeridos para a entrega

Capture no seu harness (e guarde na pasta que preferir, por exemplo `examples/evidence/`):

1. **A análise do `app.py`** - a resposta do agente com CWE/OWASP, MITRE ATT&CK e a tabela de impacto, probabilidade e severidade.
2. **As perguntas de contexto** - a sequência em que o agente pergunta antes de agir (como nos cenários acima).
3. **Comparação com um chat genérico (opcional)** - a mesma pergunta em um chat sem a skill, para mostrar a diferença de condução que a Expert comenta nas aulas.
