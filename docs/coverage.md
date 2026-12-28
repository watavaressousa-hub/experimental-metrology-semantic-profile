# Cobertura sintética S01 a S07

| Eixo | Implementação ou fixture | Testes locais | Limite |
|---|---|---|---|
| S01 | Conversão nm/m e densidade por nm/m em src/core.py | 500 nm = 5e-7 m; 5 por nm = 5e9 por m; integral em 2 nm = 10; par de unidade incompatível rejeitado | Exige variável e domínio de integração definidos |
| S02 | Relação A/W para V/W por transimpedância e propagação independente | 0.002 A/W x 1e6 ohm = 2000 V/W; incerteza calculada = sqrt(500) V/W; ganho ausente, zero ou negativo rejeitado | Não converte reading/W sem definição. Incertezas das fixtures são exemplos distintos e não são declaradas iguais à incerteza calculada |
| S03 | Quatro classes sintéticas de inconsistência | Mapeamento inverso, definição, densidade e dependência espectral, com evidência obrigatória | Exemplos não reproduzem categorias ou valores externos |
| S04 | Transmitância, haze operacional, resposta direcional e coordenada cromática | Limites 0 a 1; haze 0.07/1.00; rejeita total zero e difusa maior que total; exige direções, geometria, observador e iluminante; rejeita x+y>1 | Definições e condições reais dependem do método |
| S05 | Expoente racional normalizado | -2/-4 normaliza para 1/2; denominador zero rejeitado; SHACL rejeita denominador inválido | Não altera propriedade ou tipo de dado oficial |
| S06 | Ponto, faixa, tolerância e largura de banda | Ponto 532 nm, faixa 400 a 700 nm e exemplos de tolerância/largura; cardinalidade, unidade e papel incompatíveis rejeitados | Não representa catálogo KCDB |
| S07 | Perfil Turtle, OWL-RL, pySHACL, Meta-SHACL, restrições SPARQL, consulta e cálculo TRE | Quatro arquivos Turtle parseados; grafo positivo conforme; nove negativos rejeitados isoladamente; controle SHACL malformado rejeitado; consulta retorna sete registros iguais antes/depois de OWL-RL; TRE 0.80/0.78 = 2.564% e 0.82/0.80 = 2.500% | Demonstração sintética; não prova conformidade científica, institucional ou normativa |

Os testes Python conferem funções de cálculo e regras locais. A suíte de motores executa casos SHACL independentes e cada negativo isolado em grafo novo. A consulta demonstrativa retorna somente medições sintéticas que possuem quantityKind, value, unit e provenance; haze e dispersion são excluídas porque a fixture não lhes atribui value. O relatório de execução externo registra o hash exato do ZIP ensaiado.
