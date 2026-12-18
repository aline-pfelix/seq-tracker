from __future__ import annotations

from data_exter import distribuir_primer_r, etapas_organizacao_fotos, resumo_organizacao_fotos
from main import main

# Versão paralela do SeqTracker: mesmo download dos formulários e mesmo
# relatório final, mas nas pastas de placa ficam só as fotos de PCR, as
# fotos de rack e o Primer R (sem planilha de metadados nem etiqueta de
# coleta, e portanto sem as perguntas de Locality, blocos e siglas).

if __name__ == "__main__":
    main(
        titulo="--- DATA BIODOSSEL (SÓ FOTOS) ---",
        etapas_org=etapas_organizacao_fotos,
        resumo_org=resumo_organizacao_fotos,
        organizar=distribuir_primer_r,
    )
