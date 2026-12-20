
import csv
import random
from pathlib import Path
from datetime import datetime, timedelta


# Fixed random seed for reproducible results
SEED = 42

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = PROJECT_ROOT / "data" / "synthetic"

# Fixed six-month date range for consistent results
START_DATE = datetime(2025, 1, 1, 0, 0, 0)
END_DATE = datetime(2025, 6, 30, 23, 59, 59)


# Available synthetic data
CITIES = [
    "Islamabad", "Rawalpindi", "Lahore",
    "Karachi", "Peshawar", "Faisalabad",
    "Multan", "Quetta"
]

SKILLS = [
    "Python", "python ", "PYTHON",
    "Java", "JavaScript", "Node.js", "NodeJS",
    "React", "ReactJS", "HTML", "CSS",
    "SQL", "MySQL", "PostgreSQL",
    "Machine Learning", "Deep Learning",
    "TensorFlow", "PyTorch", "Data Analysis",
    "Excel", "Git", "Docker", "AWS",
    "FastAPI", "Flask", "Django",
    "C++", "C#", "Communication"
]

JOB_TITLES = [
    "Python Developer",
    "AI Engineer",
    "Machine Learning Engineer",
    "Data Scientist",
    "Frontend Developer",
    "Backend Developer",
    "Full Stack Developer",
    "Data Analyst",
    "Software Engineer",
    "Junior Python Developer"
]


def random_date(rng, start, end):
    """Generate a random date between two dates."""
    difference = int((end - start).total_seconds())
    return start + timedelta(seconds=rng.randint(0, difference))


def generate_candidates(rng, count=300):
    """Generate synthetic candidate profiles."""

    candidates = []

    for i in range(1, count + 1):

        # Include fresh graduates and experienced candidates
        years_exp = rng.choices(
            range(0, 16),
            weights=[25, 15, 12, 10, 8, 7, 6, 5, 4, 3, 2, 2, 1, 1, 1, 1]
        )[0]

        # Some candidates have sparse skill profiles
        skill_count = rng.choices(
            [0, 1, 2, 3, 4, 5, 6, 7],
            weights=[5, 8, 12, 20, 20, 17, 12, 6]
        )[0]

        raw_skills = rng.sample(SKILLS, skill_count)

        resume_text = (
            f"Candidate has {years_exp} years of experience. "
            f"Skills include: {', '.join(raw_skills)}."
        )

        candidates.append({
            "candidate_id": f"CAND-{i:04d}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": "|".join(raw_skills),
            "resume_text": resume_text
        })

    return candidates


def generate_jobs(rng, count=60):
    """Generate synthetic job postings."""

    jobs = []

    for i in range(1, count + 1):

        required_count = rng.randint(2, 5)
        preferred_count = rng.randint(1, 4)

        required_skills = rng.sample(SKILLS, required_count)
        preferred_skills = rng.sample(SKILLS, preferred_count)

        jobs.append({
            "job_id": f"JOB-{i:04d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": "|".join(required_skills),
            "preferred_skills": "|".join(preferred_skills),
            "created_at": random_date(
                rng, START_DATE, END_DATE
            ).strftime("%Y-%m-%d %H:%M:%S")
        })

    return jobs


def generate_applications(
    rng,
    candidates,
    jobs,
    count=1200
):
    """Generate synthetic application outcomes."""

    applications = []

    # Create unique candidate-job pairs
    pairs = [
        (candidate["candidate_id"], job["job_id"])
        for candidate in candidates
        for job in jobs
    ]

    selected_pairs = rng.sample(pairs, count)

    for i, (candidate_id, job_id) in enumerate(selected_pairs):

        applied_at = random_date(
            rng, START_DATE, END_DATE
        )

        # Generate binary shortlist outcome
        shortlisted = rng.choices(
            [0, 1],
            weights=[70, 30]
        )[0]

        applications.append({
            "candidate_id": candidate_id,
            "job_id": job_id,
            "applied_at": applied_at.strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "shortlisted": shortlisted
        })

    # Ensure application timestamps span the complete six-month period
    applications[0]["applied_at"] = START_DATE.strftime(
        "%Y-%m-%d %H:%M:%S"
    )
    applications[-1]["applied_at"] = END_DATE.strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    return applications


def save_csv(data, filename):
    """Save generated data into a CSV file."""

    if not data:
        raise ValueError("Cannot save an empty dataset.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    file_path = OUTPUT_DIR / filename

    with open(
        file_path,
        mode="w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(data[0].keys()),
            lineterminator="\n"
        )

        writer.writeheader()
        writer.writerows(data)

    print(f"Generated: {file_path} ({len(data)} records)")


def generate_data(output_dir=None):
    """Generate all datasets with a fixed seed."""

    global OUTPUT_DIR

    if output_dir is not None:
        OUTPUT_DIR = Path(output_dir)

    rng = random.Random(SEED)

    print("Starting synthetic data generation...")

    candidates = generate_candidates(rng, 300)
    jobs = generate_jobs(rng, 60)
    applications = generate_applications(
        rng,
        candidates,
        jobs,
        1200
    )

    save_csv(candidates, "candidates.csv")
    save_csv(jobs, "jobs.csv")
    save_csv(applications, "applications.csv")

    print("\nData generation completed successfully!")
    print(f"Candidates: {len(candidates)}")
    print(f"Jobs: {len(jobs)}")
    print(f"Applications: {len(applications)}")


if __name__ == "__main__":
    generate_data()
