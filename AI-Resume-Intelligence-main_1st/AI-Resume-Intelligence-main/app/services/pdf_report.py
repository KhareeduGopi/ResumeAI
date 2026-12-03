from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)


def clean_text(text):
    """
    Convert text into a format supported by
    the default PDF fonts.
    """

    if text is None:
        return ""

    return str(text).encode(
        "latin-1",
        "replace"
    ).decode("latin-1")


def generate_pdf_report(
    output_path,
    overall_score,
    resume_rating,
    resume_score,
    job_match,
    ats_analysis,
    score_breakdown,
    candidate_profile,
    resume_strengths,
    resume_improvements,
    skill_gap,
    job_recommendations
):
    """
    Generate a complete PDF analysis report.
    """

    document = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Title"],
        fontSize=22,
        leading=28,
        alignment=TA_CENTER,
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        "HeadingStyle",
        parent=styles["Heading2"],
        fontSize=15,
        leading=20,
        spaceBefore=12,
        spaceAfter=8
    )

    normal_style = ParagraphStyle(
        "NormalStyle",
        parent=styles["BodyText"],
        fontSize=10,
        leading=15,
        spaceAfter=6
    )

    score_style = ParagraphStyle(
        "ScoreStyle",
        parent=styles["Heading1"],
        fontSize=28,
        leading=34,
        alignment=TA_CENTER,
        spaceAfter=5
    )

    story = []

    # ========================================================
    # TITLE
    # ========================================================

    story.append(
        Paragraph(
            "AI RESUME INTELLIGENCE REPORT",
            title_style
        )
    )

    story.append(
        Paragraph(
            "Automated Resume and Job Analysis",
            ParagraphStyle(
                "Subtitle",
                parent=normal_style,
                alignment=TA_CENTER,
                fontSize=11
            )
        )
    )

    story.append(Spacer(1, 15))

    # ========================================================
    # OVERALL SCORE
    # ========================================================

    story.append(
        Paragraph(
            "Overall Resume Evaluation",
            heading_style
        )
    )

    story.append(
        Paragraph(
            f"{overall_score}%",
            score_style
        )
    )

    story.append(
        Paragraph(
            f"Rating: {clean_text(resume_rating)}",
            ParagraphStyle(
                "Rating",
                parent=normal_style,
                alignment=TA_CENTER,
                fontSize=13
            )
        )
    )

    story.append(Spacer(1, 10))

    # ========================================================
    # SCORE SUMMARY
    # ========================================================

    story.append(
        Paragraph(
            "Score Summary",
            heading_style
        )
    )

    job_match_score = job_match.get(
        "match_score",
        0
    )

    ats_score = ats_analysis.get(
        "ats_score",
        0
    )

    summary_data = [
        ["Evaluation", "Score"],
        ["Overall Score", f"{overall_score}%"],
        ["Resume Score", f"{resume_score}/100"],
        ["Job Match Score", f"{job_match_score}%"],
        ["ATS Score", f"{ats_score}%"]
    ]

    summary_table = Table(
        summary_data,
        colWidths=[3.5 * inch, 2 * inch]
    )

    summary_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2563eb")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ALIGN", (1, 1), (1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("PADDING", (0, 0), (-1, -1), 8)
        ])
    )

    story.append(summary_table)

    # ========================================================
    # AI CANDIDATE PROFILE
    # ========================================================

    story.append(
        Paragraph(
            "AI Candidate Profile",
            heading_style
        )
    )

    story.append(
        Paragraph(
            clean_text(candidate_profile),
            normal_style
        )
    )

    # ========================================================
    # SCORE BREAKDOWN
    # ========================================================

    story.append(
        Paragraph(
            "Resume Score Breakdown",
            heading_style
        )
    )

    breakdown_data = [
        ["Category", "Score"]
    ]

    for category, value in score_breakdown.items():
        breakdown_data.append([
            clean_text(category),
            str(value)
        ])

    breakdown_table = Table(
        breakdown_data,
        colWidths=[3.5 * inch, 2 * inch]
    )

    breakdown_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2563eb")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ALIGN", (1, 1), (1, -1), "CENTER"),
            ("PADDING", (0, 0), (-1, -1), 8)
        ])
    )

    story.append(breakdown_table)

    # ========================================================
    # JOB MATCH
    # ========================================================

    story.append(
        Paragraph(
            "Job Match Analysis",
            heading_style
        )
    )

    story.append(
        Paragraph(
            f"Job Match Score: {job_match_score}%",
            normal_style
        )
    )

    story.append(
        Paragraph(
            "Matched Skills:",
            normal_style
        )
    )

    matched_skills = job_match.get(
        "matched_skills",
        []
    )

    if matched_skills:
        for skill in matched_skills:
            story.append(
                Paragraph(
                    f"- {clean_text(skill)}",
                    normal_style
                )
            )
    else:
        story.append(
            Paragraph(
                "No matched skills detected.",
                normal_style
            )
        )

    story.append(
        Paragraph(
            "Missing Skills:",
            normal_style
        )
    )

    missing_skills = job_match.get(
        "missing_skills",
        []
    )

    if missing_skills:
        for skill in missing_skills:
            story.append(
                Paragraph(
                    f"- {clean_text(skill)}",
                    normal_style
                )
            )
    else:
        story.append(
            Paragraph(
                "No missing skills detected.",
                normal_style
            )
        )

    # ========================================================
    # ATS ANALYSIS
    # ========================================================

    story.append(
        Paragraph(
            "ATS Keyword Analysis",
            heading_style
        )
    )

    story.append(
        Paragraph(
            f"ATS Score: {ats_score}%",
            normal_style
        )
    )

    found_keywords = ats_analysis.get(
        "found_keywords",
        []
    )

    missing_keywords = ats_analysis.get(
        "missing_keywords",
        []
    )

    story.append(
        Paragraph(
            "Detected ATS Keywords:",
            normal_style
        )
    )

    if found_keywords:
        for keyword in found_keywords:
            story.append(
                Paragraph(
                    f"- {clean_text(keyword)}",
                    normal_style
                )
            )
    else:
        story.append(
            Paragraph(
                "No matching ATS keywords detected.",
                normal_style
            )
        )

    story.append(
        Paragraph(
            "Missing ATS Keywords:",
            normal_style
        )
    )

    if missing_keywords:
        for keyword in missing_keywords:
            story.append(
                Paragraph(
                    f"- {clean_text(keyword)}",
                    normal_style
                )
            )
    else:
        story.append(
            Paragraph(
                "No missing ATS keywords detected.",
                normal_style
            )
        )

    # ========================================================
    # SKILL GAP
    # ========================================================

    story.append(
        Paragraph(
            "Skill Gap Analysis",
            heading_style
        )
    )

    if isinstance(skill_gap, list):

        if skill_gap:

            for item in skill_gap:

                story.append(
                    Paragraph(
                        f"- {clean_text(item)}",
                        normal_style
                    )
                )

        else:

            story.append(
                Paragraph(
                    "No major skill gaps detected.",
                    normal_style
                )
            )

    else:

        story.append(
            Paragraph(
                clean_text(skill_gap),
                normal_style
            )
        )

    # ========================================================
    # JOB RECOMMENDATIONS
    # ========================================================

    story.append(
        Paragraph(
            "Job-Specific Recommendations",
            heading_style
        )
    )

    if job_recommendations:

        for recommendation in job_recommendations:

            if isinstance(
                recommendation,
                dict
            ):

                title = recommendation.get(
                    "title",
                    "Recommendation"
                )

                description = recommendation.get(
                    "description",
                    ""
                )

                story.append(
                    Paragraph(
                        f"<b>{clean_text(title)}</b>",
                        normal_style
                    )
                )

                story.append(
                    Paragraph(
                        clean_text(description),
                        normal_style
                    )
                )

            else:

                story.append(
                    Paragraph(
                        f"- {clean_text(recommendation)}",
                        normal_style
                    )
                )

    else:

        story.append(
            Paragraph(
                "No additional job-specific recommendations.",
                normal_style
            )
        )

    # ========================================================
    # RESUME STRENGTHS
    # ========================================================

    story.append(
        Paragraph(
            "Resume Strengths",
            heading_style
        )
    )

    if resume_strengths:

        for strength in resume_strengths:

            story.append(
                Paragraph(
                    f"- {clean_text(strength)}",
                    normal_style
                )
            )

    else:

        story.append(
            Paragraph(
                "No specific strengths detected.",
                normal_style
            )
        )

    # ========================================================
    # RESUME IMPROVEMENT
    # ========================================================

    story.append(
        Paragraph(
            "Resume Improvement Suggestions",
            heading_style
        )
    )

    if resume_improvements:

        for improvement in resume_improvements:

            if isinstance(
                improvement,
                dict
            ):

                title = improvement.get(
                    "title",
                    "Improvement"
                )

                description = improvement.get(
                    "description",
                    ""
                )

                story.append(
                    Paragraph(
                        f"<b>{clean_text(title)}</b>",
                        normal_style
                    )
                )

                story.append(
                    Paragraph(
                        clean_text(description),
                        normal_style
                    )
                )

            else:

                story.append(
                    Paragraph(
                        f"- {clean_text(improvement)}",
                        normal_style
                    )
                )

    else:

        story.append(
            Paragraph(
                "No major improvement suggestions.",
                normal_style
            )
        )

    # ========================================================
    # FOOTER
    # ========================================================

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Generated by AI Resume Intelligence",
            ParagraphStyle(
                "Footer",
                parent=normal_style,
                alignment=TA_CENTER,
                fontSize=9
            )
        )
    )

    # ========================================================
    # BUILD PDF
    # ========================================================

    document.build(story)