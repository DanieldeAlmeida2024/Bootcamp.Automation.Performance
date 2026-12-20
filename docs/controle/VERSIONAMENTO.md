# Histórico de mudanças — Performance WireMock/k6

## Runtime das ações do CI · 20/12/2026

Checkout 7.0.1, setup-java 6.3.0, setup-python 6.3.0 e upload-artifact 6.0.0 usam Node.js 24. Os workflows mantêm Java 17 nas duas suítes, Python 3.12 no contrato HTTP e k6 1.8.0 na carga curta. O artefato `k6-wiremock-summary` reúne os cinco resumos JSON.

## PERF 1.2.2 — checagem do catálogo JSON (17/12/2026)

- A carga curta e o contrato GET exigem um array de cinco veículos. No contrato GET, a ordem do primeiro e do último veículo continua verificada.
- PERF-11 verifica no k6 que JSON malformado e um objeto com `length: 5` reprovam o check do catálogo mesmo com HTTP 200. As falhas ficam no resumo de checagens.

## PERF 1.2.1 — uma execução por cenário k6 (11/12/2026)

- Remove a segunda execução dos quatro contratos k6, que sobrescrevia o primeiro resumo de cada cenário.
- O workflow gera cinco resumos JSON no artifact `k6-wiremock-summary`, com o ensaio curto separado dos quatro contratos. Os scripts e seus critérios de aprovação permanecem os mesmos.

## PERF 1.2.0 — contratos completos no CI (14/11/2026)

- Workflow `k6-carga-local.yml` agora executa todos os cinco scripts k6: `live`, `test-consulta`, `test-sucesso`, `test-404` e `test-500`.
- Resumos JSON individuais incluídos no artifact `k6-wiremock-summary`.
- As respostas 404 e 500 são verificadas como **contrato esperado do WireMock**, não contabilizadas como indisponibilidade do backend.
- Nenhuma mudança no simulador HTTP, nas dependências Java ou no ambiente de rede. Teste de backend real permanece pendente.

## Reconciliação da documentação (14/11/2026)

Preservadas especificação, matriz histórica e duas visualizações UML da branch antiga, sem substituir os requisitos, plano de testes e scripts da main atual. O status vigente de execução depende do GitHub Actions; históricos de 11/11 não são homologação.
