#!/usr/bin/env python3
"""Pobiera ścieżki dźwiękowe z filmów YouTube i zapisuje je jako MP3.

Adresy filmów można podać jako argumenty albo w pliku tekstowym
(jeden adres na linię, linie zaczynające się od # są pomijane).

Przykłady:
    python pobierz_audio.py https://www.youtube.com/watch?v=XXXX https://youtu.be/YYYY
    python pobierz_audio.py -f lista.txt
    python pobierz_audio.py -f lista.txt -o ~/Muzyka -j 192
"""

import argparse
import shutil
import sys
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    sys.exit("Brak biblioteki yt-dlp. Zainstaluj ją poleceniem: pip install yt-dlp")


def wczytaj_liste(plik: Path) -> list[str]:
    """Czyta adresy z pliku tekstowego, pomijając puste linie i komentarze."""
    adresy = []
    for linia in plik.read_text(encoding="utf-8").splitlines():
        linia = linia.strip()
        if linia and not linia.startswith("#"):
            adresy.append(linia)
    return adresy


def pobierz(adresy: list[str], katalog: Path, jakosc: int) -> tuple[list[str], list[str]]:
    """Pobiera audio z podanych adresów. Zwraca (udane, nieudane)."""
    katalog.mkdir(parents=True, exist_ok=True)

    opcje = {
        "format": "bestaudio/best",
        "outtmpl": str(katalog / "%(title)s.%(ext)s"),
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": str(jakosc),
            }
        ],
        "ignoreerrors": False,
        "noplaylist": True,
    }

    udane, nieudane = [], []
    with yt_dlp.YoutubeDL(opcje) as ydl:
        for i, adres in enumerate(adresy, start=1):
            print(f"\n[{i}/{len(adresy)}] Pobieram: {adres}")
            try:
                ydl.download([adres])
                udane.append(adres)
            except yt_dlp.utils.DownloadError as blad:
                print(f"Błąd pobierania {adres}: {blad}", file=sys.stderr)
                nieudane.append(adres)

    return udane, nieudane


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Pobiera dźwięk z filmów YouTube i zapisuje jako MP3."
    )
    parser.add_argument("adresy", nargs="*", help="adresy filmów YouTube")
    parser.add_argument(
        "-f", "--plik", type=Path,
        help="plik tekstowy z listą adresów (jeden na linię)",
    )
    parser.add_argument(
        "-o", "--katalog", type=Path, default=Path("mp3"),
        help="katalog docelowy na pliki MP3 (domyślnie: ./mp3)",
    )
    parser.add_argument(
        "-j", "--jakosc", type=int, default=192, choices=[64, 128, 192, 256, 320],
        help="jakość MP3 w kbps (domyślnie: 192)",
    )
    args = parser.parse_args()

    if shutil.which("ffmpeg") is None:
        sys.exit(
            "Nie znaleziono ffmpeg — jest wymagany do konwersji na MP3.\n"
            "Instalacja: sudo apt install ffmpeg (Linux) / brew install ffmpeg (macOS) "
            "/ winget install ffmpeg (Windows)"
        )

    adresy = list(args.adresy)
    if args.plik:
        if not args.plik.is_file():
            sys.exit(f"Nie znaleziono pliku: {args.plik}")
        adresy.extend(wczytaj_liste(args.plik))

    if not adresy:
        parser.error("podaj adresy filmów albo plik z listą (-f lista.txt)")

    udane, nieudane = pobierz(adresy, args.katalog, args.jakosc)

    print(f"\nGotowe: {len(udane)}/{len(adresy)} pobrano do katalogu „{args.katalog}”.")
    if nieudane:
        print("Nie udało się pobrać:", file=sys.stderr)
        for adres in nieudane:
            print(f"  - {adres}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
