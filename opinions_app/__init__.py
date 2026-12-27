from settings import Config
from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
migrate = Migrate()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    from . import models  # noqa: F401
    from .views import opinions
    from .error_handlers import register_error_handlers
    from .cli_commands import register_cli_commands

    app.register_blueprint(opinions)
    register_error_handlers(app)
    register_cli_commands(app)

    return app


app = create_app()
