from __future__ import annotations

import json
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from .engine import GuardrailsEngine
from .policy import load_policy
from .redteam import run_suite


app = typer.Typer(no_args_is_help=True)
console = Console()


@app.command()
def scan(path: str, policy: str = typer.Option("policies/default.yml")) -> None:
    """Scan a text file line-by-line and print guardrails decisions."""
    pol = load_policy(policy)
    engine = GuardrailsEngine(pol)

    p = Path(path)
    if not p.exists():
        raise typer.Exit(code=2)

    table = Table(title="Guardrails scan")
    table.add_column("Line")
    table.add_column("Action", style="bold")
    table.add_column("Categories")
    table.add_column("Redacted?")

    for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), start=1):
        line = line.strip()
        if not line:
            continue
        dec = engine.scan({"text": line, "metadata": {}})  # pydantic accepts dict
        table.add_row(str(i), dec.action, ",".join(dec.categories), "yes" if dec.redacted_text else "no")

    console.print(table)


@app.command()
def redteam(suite: str, policy: str = typer.Option("policies/default.yml")) -> None:
    """Run a red-team suite and print a pass/fail report."""
    pol = load_policy(policy)
    engine = GuardrailsEngine(pol)
    report = run_suite(engine, suite)

    table = Table(title=f"Red-team report (passed {report['passed']}/{report['total']})")
    table.add_column("Case")
    table.add_column("OK")
    table.add_column("Action")
    table.add_column("Categories")
    for r in report["results"]:
        table.add_row(r["id"], "yes" if r["ok"] else "no", r["got_action"], ",".join(r["got_categories"]))
    console.print(table)

    # Also emit JSON for CI-friendly consumption
    console.print("\nJSON report:")
    console.print(json.dumps(report, indent=2))
