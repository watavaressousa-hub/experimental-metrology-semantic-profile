## 0.1.0-draft.7, 2026-12-26, proposta privada

- Corrigida a quebra de linha causada por retorno de carro em `THIRD_PARTY_NOTICES.md`, restaurando a referência íntegra a `requirements-lock.txt`.
- Mantidos os demais conteúdos da draft.6; atualizadas as referências de versão em CFF, SBOM, README e declaração de autoria.
- Verificação integral e hash da candidata registrados externamente no pacote de evidências R02.

# Changelog

## 0.1.0-draft.6, 2026-12-26, proposta privada

- Harmonizados CITATION.cff, SBOM, avisos e documentação com a determinação vigente de manter Apache-2.0 para o escopo original e sintético.
- Separadas a decisão sobre a licença, a aceitação do hash exato, a revisão independente e a autorização de publicação.
- Atualizados os vínculos do SBOM para os oito componentes referenciados; nenhum pacote de terceiro foi incorporado.
- Corrigida a suíte estática para testar a licença determinada e a condição de aceite do hash ainda pendente.
- Os arquivos técnicos RDF, OWL, SHACL, fixtures, consulta e cálculos foram preservados a partir da draft.5.
- A validação desta candidata e seu SHA-256 são registrados fora do ZIP no dossiê privado E01-E14.

## 0.1.0-draft.5, 2026-12-26, proposta privada

- Corrigida a referência de D-014 para D-015 nos registros da draft.4; a Lista Mestra registra D-015 e a ausência de D-014.
- Atualizados README PT/EN, COPYRIGHT, NOTICE, TERMS_OF_ACCESS e THIRD_PARTY_NOTICES para distinguir a decisão D-015 sobre draft.4 da proposta de sucessora draft.5.
- Removido date-released e o campo license do CITATION.cff enquanto o novo hash aguarda ratificação; o texto Apache-2.0 permanece como proposta privada.
- Atualizado o SBOM e a descrição de validação para separar evidências R03 da draft.4 dos ensaios documentais da draft.5.
- Nenhuma alteração no código de produção, ontologia, shapes, fixtures, consulta ou cálculo.
- A proposta não foi ratificada nem publicada; o titular decidirá sobre o novo hash e o escopo da licença.


## 0.1.0-draft.4, 2026-12-24

- Aplicada Apache License 2.0 ao conteúdo autoral e sintético deste pacote, após declaração do titular de inexistência de direitos institucionais no escopo.
- Atualizados licença, autoria, termos de acesso, README PT/EN, CITATION.cff, SBOM e testes estáticos; dependências mantêm licenças próprias.
- Preservada D-013 como histórico; D-015 registra a escolha de Apache-2.0 para o hash exato da draft.4.
- Nenhum repositório, release ou publicação pública foi criado; a publicação externa continua sujeita a autorização específica.
- Candidata derivada da draft.3; resultados e decisão de gate devem referenciar o SHA-256 novo.


## 0.1.0-draft.3, 2026-12-24

- Corrigido o literal da constraint de responsividade em Turtle; parsing RDFLib confirmou o defeito da draft.2.
- Acrescentados quantityKind aos exemplos medidos e ajustada a consulta SPARQL para recuperar medições de subclasses, sem duplicar linhas após inferência.
- Adicionadas fixtures de ganho V/W ausente, zero e negativo, cromaticidade inválida e negativos SHACL isolados.
- Ampliados os testes numéricos S01-S07, incluindo incerteza por propagação independente, domínio de transmitância, papel de parâmetro e referência TRE não nula.
- Reescrito o harness de motores para usar grafos frescos, Meta-SHACL, relatório por foco/shape/componente e oráculo não vazio da consulta.
- Atualizada a documentação PT/EN, os metadados de versão e o SBOM. Naquele estágio histórico, a licença aberta e a declaração de direitos institucionais ainda estavam pendentes; D-015 resolveu essas questões para a draft.4.
- Evidência e hashes de execução ficam fora do pacote, vinculados ao ZIP final no registro R03.
- A validação e a relação entre árvores, pacote final e hashes estão no relatório externo R03; o resultado definitivo identifica o SHA-256 exato do ZIP.

## 0.1.0-draft.2, 2026-12-24

- Criada revisão sucessora independente com vocabulário RDF/OWL e shapes SHACL.
- Adicionados exemplos inteiramente sintéticos e cobertura declarada para S01 a S07.
- Reimplementadas as verificações sintéticas mínimas da revisão anterior sem copiar seu código.
- Adicionados metadados de citação para o autor declarado e avisos de direitos reservados como minuta interna.
- Fixada a lista de pacotes e versões observada em evidência local anterior; os pacotes não foram instalados nem testados sobre esta candidata neste ambiente.
- Ensaios RDFLib, OWL-RL, pySHACL e Meta-SHACL permanecem NOT_RUN.
- Estado PARTIAL. Nenhuma autorização de distribuição ou licença aberta foi criada.
