# Limitações

- Conteúdo experimental, privado e sintético, sem serviço de calibração real.
- Namespace example.org reservado para exemplo; não é PID registrado nem namespace oficial.
- A implementação Python verifica regras locais específicas e não é sistema geral de unidades.
- A execução R02 de RDF, OWL-RL, SHACL, Meta-SHACL e SPARQL para esta candidata é registrada no relatório externo vinculado ao hash final do ZIP; isso cobre somente os casos sintéticos listados.
- Os ensaios exercitam o grafo positivo, nove casos negativos isolados, Meta-SHACL e a consulta SPARQL de demonstração. Eles não constituem prova geral de consistência nem cobrem todo comportamento possível.
- Os cálculos numéricos são implementações Python testadas com oráculos independentes; não são inferidos por OWL-RL ou SHACL.
- As conversões de densidade exigem definição da variável de integração e conservam uma integral definida. Dimensão isolada não define equivalência de grandezas.
- A relação A/W para V/W exige transimpedância e incertezas independentes; a expressão não modela correlações.
- Haze é uma razão operacional sintética. Geometria, abertura e convenção precisam ser especificadas para qualquer aplicação real.
- TRE é definido aqui como erro relativo percentual entre duas transmitâncias de exemplo.
- Os exemplos de ponto, faixa, tolerância e largura de banda não representam serviços ou entradas reais da KCDB.
- A demonstração colorimétrica exige observador e iluminante identificados, mas usa identificadores sintéticos.
- A consulta SPARQL recupera apenas nós com quantityKind, value, unit e provenance. As fixtures haze e dispersion não têm ex:value e ficam fora da tabela retornada.
- A execução R02 utilizou versões fixadas no lock dentro de um ambiente local; o cache não forneceu hashes de arquivos wheel. As versões foram confirmadas, mas a origem binária histórica não foi reconstruída.
- Não há alegação de conformidade CIE, SIDF, CCPR, BIPM, KCDB, ISO/IEC 17025 ou de rastreabilidade metrológica.
- O titular determinou a manutenção de Apache-2.0 para o escopo original e sintético desta linha de candidatas. A aceitação do hash exato, a revisão independente e o gate externo PUB-005 permanecem decisões separadas; dependências de terceiros não são incorporadas.
