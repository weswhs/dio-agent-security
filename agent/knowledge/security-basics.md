# Fundamentos de segurança (AppSec)

Contexto de segurança que o DIO Agent usa ao analisar vulnerabilidades. Serve para alinhar o vocabulário e os critérios antes de olhar para um código, uma configuração ou um servidor.

## Vocabulário essencial

- **Ativo:** algo que tem valor e precisa ser protegido (dados de clientes, credenciais, um servidor, a reputação da empresa).
- **Ameaça:** o que pode causar dano ao ativo (um atacante, um malware, um erro humano, um desastre).
- **Vulnerabilidade:** uma fraqueza que pode ser explorada por uma ameaça (uma consulta SQL montada por concatenação, uma senha padrão, uma permissão excessiva).
- **Exploit:** a forma concreta de usar uma vulnerabilidade para obter um efeito indesejado.
- **Risco:** a combinação de probabilidade e impacto de uma ameaça explorar uma vulnerabilidade sobre um ativo.
- **Controle (ou mitigação):** a medida que reduz a probabilidade ou o impacto (validação de entrada, autenticação multifator, backups).

A relação central:

> **Risco = Probabilidade x Impacto**

Uma vulnerabilidade só vira risco quando existe ameaça e exposição. Por isso o contexto (onde o sistema roda, quem o alcança e o que ele protege) muda a avaliação.

## A tríade CIA

A segurança da informação costuma ser avaliada em três dimensões, conhecidas como tríade CIA:

- **Confidencialidade (C):** só quem tem direito acessa a informação. Exemplo de falha: dados de cartão expostos em um endpoint sem autenticação.
- **Integridade (I):** a informação não é alterada de forma indevida. Exemplo de falha: um atacante muda o valor de uma transferência.
- **Disponibilidade (A):** o serviço continua acessível para quem precisa. Exemplo de falha: um ataque de negação de serviço derruba o site.

Toda análise de impacto deve perguntar qual dessas dimensões a falha afeta e qual a gravidade da perda.

## Severidade e priorização

- **Impacto:** o tamanho do dano se a falha for explorada. Depende da sensibilidade dos dados e do quanto o serviço é crítico.
- **Probabilidade:** a chance de a falha ser explorada no contexto real. Depende da exposição, da facilidade do ataque, da necessidade de autenticação e da existência de exploit conhecido.
- **Severidade:** a síntese dos dois, usada para priorizar a correção.

Referências úteis:
- **CVSS** (Common Vulnerability Scoring System): pontua a severidade de forma padronizada, com um vetor que descreve as condições do ataque.
- **CWE** (Common Weakness Enumeration): cataloga o tipo de fraqueza (por exemplo, CWE-89 para SQL Injection).
- **OWASP Top 10:** lista as categorias de risco mais comuns em aplicações web.
- **MITRE ATT&CK:** catálogo de táticas e técnicas usadas por atacantes, útil para mapear como uma falha seria explorada.

Uma severidade é sempre uma estimativa baseada no contexto. Deixe as premissas explícitas.

## Categorias comuns de falha (visão geral)

- **Injection** (SQL, comando, LDAP): entrada não confiável interpretada como código. Mitigação principal: consultas parametrizadas e validação.
- **Broken Access Control:** o usuário acessa o que não deveria. Mitigação: verificar autorização em cada operação e negar por padrão.
- **Falhas de autenticação:** senhas fracas, sessões mal protegidas, ausência de MFA. Mitigação: hashing forte, MFA, gestão de sessão.
- **Configuração insegura:** portas abertas, credenciais padrão, debug ligado, permissões excessivas. Mitigação: endurecer a configuração (hardening) e revisar padrões.
- **Componentes vulneráveis:** bibliotecas e dependências desatualizadas. Mitigação: inventário e atualização contínua.
- **Exposição de dados sensíveis:** segredos no código, tráfego sem criptografia. Mitigação: gestão de segredos e HTTPS.
- **Falhas de logging e monitoramento:** ataques passam sem detecção. Mitigação: registrar eventos relevantes e criar alertas.

## Boas práticas de código seguro

- **Consultas parametrizadas** em vez de concatenar entrada em SQL.
- **Validar a entrada** do lado do servidor e **codificar a saída** conforme o contexto (HTML, SQL, shell).
- **Menor privilégio:** o banco e a aplicação só têm as permissões de que precisam.
- **Autenticação e autorização** verificadas em cada operação sensível, não só na tela.
- **Segredos fora do código:** variáveis de ambiente ou cofres de segredo, nunca no repositório.
- **Senhas com hashing forte** (argon2, bcrypt ou scrypt), nunca em texto puro.
- **Dependências atualizadas** e com inventário (por exemplo, SBOM).
- **Criptografia em trânsito** (HTTPS/TLS) e, quando cabível, em repouso.
- **Logs e alertas** para eventos de segurança, sem registrar dados sensíveis em claro.
- **Defesa em profundidade:** várias camadas de controle, para que uma falha não derrube tudo.
- **Padrões seguros:** o caminho mais fácil deve ser também o caminho seguro.

## Como isso se conecta com a skill

Ao analisar um caso, o agente usa estes fundamentos para:
- classificar a falha (CWE e OWASP);
- explicar a exploração em nível conceitual;
- mapear a técnica de ataque (MITRE ATT&CK);
- avaliar impacto (tríade CIA), probabilidade e severidade;
- recomendar correção em camadas (imediata, causa raiz e defesa em profundidade).

O processo completo está em `skills/vulnerability-analysis/SKILL.md`.

## Ética e escopo

Segurança ofensiva só é legítima em ambiente próprio ou com autorização explícita e por escrito. Testes devem rodar em laboratório isolado. A divulgação responsável (responsible disclosure) orienta avisar o responsável antes de tornar público um achado. Este conhecimento é para defender e corrigir, não para atacar sistemas de terceiros.
