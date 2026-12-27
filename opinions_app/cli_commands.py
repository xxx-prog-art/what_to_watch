import csv
from pathlib import Path

import click
from flask import current_app

from . import db
from .models import Opinion


def register_cli_commands(app):

    @app.cli.command('load_opinions')
    def load_opinions_command():
        """Функция загрузки мнений в базу данных."""

        csv_path = Path(current_app.root_path).parent / 'opinions.csv'

        with open(csv_path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            counter = 0

            for row in reader:
                opinion = Opinion(**row)
                db.session.add(opinion)
                counter += 1

            db.session.commit()

        click.echo(f'Загружено мнений: {counter}')
