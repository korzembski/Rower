# Zadanie: pobierz audio z YouTube do MP3

## Cel

Pobierz ścieżki dźwiękowe z filmów YouTube wymienionych w pliku `lista.txt`
i zapisz je jako pliki MP3 w katalogu `mp3/`.

## Co jest w repozytorium

- `pobierz_audio.py` — gotowy skrypt do pobierania (yt-dlp + ffmpeg), niczego
  nie trzeba w nim zmieniać
- `lista.txt` — lista adresów do pobrania, jeden adres na linię, linie
  zaczynające się od `#` są komentarzami
- `requirements.txt` — zależności Pythona

## Kroki do wykonania

1. Zainstaluj zależności:
   ```bash
   pip install -r requirements.txt
   ```
2. Upewnij się, że `ffmpeg` jest zainstalowany (`ffmpeg -version`);
   jeśli nie: `sudo apt install ffmpeg` (Linux) / `brew install ffmpeg` (macOS).
3. Uruchom pobieranie:
   ```bash
   python pobierz_audio.py -f lista.txt
   ```
4. Sprawdź wynik: w katalogu `mp3/` powinien być jeden plik `.mp3` na każdy
   adres z listy, nazwany tytułem filmu.

## Oczekiwany rezultat

- Wszystkie adresy z `lista.txt` pobrane jako MP3 (domyślna jakość 192 kbps;
  inną ustawisz opcją `-j`, np. `-j 320`).
- Skrypt wypisuje podsumowanie `Gotowe: N/M pobrano...`. Jeśli jakiś adres
  się nie pobrał, wypisze go na końcu — zgłoś to zamiast ponawiać w kółko.

## Uwagi

- Nie modyfikuj `pobierz_audio.py`, chyba że coś w nim faktycznie nie działa.
- Katalog `mp3/` jest w `.gitignore` — nie commituj pobranych plików.
- Środowisko musi mieć dostęp sieciowy do youtube.com (w sandboxach
  z restrykcyjnym proxy pobieranie może być zablokowane — wtedy uruchom
  skrypt lokalnie).
