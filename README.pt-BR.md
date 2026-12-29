# Tradução em português brasileiro

Esta página é a tradução em português brasileiro do README canônico em inglês. A versão correspondente é `0.1.0-draft.8`.

# Perfil semântico experimental de metrologia

Este pacote oferece um perfil semântico experimental, formas de validação, verificações em Python, consultas e exemplos sintéticos para conceitos de metrologia óptica. Ele explora como tipos de grandeza, unidades, papéis de medição, geometria operacional, incerteza e proveniência podem ser representados e verificados em conjunto.

O namespace `https://example.org/tg15/profile/v0.1/` é reservado para exemplos. Ele não é um vocabulário oficial do CCPR, SIDF, KCDB, BIPM, CIE ou de uma instituição.

## Escopo

O pacote contém código e documentação originais, uma ontologia demonstrativa, formas SHACL, consultas SPARQL e dados sintéticos inventados. Os exemplos não contêm registros de serviços nem resultados reais de medição. Eles ilustram casos selecionados de densidade espectral, responsividade, transmitância, haze, resposta direcional, cromaticidade, expoentes racionais e parâmetros sintéticos de serviço.

Este perfil é experimental. Seus cálculos e regras de validação se aplicam somente aos exemplos documentados. Ele não estabelece comportamento geral de sistemas de unidades, endosso científico ou institucional, conformidade com normas, capacidade de calibração ou rastreabilidade metrológica.

## Reprodução das verificações

Use Python 3.12 ou posterior e instale as dependências fixadas em `requirements-lock.txt`. O registro de validação identifica a versão exata do Python e das dependências em cada execução. O resultado se aplica somente ao ambiente testado e ao hash do pacote registrado.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m pip check
python -m unittest discover -s tests -v
python src/cli.py examples/synthetic/transmittance.json
python scripts/run_engine_checks.py --json-out /caminho/fora/do/pacote/engine.json
```

No Windows PowerShell, substitua o comando de ativação por `.\.venv\Scripts\Activate.ps1` e escolha um caminho de saída fora do pacote extraído, como `C:\evidence\engine.json`. Execute os comandos na raiz do pacote. Uma cópia de desenvolvimento pode conter os diretórios locais `.venv` e `.git`; outros arquivos não listados são inesperados. O arquivo distribuído tem uma verificação própria de inventário exato.

Consulte [Cobertura](docs/coverage.md), [Limitações](docs/limitations.md), [Referências](docs/references.md) e [Reprodução](docs/reproduction.md) para conhecer as verificações e seus limites.

## Autoria e licença

Autor: Willian A T de Sousa. O conteúdo original e sintético do projeto está licenciado sob a Apache License, versão 2.0. As dependências de terceiros mantêm suas próprias licenças; elas são referenciadas, mas não estão incluídas no pacote. Consulte [COPYRIGHT.md](COPYRIGHT.md), [NOTICE](NOTICE), [TERMS_OF_ACCESS.md](TERMS_OF_ACCESS.md) e [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
