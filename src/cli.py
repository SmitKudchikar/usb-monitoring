"""CLI entrypoint using click."""
import click
from pathlib import Path
from src.key_manager import init_key, load_sym_key
from src.monitor import Monitor
from src.crypto_utils import FernetCrypto


@click.group()
def cli():
    """Main CLI group."""
    pass


@cli.command()
def init_key_cmd():
    """Initialize a new symmetric key with a password."""
    pwd = click.prompt('Choose password', hide_input=True, confirmation_prompt=True)
    init_key(pwd)
    click.echo('Key initialized.')


@cli.command()
def monitor():
    """Start monitoring process."""
    pwd = click.prompt('Enter password to unlock key', hide_input=True)
    key = load_sym_key(pwd)
    crypto = FernetCrypto(key)
    m = Monitor(crypto)
    click.echo('Starting monitor. Press Ctrl+C to stop.')

    try:
        m.start()
    except KeyboardInterrupt:
        m.stop()
        click.echo('\nMonitor stopped.')


@cli.command()
@click.argument('file', type=click.Path(exists=True))
@click.option('--out', type=click.Path(file_okay=False, dir_okay=True), default=None)
def decrypt(file, out):
    """Decrypt an encrypted file."""
    pwd = click.prompt('Enter password to unlock key', hide_input=True)
    key = load_sym_key(pwd)
    crypto = FernetCrypto(key)
    crypto.decrypt_file(file, out)
    click.echo(f'File decrypted successfully: {file}')


if __name__ == '__main__':
    cli()
