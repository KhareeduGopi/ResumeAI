from sqlalchemy import text

from app import create_app, db


app = create_app()


with app.app_context():

    # Check whether user_id already exists
    result = db.session.execute(
        text("PRAGMA table_info(analyses)")
    )

    columns = [
        row[1]
        for row in result
    ]

    if "user_id" not in columns:

        db.session.execute(
            text(
                "ALTER TABLE analyses "
                "ADD COLUMN user_id INTEGER"
            )
        )

        db.session.commit()

        print(
            "SUCCESS: user_id column added "
            "to analyses table."
        )

    else:

        print(
            "user_id column already exists."
        )