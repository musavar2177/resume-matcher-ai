
# Resume Matcher AI

An AI-powered resume matching project designed to
match candidates with suitable job opportunities.

## Week 1: Repository Bootstrap

### Synthetic Data Generator

The project includes a synthetic data generator
that produces:

- 300 synthetic candidates
- 60 job postings
- 1,200 application outcomes

### Features

- Fixed random seed for reproducibility.
- Mixed casing and skill aliases.
- Sparse candidate profiles.
- Fresh graduate profiles.
- Six months of application timestamps.
- CSV-based data storage.

### Project Structure

```text
resume-matcher-ai/
├── src/
│   └── matcher/
│       ├── __init__.py
│       └── data_gen.py
├── tests/
│   └── test_data_gen.py
├── data/
│   └── synthetic/
├── requirements.txt
├── .env.example
└── README.md
```

## How to Run

Generate synthetic datasets:

```bash
python src/matcher/data_gen.py
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

## Generated Files

The following files are saved in data/synthetic/:

- candidates.csv
- jobs.csv
- applications.csv
