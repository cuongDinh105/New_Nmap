import click
from click.testing import CliRunner

@click.group(name="nu")
def cli():
    pass

@cli.command(name="scan")
@click.argument("targets", nargs=-1)
def scan(targets):
    print(f"Targets in function: {targets}")

runner = CliRunner()
result = runner.invoke(cli, ["scan", "1.1.1.1"])
print(f"Exit Code: {result.exit_code}")
print(f"Output: {result.output}")
