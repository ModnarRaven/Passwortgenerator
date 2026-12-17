# Passwortgenerator

Ein kleiner, sicherer Passwortgenerator mit Kommandozeile und grafischer
Oberfläche. Die Passwörter werden mit dem Python-Modul `secrets` erzeugt.

## Installation

```powershell
cd Passwortgenerator
python -m pip install -e .
```

## GUI mit „Run Python File“ starten

Öffne im Projektordner die Datei [Passwortgenerator.py](Passwortgenerator.py)
und wähle in VS Code **Run Python File**. Diese Datei richtet den
Quellcode-Pfad automatisch ein und startet die GUI.

## GUI über die Kommandozeile verwenden

Nach der Installation:

```powershell
passwortgenerator-gui
```

Oder direkt über Python:

```powershell
python -m passwortgenerator.gui
```

In der Oberfläche kannst du die Anzahl der Zeichen, die Anzahl der
Passwörter und die gewünschten Zeichenkategorien auswählen.

## Kommandozeile verwenden

```powershell
passwortgenerator
passwortgenerator --length 24 --count 3
passwortgenerator --length 20 --no-symbols --exclude-ambiguous
```

Optionen:

- `--length`, `-l`: Passwortlänge (Standard: 16)
- `--count`, `-n`: Anzahl der Passwörter (Standard: 1)
- `--no-lowercase`: Kleinbuchstaben ausschließen
- `--no-uppercase`: Großbuchstaben ausschließen
- `--no-digits`: Ziffern ausschließen
- `--no-symbols`: Sonderzeichen ausschließen
- `--exclude-ambiguous`: Mehrdeutige Zeichen wie `Il1O0o` ausschließen

## Tests

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```

