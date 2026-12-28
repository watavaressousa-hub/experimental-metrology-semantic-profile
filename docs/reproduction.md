# Reprodução

## Ambiente R02

O executor local R02 usou Windows 10, Python 3.13.17 e as oito versões exatas de `requirements-lock.txt`. `pip check` passou. Os resultados e comandos para duas extrações limpas estão no dossiê externo de evidências R02; os logs são vinculados ao SHA-256 do ZIP final.

## Execução da candidata

Use Python 3.13.17 e disponibilize previamente, por canal interno aprovado, as distribuições fixadas. Este procedimento não exige download pelo código da candidata. Em PowerShell:

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements-lock.txt
    python -m pip check
    python -m unittest discover -s tests -v
    python src/cli.py examples/synthetic/transmittance.json
    python scripts/run_engine_checks.py --json-out C:/evidence/engine.json

O comando de motores faz parsing de todos os arquivos Turtle, executa OWL-RL em grafo fresco, valida SHACL com `meta_shacl=True`, avalia cada negativo isoladamente, rejeita shapes malformadas pelo Meta-SHACL e executa a consulta demonstrativa antes e depois da inferência.

O relatório externo identifica a candidata exata, duas extrações independentes, resultados Python, CLI, RDFLib, OWL-RL, pySHACL, Meta-SHACL, SPARQL, negativos, cenários S01-S07 e reconstrução determinística. O pacote contém apenas fontes e fixtures sintéticas; logs e schemas usados ficam fora da candidata.
