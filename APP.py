
from flask import Flask, render_template, request
from pdf import extract_text_from_pdf
from skill_extractor import extract_skills
from matches import calculate_match_score

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        resume = request.files.get("resume")
        job_description = request.form.get("job_description", "")

        if not resume or not resume.filename:
            return "Please upload a resume PDF."

        if not job_description.strip():
            return "Please enter a job description."

        # Extract text from resume
        resume_text = extract_text_from_pdf(resume)

        # Extract skills
        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_description)

        # Debugging information
        print("RESUME TEXT:", resume_text[:1000])
        print("RESUME SKILLS:", resume_skills)
        print("JOB SKILLS:", job_skills)

        # Find matching skills
        matched_skills = [
            skill for skill in resume_skills
            if skill in job_skills
        ]

        # Find missing skills
        missing_skills = [
            skill for skill in job_skills
            if skill not in resume_skills
        ]

        # Calculate score
        score = calculate_match_score(
            resume_text,
            job_description
        )

        return render_template(
            "result.html",
            score=score,
            matched_skills=matched_skills,
            missing_skills=missing_skills
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=False)
