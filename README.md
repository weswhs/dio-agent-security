# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas de segurança como um especialista em AppSec e orienta a correção | "Revise esse login e me diga o risco" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 🛡️ Especialização em Cibersegurança (AppSec)

Esta é a evolução feita neste repositório: além de mentor de estudos, o DIO Agent passa a conduzir uma **análise de vulnerabilidades como um profissional de segurança de aplicações**. Nenhum modelo foi treinado. O agente aprende pelo que está escrito nos arquivos.

### Por que essa especialização

Quem está aprendendo segurança precisa de mais do que "essa linha está errada". Precisa entender **o contexto**, **o risco** e **como corrigir**. O agente foi ajustado para, em vez de responder de imediato:

1. **perguntar o contexto antes de agir** (alvo, autorização, exposição, stack, dados protegidos);
2. **identificar e classificar** a falha com CWE e OWASP;
3. **explicar a exploração** em nível conceitual (para entender e defender);
4. **mapear a técnica** com MITRE ATT&CK;
5. **avaliar impacto, probabilidade e severidade** sempre no mesmo formato;
6. **orientar a correção em camadas** (imediata, causa raiz e defesa em profundidade);
7. **validar** que a falha foi mitigada.

O foco é sempre defensivo e ético: só código, sistemas e servidores do próprio estudante ou com autorização explícita, em laboratório isolado.

### Arquivos criados ou alterados

| Arquivo | O que faz |
|---------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | O roteiro que o agente segue na análise (novo). |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Explica a skill para pessoas (novo). |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Fundamentos: vulnerabilidade, ameaça, risco, tríade CIA e boas práticas (novo). |
| [`agent/persona.md`](agent/persona.md) | Ganhou o trecho "Especialização em segurança (AppSec)" (alterado). |
| [`AGENTS.md`](AGENTS.md) | Registra a skill na tabela e o conhecimento na base (alterado). |
| [`examples/`](examples/) | Apps de laboratório vulnerável e corrigido, teste guiado, relatório de exemplo e diálogo ilustrativo (novo). |

### A melhoria escolhida

Entre as ideias de evolução, a escolhida foi **fazer a análise sair sempre no mesmo formato**, com **impacto, probabilidade e severidade**, mais CWE, OWASP e MITRE ATT&CK. Assim o estudante compara casos, percebe o que muda o risco e monta um histórico de auditoria. O formato fixo está em `SKILL.md` e um exemplo real de saída está em [`examples/analysis-report.md`](examples/analysis-report.md).

### Como rodar no harness

O agente roda em qualquer harness compatível com `AGENTS.md` (veja o Passo 1 acima). O ponto de atenção: **abra o harness em um terminal na pasta deste projeto**, a que tem o `AGENTS.md`. Aberto em outro lugar, ele não encontra os seus arquivos.

Depois, peça naturalmente. Exemplos de prompt:

```
Você é um especialista em AppSec. Analise o arquivo
examples/vulnerable-app/app.py, explique a exploração, cite a técnica do
MITRE ATT&CK, avalie impacto, probabilidade e severidade e reescreva o código.
```

```
Descreva um cenário: um servidor Ubuntu de laboratório exposto na internet.
Antes de sugerir qualquer comando, me pergunte o contexto que faltar.
```

### Evidências e teste guiado

O passo a passo para rodar os dois apps (vulnerável e corrigido) e ver a diferença está em [`examples/README.md`](examples/README.md). Ele cobre o login normal, a falha no app vulnerável, a correção no app parametrizado e o que observar na resposta do agente. O relatório em [`examples/analysis-report.md`](examples/analysis-report.md) mostra a análise no formato fixo que a skill produz.

O arquivo [`examples/agent-dialogue.md`](examples/agent-dialogue.md) traz um **exemplo de conversa** que ilustra o comportamento esperado: o agente pergunta o contexto antes de agir, classifica a falha e apresenta impacto, probabilidade e severidade.

**Evidências desta sessão** (exportadas em imagem a partir da análise e dos testes locais):

1. Análise do `app.py`: CWE/OWASP, MITRE ATT&CK e a tabela de impacto, probabilidade e severidade.
2. Perguntas de contexto que o agente faz antes de qualquer comando.
3. Varredura antes e depois: o bypass funciona no app vulnerável e é negado no corrigido.

![Análise do app.py](examples/evidence/01-analise-app-py.png)

![Perguntas de contexto do agente](examples/evidence/02-perguntas-contexto.png)

![Antes e depois dos testes locais](examples/evidence/03-varredura-antes-depois.png)

**Antes e depois (resumo dos testes em `localhost`):**

| Caso | Vulnerável (`:8000`) | Corrigido (`:8001`) |
|------|----------------------|---------------------|
| Login válido | Entra | Entra |
| Senha errada | Negado | Negado |
| Tentativa de injection | **Entra (falha)** | **Negado (mitigado)** |

> As imagens são a exportação da sessão real deste laboratório (conteúdo do agente e resultados dos testes locais). Se quiser a captura da interface do harness, substitua os arquivos em [`examples/evidence/`](examples/evidence/README.md) mantendo os nomes.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO e sobre segurança
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── examples/                Laboratório: apps vulnerável e corrigido, teste guiado
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
