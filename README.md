# ShopFast — Mini SQAP (Software Quality Assurance Plan)

**Autor:** Rafael Marcelo Sousa Vale  - 2320459
**Papel:** Software Quality Assurance Architect (SQA)

---

#  Política de Quality Gate (IEEE 730 – Enforcement)

##  Regra 01 — Bloqueio por Violação de Regra de Negócio Crítica

Nenhuma alteração é promovida para produção sem validação automatizada das regras financeiras críticas (cupom, saldo e pagamento confirmado).

### Enforcement Automatizado:
- Pipeline CI/CD bloqueia merge se:
  - Cobertura de testes < 90% nos módulos críticos
  - Testes de unidade e integração falharem
- Execução obrigatória de cenários BDD (Given/When/Then)
- Pull Requests não podem ser aprovados sem evidência de teste validando regra financeira

### Justificativa:
Previne falhas de **Adequação Funcional (ISO/IEC 25010)**, eliminando risco de pedidos processados sem pagamento válido.

---

##  Regra 02 — Bloqueio por Requisito Não Testável (Shift-Left)

Requisitos ambíguos ou não mensuráveis bloqueiam o desenvolvimento até serem convertidos em critérios testáveis.

### Enforcement Automatizado:
- Checklist obrigatório no Pull Request:
  - Critérios de aceitação definidos
  - Cenários testáveis descritos
- PR automaticamente rejeitado sem critérios objetivos
- Inspeção formal baseada em técnica de Fagan antes do desenvolvimento

### Justificativa:
Requisitos ambíguos são a principal origem de defeitos em produção.

---

#  Sumário Executivo — Gestão de Risco (Matriz PxI)

## Risco Identificado:
Envio de produtos sem validação de pagamento (falha na integração entre cupom, saldo e confirmação de pagamento).

| Probabilidade | Impacto | Classificação |
|--------------|--------|-------------|
| Alta         | Crítico | Risco Extremo |

### Análise:
A falha decorreu da ausência de validação de regra de negócio no backend, permitindo que a interface confirmasse pedidos sem garantia de pagamento válido. Isso evidencia falha de processo, não de implementação.

### Mitigação via SQA:
A aplicação de inspeção de requisitos (Fagan), validação automatizada via CI/CD e Quality Gates reduz significativamente a fuga de defeitos para produção. Essa abordagem atua diretamente na redução do **Change Failure Rate (DORA)** ao eliminar defeitos nas fases iniciais (Shift-Left), reduzindo impacto financeiro e operacional.

---

#  Código — Regra de Negócio (Clean Code)

Local: `/src/payment_service.py`

### Princípios aplicados:
- Separação de responsabilidades
- Regra de negócio isolada
- Baixo acoplamento
- Alta testabilidade
- Ausência de dependências externas (UI/API)

---

#  Pipeline de Qualidade (CI/CD)

Local: `.github/workflows/ci.yml`

### Gates implementados:
- Execução automática de testes
- Validação de cobertura mínima (90%)
- Bloqueio de merge em caso de falha

---

# Conclusão Executiva

A falha da Black Friday não foi técnica, mas de ausência de governança de qualidade.

Sem SQA, o sistema validou a interface e ignorou a regra de negócio.

Com a implementação de:
- Quality Gates obrigatórios
- Inspeção baseada em ISO 25010
- Shift-Left + Fagan

O defeito seria eliminado antes de chegar à produção, reduzindo drasticamente custo e impacto (Regra de 10).

---

#  Referências

- Pressman, R. S. (2021). Engenharia de Software
- Richards, M., & Ford, N. (2020). Fundamentals of Software Architecture
- ISO/IEC 25010
- IEEE 730