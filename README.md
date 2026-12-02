# KOBRA AI — etap 1: model językowy od zera

To jest edukacyjny projekt własnego byte-level BPE i decoder-only Transformera.
Nie używa gotowego modelu ani API. Wagi modelu startują losowo; uczysz je na własnych danych.

## Co zawiera etap 1

- własny tokenizer byte-level BPE w `kobra/tokenizer.py`
- własny decoder-only Transformer w `kobra/model.py`
- przygotowanie danych z wielu języków w `kobra/data.py`
- trening z AMP/FP16 na CUDA w `train.py`
- terminalowy generator w `chat.py`

**Ważne:** to jeszcze nie jest agent autonomicznie edytujący repozytoria. Najpierw uczymy bazowy model przewidywać kolejny token. Narzędzia agenta, instrukcje i trening na parach prompt–odpowiedź będą etapem 2.

## Sprzęt

Profil startowy jest dobrany pod RTX 3050 Laptop 6 GB VRAM i 16 GB RAM:
- 29 mln parametrów (orientacyjnie; dokładna liczba wypisze się przy starcie treningu)
- 9 głów uwagi, 6 bloków, wymiar 576
- kontekst 512 tokenów
- batch 2, akumulacja gradientu 8
- FP16 na CUDA

To nie gwarantuje, że każda konfiguracja sterownika i PyTorch zmieści się w VRAM. Jeśli pojawi się `CUDA out of memory`, zmniejsz w `config.json` `batch_size` do 1, `context_length` do 256 i ewentualnie `d_model` do 448 oraz `d_ff` do 1792.

## 1. Zainstaluj narzędzia

1. Zainstaluj aktualny sterownik NVIDIA.
2. Zainstaluj Python 3.11 lub 3.12 z https://www.python.org/downloads/windows/ (zaznacz `Add python.exe to PATH`).
3. Otwórz PowerShell w folderze projektu.

Utwórz środowisko i zainstaluj PyTorch z CUDA 12.4:

```powershell
py -3.11 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install torch --index-url https://download.pytorch.org/whl/cu124
pip install numpy tqdm
```

Sprawdź CUDA:

```powershell
python -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CUDA niedostępna')"
```

Jeśli CUDA zwraca `False`, nie rozpoczynaj treningu na GPU — sprawdź sterownik i instalację PyTorch.

## 2. Przygotuj dane

Włóż własne pliki źródłowe do `data/raw/`. Obsługiwane rozszerzenia obejmują m.in. Python, C/C++, C#, Java, JavaScript/TypeScript, Go, Rust, PHP, Ruby, Kotlin, Swift, HTML, CSS, SQL, JSON, YAML, Bash i PowerShell.

Możesz zebrać kilka własnych małych projektów. Nie wrzucaj:
- `node_modules`, folderów build i środowisk wirtualnych
- plików binarnych i skompilowanych
- kluczy API, haseł, tokenów i prywatnych danych
- kodu, którego licencja nie pozwala na takie użycie

Do większych eksperymentów używaj tylko zbiorów danych, których licencję i warunki użycia sprawdziłeś.

## 3. Wytrenuj tokenizer

```powershell
python train_tokenizer.py --data data/raw --out tokenizer.json --vocab-size 8192 --max-merges 1024 --max-bytes 100000
```

To własna, prosta implementacja BPE. Trening jest celowo ograniczony próbką 100 KB i 1024 merge'ami, żeby pierwszy eksperyment był wykonalny. W słowniku pozostaje miejsce na późniejsze rozszerzenie. To prototyp badawczy, nie zoptymalizowany tokenizer produkcyjny.

## 4. Zakoduj dane

```powershell
python prepare_data.py --data data/raw --tokenizer tokenizer.json --out data/processed
```

Powstaną `train.bin` i `val.bin`.

## 5. Trenuj model

```powershell
python train.py
```

Pierwszy trening jest testem technicznym. `max_steps=10000` to ustawienie eksperymentalne, a nie obietnica, że model osiągnie dobrą jakość. Obserwuj loss i zużycie VRAM. Checkpointy zapisują się w `checkpoints/`.

Wznawianie treningu:

```powershell
python train.py --resume checkpoints/kobra_step_500.pt
```

## 6. Wygeneruj tekst w terminalu

```powershell
python chat.py --checkpoint checkpoints/kobra_final.pt --tokenizer tokenizer.json
```

Model wytrenowany na surowych plikach kodu może kontynuować fragmenty kodu, ale nie musi dobrze odpowiadać na pytania. Do rozmowy i wykonywania zadań potrzebny będzie kolejny etap: dataset instrukcyjny, format rozmowy, fine-tuning i dopiero potem bezpieczne narzędzia agenta.

## Uwaga o parametrach

Konfiguracja 576/6/9/2304 z embeddingiem 8192 i współdzielonymi wagami wejścia/wyjścia ma około 28,9 mln parametrów. Tokenizer na początku aktywuje tylko część słownika; pozostałe indeksy są zarezerwowane. Generator maskuje nieaktywne indeksy.

## Bezpieczeństwo i kopie

Trenuj na kopii danych. Nie uruchamiaj nieznanych skryptów z pobranych repozytoriów. Etap 1 nie wykonuje komend systemowych i nie modyfikuje plików projektów.
