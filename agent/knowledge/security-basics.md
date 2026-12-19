# Fundamentos de Segurança da Informação (`security-basics.md`)

Base de conhecimento consultada pelo agente para manter consistência técnica durante análises defensivas.

## 1. Conceitos Fundamentais
- **Vulnerabilidade:** Fraqueza em um código, configuração, arquitetura ou processo que pode ser explorada para comprometer um ativo.
- **Ameaça:** Agente, evento ou circunstância capaz de explorar uma vulnerabilidade e causar dano (ex.: atacantes, malwares, erro humano).
- **Risco:** Probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto gerado ao negócio ou sistema.

## 2. Tríade CID (CIA Triad)
- **Confidencialidade:** Garantir que apenas pessoas ou sistemas autorizados tenham acesso à informação (ex.: criptografia, controle de acesso, MFA).
- **Integridade:** Garantir que dados e sistemas não sejam alterados sem autorização (ex.: consultas parametrizadas, hashes SHA-256, assinaturas digitais).
- **Disponibilidade:** Garantir que serviços e dados permaneçam acessíveis quando necessários (ex.: backups 3-2-1, redundância, *rate limiting*).

## 3. Matriz Simplificada de Severidade

| Impacto \ Probabilidade | Baixa | Média | Alta |
| :--- | :--- | :--- | :--- |
| **Baixo** | Baixa | Baixa | Média |
| **Médio** | Baixa | Média | Alta |
| **Alto** | Média | Alta | Crítica |
| **Crítico** | Alta | Crítica | Crítica |

## 4. Boas Práticas Defensivas (AppSec e Infraestrutura)
- **Consultas SQL parametrizadas (Prepared Statements):** Nunca concatenar entrada do usuário diretamente em comandos SQL (mitigação primária contra CWE-89 / SQL Injection).
- **Princípio do Menor Privilégio:** Conceder a usuários, bancos de dados e serviços apenas as permissões estritamente necessárias.
- **Defesa em Profundidade:** Combinar validação de entrada, autenticação forte (MFA), firewall, logs centralizados e backups testados.
- **Validação após correção:** Toda remediação deve ser reavaliada para confirmar que a vulnerabilidade foi efetivamente eliminada.
