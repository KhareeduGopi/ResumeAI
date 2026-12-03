from app import create_app, db
from app.models.user import User
from app.models.analysis import Analysis

app = create_app()

with app.app_context():

    print("\n=== Assign Old Analyses ===\n")

    email = input(
        "Enter your registered email: "
    ).strip().lower()

    user = User.query.filter_by(
        email=email
    ).first()

    if user is None:

        print(
            "\nERROR: No user found with this email."
        )

    else:

        old_analyses = Analysis.query.filter_by(
            user_id=None
        ).all()

        print(
            f"\nUser found: {user.name}"
        )

        print(
            f"Old analyses found: "
            f"{len(old_analyses)}"
        )

        if len(old_analyses) == 0:

            print(
                "\nNo old analyses need to be assigned."
            )

        else:

            print(
                "\nThe following analyses will be assigned:"
            )

            for analysis in old_analyses:

                print(
                    f"- {analysis.resume_name}"
                )

            confirm = input(
                "\nType YES to continue: "
            ).strip()

            if confirm == "YES":

                for analysis in old_analyses:

                    analysis.user_id = user.id

                db.session.commit()

                print(
                    "\nSUCCESS: Old analyses "
                    "assigned to your account."
                )

            else:

                print(
                    "\nOperation cancelled."
                )