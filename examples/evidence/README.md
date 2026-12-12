# Evidências (prints)

Pasta para guardar as capturas de tela que comprovam o comportamento do agente no harness. São a evidência que mais pesa na entrega.

> Capture sempre a sua **sessão real** no harness. Rode o harness com o terminal aberto na pasta do projeto (a que tem o `AGENTS.md`) para o agente encontrar os seus arquivos.

## Arquivos esperados

Use estes nomes para manter a ordem e facilitar a leitura:

| Arquivo | O que deve mostrar | Obrigatório |
|---------|--------------------|-------------|
| `01-analise-app-py.png` | A análise do `examples/vulnerable-app/app.py`: a falha com CWE/OWASP, a técnica do MITRE ATT&CK e a tabela de impacto, probabilidade e severidade. | Sim |
| `02-perguntas-contexto.png` | A sequência em que o agente **pergunta o contexto antes de agir** (alvo, autorização, exposição, dados protegidos). | Sim |
| `03-varredura-antes-depois.png` | O resultado dos testes locais: o bypass funciona no app vulnerável e é negado no corrigido. | Sim |
| `04-comparacao-chat-generico.png` | A mesma pergunta em um chat sem a skill, para comparar a condução, como a Expert faz nas aulas. | Opcional |

As três primeiras já estão nesta pasta, exportadas da sessão real deste laboratório. Substitua por capturas da interface do harness se preferir, mantendo os nomes.

Veja em [`../agent-dialogue.md`](../agent-dialogue.md) um exemplo do que observar e capturar em cada caso.

## Como adicionar

1. Salve as imagens nesta pasta com os nomes da tabela.
2. Registre no Git:

   ```bash
   git add examples/evidence
   git commit -m "Adiciona prints de evidencia da analise"
   git push
   ```

3. (Opcional) Exiba os prints no `README.md` principal, logo após o checklist de prints:

   ```markdown
   ![Análise do app.py](examples/evidence/01-analise-app-py.png)
   ![Perguntas de contexto](examples/evidence/02-perguntas-contexto.png)
   ![Antes e depois dos testes](examples/evidence/03-varredura-antes-depois.png)
   ![Comparação com chat genérico](examples/evidence/04-comparacao-chat-generico.png)
   ```

## Cuidados

- Não mostre dados sensíveis, credenciais, tokens ou informações pessoais na captura.
- Use apenas o laboratório local deste repositório; nunca sistemas de terceiros.
- Prefira prints legíveis: aumente a fonte do terminal se precisar.
