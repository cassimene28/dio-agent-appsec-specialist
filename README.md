# Especialização de Agente em Cibersegurança Defensiva (DIO Agent / Hermes)

Este projeto demonstra como especializar um agente de IA em **AppSec e Análise de Vulnerabilidades** utilizando exclusivamente arquivos de configuração, conhecimento e skills em Markdown — sem treinar nenhum modelo.

---

## 1. Especialização Criada e Motivação

Em vez de responder de forma genérica e imediata, o agente foi especializado para atuar como um **profissional de AppSec e Segurança Defensiva**:
- **Coleta contexto antes de agir:** pergunta sobre ambiente (laboratório vs. produção), exposição à internet, criticidade dos dados e controles já existentes antes de sugerir comandos ou correções;
- **Avalia risco de forma estruturada:** classifica **Impacto**, **Probabilidade** e **Severidade Final** apoiado na Tríade CID (Confidencialidade, Integridade e Disponibilidade);
- **Orienta correção segura e validação:** referencia CWE/OWASP e MITRE ATT&CK (visão defensiva) e incentiva a reavaliação após a mitigação.

---

## 2. Arquivos Criados e Alterados

| Arquivo | Papel na Especialização |
| :--- | :--- |
| [`AGENTS.md`](./AGENTS.md) | Ponto de entrada do agente, referenciando persona, conhecimento e a tabela de skills disponíveis. |
| [`agent/persona.md`](./agent/persona.md) | Define a identidade de especialista em AppSec/Defesa e a regra de perguntar contexto antes de agir. |
| [`agent/knowledge/security-basics.md`](./agent/knowledge/security-basics.md) | Base de conhecimento com vulnerabilidade, ameaça, risco, Tríade CID, matriz de severidade e boas práticas defensivas. |
| [`skills/vulnerability-analysis/SKILL.md`](./skills/vulnerability-analysis/SKILL.md) | Roteiro defensivo obrigatório para análise de vulnerabilidades com saída padronizada. |
| [`skills/vulnerability-analysis/README.md`](./skills/vulnerability-analysis/README.md) | Documentação humana da skill `vulnerability-analysis` com exemplos de uso. |
| [`skills/security-study-roadmap/SKILL.md`](./skills/security-study-roadmap/SKILL.md) | **(Melhoria)** Skill complementar para montar trilhas de estudo de 4 semanas em cibersegurança. |
| [`skills/security-study-roadmap/README.md`](./skills/security-study-roadmap/README.md) | Documentação humana da skill `security-study-roadmap`. |
| [`examples/app_seguro.py`](./examples/app_seguro.py) | Exemplo educacional em Python demonstrando consulta SQL parametrizada (mitigação de SQL Injection / CWE-89) e hash seguro de senha. |

---

## 3. Melhorias Escolhidas

A partir da estrutura base das aulas, foram aplicadas **duas evoluções**:
1. **Relatório padronizado de risco:** a skill `vulnerability-analysis` exige que toda análise saia sempre no mesmo formato (tabela de Impacto, Probabilidade e Severidade Final + Plano de Correção em 3 etapas), permitindo comparar diferentes casos com clareza.
2. **Nova skill `security-study-roadmap`:** adicionada à pasta `skills/` e registrada na tabela do [`AGENTS.md`](./AGENTS.md) para gerar trilhas práticas de estudo em cibersegurança voltadas a portfólio no GitHub.

---

## 4. Como Rodar o Agente no Hermes

1. Instale o **Hermes** seguindo a documentação oficial do projeto base.
2. Clone este repositório e **abra o terminal exatamente na pasta raiz do projeto** *(se aberto em outro diretório, o Hermes não encontrará `AGENTS.md`, `agent/` e `skills/`)*:

```bash
git clone https://github.com/cassimene28/dio-agent-appsec-specialist.git
cd dio-agent-appsec-specialist
hermes
```

3. Teste o comportamento especializado descrevendo um cenário de laboratório, por exemplo:
   - *"Tenho um servidor Ubuntu de laboratório exposto na internet. Como devo avaliar os riscos e protegê-lo?"*
   - *"Revise o arquivo `examples/app_seguro.py` e valide se a mitigação contra SQL Injection está adequada."*
   - *"Monte uma trilha de estudos de 4 semanas para iniciar em AppSec."*

---

## 5. Estrutura do Repositório

```text
Projeto-agente-seguranca/
├── AGENTS.md
├── README.md
├── .gitignore
├── agent/
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
├── examples/
│   └── app_seguro.py
└── skills/
    ├── vulnerability-analysis/
    │   ├── SKILL.md
    │   └── README.md
    └── security-study-roadmap/
        ├── SKILL.md
        └── README.md
```

---

> **Nota sobre a organização:** A estruturação deste repositório, a escrita dos arquivos de especialização defensiva e o exemplo seguro em Python foram elaborados com o apoio do assistente de IA **Antigravity**.
