from datetime import datetime

from app import db


class Analysis(db.Model):

    __tablename__ = "analyses"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # User who created this analysis
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True
    )

    resume_name = db.Column(
        db.String(255),
        nullable=False
    )

    job_description = db.Column(
        db.Text,
        nullable=False
    )

    overall_score = db.Column(
        db.Integer,
        nullable=False
    )

    resume_score = db.Column(
        db.Integer,
        nullable=False
    )

    job_match_score = db.Column(
        db.Integer,
        nullable=False
    )

    ats_score = db.Column(
        db.Integer,
        nullable=False
    )

    resume_rating = db.Column(
        db.String(100),
        nullable=False
    )

    detected_skills = db.Column(
        db.Text
    )

    missing_skills = db.Column(
        db.Text
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):

        return (
            f"<Analysis "
            f"{self.resume_name} "
            f"{self.overall_score}%>"
        )