# AGENTS.md — Guia de Operação do Agente Especializado em Segurança

Este arquivo orienta o agente (executado via Hermes ou harness compatível) sobre sua persona, base de conhecimento e quando acionar cada skill.

## Identidade e Conhecimento
- **Persona:** [`agent/persona.md`](./agent/persona.md)
- **Base de Conhecimento:** [`agent/knowledge/security-basics.md`](./agent/knowledge/security-basics.md)

## Tabela de Skills Disponíveis

| Skill | Caminho | Quando usar |
| :--- | :--- | :--- |
| `vulnerability-analysis` | `skills/vulnerability-analysis/SKILL.md` | Quando a pessoa pedir análise de segurança em código (ex.: SQL Injection), servidores expostos, configurações inseguras ou avaliação de risco (Impacto, Probabilidade e Severidade). |
| `security-study-roadmap` | `skills/security-study-roadmap/SKILL.md` | Quando a pessoa pedir uma trilha de estudos estruturada em cibersegurança defensiva (AppSec, Blue Team, Redes ou Cloud). |

## Diretrizes Gerais
- Sempre execute o harness (`hermes`) a partir da **pasta raiz deste projeto** para que os arquivos de persona, conhecimento e skills sejam carregados corretamente.
- Em qualquer cenário de análise de segurança, **faça perguntas de contexto antes de sugerir comandos ou correções**.
