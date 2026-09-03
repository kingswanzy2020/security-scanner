Install the requirements with your Python virtual environment:
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

Generate your Google API key
Run the scanner:
python scanner.py
---

## Write-up

The full project write-up — architecture diagram, findings, and results — lives in my
portfolio repo: **[Projects / ai-devops / ai-security-scanner](https://github.com/kingswanzy2020/Projects/tree/main/ai-devops/ai-security-scanner)**.

## Configuration

Copy `.env.example` to `.env` and add your own Google API key. `.env` is gitignored and
must never be committed.

```bash
cp .env.example .env
```
