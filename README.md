# MiniAgent (Python CLI)

Een eenvoudige, uitbreidbare command-line agent in Python.

## Features

- Interactieve modus (REPL)
- Eenmalige command-uitvoering (non-interactive)
- Ingebouwde commando's:
  - `help`
  - `time`
  - `echo <text>`
  - `calc <expression>` (veilig, zonder `eval`)
  - `exit` / `quit`

## Vereisten

- Python 3.9+

## Gebruik

### Interactief

```bash
python3 agent.py
```

of:

```bash
python3 agent.py --interactive
```

### Een commando uitvoeren

```bash
python3 agent.py help
python3 agent.py echo hallo wereld
python3 agent.py calc "2*(3+4)"
```

## Tests draaien

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## Uitbreiden

Nieuwe commando's kun je toevoegen in `MiniAgent`:

1. Maak een `_cmd_<naam>` methode.
2. Voeg de command mapping toe in `self._commands`.
