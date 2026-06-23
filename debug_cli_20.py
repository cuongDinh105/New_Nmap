import click
from typing import Tuple

@click.group(
    context_settings=dict(ignore_unknown_options=True, allow_extra_args=True),
)
@click.pass_context
def cli(ctx: click.Context) -> None:
    # If I don't use invoke_without_command=True, `ctx.invoked_subcommand`
    # will be None if the first argument is not a command.
    pass

@cli.command(
    name="scan",
)
@click.argument("targets", nargs=-1)
def scan(targets: Tuple[str, ...]):
    click.echo(f"Targets: {targets}")

# If I make `scan` the default *outside* of the group logic?
# No, Click requires subcommands to be registered.

# The issue is clearly in the CLI's group/command parsing.
# The `127.0.0.1` argument is being treated as a command to `cli`
# because it's the first positional argument.
