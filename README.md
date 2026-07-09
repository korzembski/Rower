# Pobieranie audio z YouTube do MP3

Skrypt `pobierz_audio.py` pobiera ścieżki dźwiękowe z filmów YouTube
i zapisuje je jako pliki MP3.

## Wymagania

- Python 3.9+
- [yt-dlp](https://github.com/yt-dlp/yt-dlp): `pip install -r requirements.txt`
- [ffmpeg](https://ffmpeg.org/) (konwersja do MP3):
  - Linux: `sudo apt install ffmpeg`
  - macOS: `brew install ffmpeg`
  - Windows: `winget install ffmpeg`

## Użycie

Adresy jako argumenty:

```bash
python pobierz_audio.py https://www.youtube.com/watch?v=XXXX https://youtu.be/YYYY
```

Adresy z pliku (jeden na linię, `#` to komentarz — patrz `lista.txt`):

```bash
python pobierz_audio.py -f lista.txt
```

## Opcje

| Opcja | Opis | Domyślnie |
|---|---|---|
| `-f, --plik` | plik tekstowy z listą adresów | — |
| `-o, --katalog` | katalog docelowy na pliki MP3 | `./mp3` |
| `-j, --jakosc` | jakość MP3 w kbps (64/128/192/256/320) | `192` |

Przykład — pobranie z listy do `~/Muzyka` w jakości 320 kbps:

```bash
python pobierz_audio.py -f lista.txt -o ~/Muzyka -j 320
```

Pliki MP3 dostają nazwy od tytułów filmów. Jeśli któregoś adresu nie uda się
pobrać, skrypt kontynuuje z pozostałymi i na końcu wypisuje listę nieudanych.

## Uwaga

Pobieraj tylko materiały, do których masz prawa (własne nagrania, treści na
wolnych licencjach itp.), zgodnie z regulaminem YouTube.
