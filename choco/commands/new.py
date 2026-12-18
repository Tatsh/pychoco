"""Create a new package."""
from __future__ import annotations

import asyncio

from bascom import setup_logging
import click

from choco.packaging import new_package

__all__ = ('new',)


@click.command(context_settings={'help_option_names': ('-h', '--help')})
@click.argument('name')
@click.option('-d', '--debug', is_flag=True, help='Enable debug logging.')
def new(name: str, *, debug: bool = False) -> None:
    """Create a new package."""  # ruff:ignore[undocumented-raised-exception]
    setup_logging(debug=debug, loggers={'choco': {}})
    try:
        asyncio.run(new_package(name))
    except (FileExistsError, ValueError) as e:
        click.secho(str(e), err=True)
        raise click.Abort from e
