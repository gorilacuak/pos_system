# pos_system/__main__.py
from . import create_app

app = create_app()

if __name__ == "__main__":
    # This makes `python -m pos_system` work
    app.run(debug=True)
