# SeqTracker

Ferramenta de linha de comando para automatizar o fluxo de dados do projeto Biodossel: baixa os formulários do KoboToolbox (PCR, eletroforese e rack de espécimes), organiza as imagens e arquivos externos por placa, e gera um relatório final consolidado em Excel.

O projeto tem duas versões, que usam o mesmo código e o mesmo número de versão:

| Versão | Como rodar | Executável | O que fica nas pastas de placa |
|---|---|---|---|
| **SeqTracker** (principal) | `python main.py` | `SeqTracker_v<versão>.exe` | fotos de PCR e de rack, Primer R, etiqueta de coleta e planilha de metadados |
| **SeqTracker Fotos** (paralela) | `python main_fotos.py` | `SeqTracker_Fotos_v<versão>.exe` | só as fotos de PCR e de rack e o Primer R |

A versão paralela não substitui a principal. Ver [Versão paralela: SeqTracker Fotos](#versão-paralela-seqtracker-fotos).

## Funcionalidades

- **Download dos formulários** (`export_forms_media.py`, módulo confidencial — ver [Módulo confidencial](#módulo-confidencial)): baixa os formulários de PCR, eletroforese e rack diretamente da API do KoboToolbox, incluindo as imagens anexadas, e organiza tudo em pastas por placa.
- **Organização de dados externos** (`data_exter.py`): distribui arquivos de primer e etiquetas de coleta nas pastas de cada placa, gerando uma planilha de metadados (SampleID, localidade, data de coleta) por placa.
- **Relatório final** (`report.py`): consolida os dados de PCR, eletroforese e rack em uma única planilha Excel, com rendimento médio de amplificação e status de controle negativo.

## Requisitos

- Python 3.8+
- Acesso (usuário/senha) ao KoboToolbox do projeto

## Instalação

```bash
python -m venv venv
venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

## Módulo confidencial

`export_forms_media.py` contém o mecanismo de integração com a API do KoboToolbox (resolução de asset UID, download de submissões e de anexos) e **não é versionado** — não faz parte do repositório.

`export_forms_media.example.py` documenta a interface que `main.py` espera (`resolver_asset_uids`, `form_pcr`, `form_eletroforese`, `form_rack`). Para rodar o projeto a partir do código-fonte, copie esse arquivo para `export_forms_media.py` e implemente cada função com a integração real do seu projeto no KoboToolbox.

## Uso (versão principal)

```bash
python main.py
```

Todas as perguntas são feitas no início, antes de qualquer download:

1. Caminho base onde os arquivos serão salvos (padrão: `D:\UFRJ - BioDossel\Demultiplexing\Baixando`)
2. Código do sequenciamento (ex: `Seq001`)
3. Usuário e senha do KoboToolbox — na primeira execução (sem `kobo_uid_cache.json` ainda), também qual formulário da conta corresponde a PCR/Eletroforese/Rack
4. Intervalo de placas a processar (ex: `1-40,50,60-70`, ou vazio para todas)
5. Locality do sítio de coleta (padrão: `BR-AM-Careiro-Rod254-km17MonteHorebe-cascade`, ou a última usada — veja [Caches locais](#caches-locais))
6. Caminho do Primer R (padrão: `D:\UFRJ - BioDossel\Demultiplexing\BIM-PrimerR-658_Blue-PCR.jpg`)
7. Para cada bloco de placas: intervalo, estrato, coleta, data de coleta e etiqueta
8. A sigla de quem fez a PCR em cada intervalo de placas

Em qualquer pergunta, digitar `<` volta para a anterior, mantendo as respostas já dadas (ENTER confirma o valor entre colchetes). Caminhos podem ser colados com ou sem aspas. No fim aparece um resumo para conferência; depois de confirmado, o download dos formulários, a organização dos arquivos e o relatório final rodam sem precisar de mais nenhuma interação.

## Versão paralela: SeqTracker Fotos

O SeqTracker Fotos é uma versão paralela à principal. As duas convivem no mesmo repositório, usam o mesmo código e saem com o mesmo número de versão. Use a versão Fotos quando a corrida precisar só das imagens, sem os dados de coleta.

```bash
python main_fotos.py
```

O download dos formulários e o relatório final são os mesmos da versão principal. A diferença está nas pastas de placa, onde ficam só a foto de PCR, a foto de rack e o Primer R: a versão Fotos não gera a planilha de metadados nem copia a etiqueta de coleta. Por isso ela pula as perguntas 5, 7 e 8 (Locality, blocos e siglas), e o Primer R vai para todas as placas do intervalo informado.

Para gerar o executável (`SeqTracker_Fotos_v<versão>.exe`):

```bash
pyinstaller SeqTracker_Fotos.spec
```

## Caches locais

Para não pedir os mesmos dados repetidamente, o script salva localmente (na mesma pasta do `.exe`, ou do `main.py`/`main_fotos.py` quando rodado pelo código-fonte; as duas versões compartilham esses arquivos):

- `kobo_uid_cache.json` — o UID de cada formulário do KoboToolbox, descoberto na primeira execução.
- `localidade_cache.json` — a última Locality informada na organização dos dados; nas execuções seguintes, só pede confirmação (ENTER mantém o valor salvo) em vez de redigitar a string inteira.

## Como citar

Félix, A. P. (2026). *SeqTracker* (Versão 1.3.6) [Software]. https://github.com/aline-pfelix/seq-tracker

## Autora

Aline Félix — felix.aline.p@gmail.com
