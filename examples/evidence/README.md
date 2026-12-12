# Evidências

**Análise do `examples/vulnerable-app/app.py`**

![Análise do app.py](01-analise-app-py.png)

**Perguntas de contexto antes de agir**

![Perguntas de contexto do agente](02-perguntas-contexto.png)

**Varredura antes e depois (localhost)**

![Antes e depois dos testes locais](03-varredura-antes-depois.png)

| Caso | Vulnerável (`:8000`) | Corrigido (`:8001`) |
|------|----------------------|---------------------|
| Login válido | Entra | Entra |
| Senha errada | Negado | Negado |
| Tentativa de injection | **Entra (falha)** | **Negado (mitigado)** |
