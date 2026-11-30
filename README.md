# `Itemizer`

A FastAPI based HTTP-Service to manage and validate items using automatic incremental ID.
The goal of the project is to containerize the project using Docker and automatically deploy using CI/CD Pipelines.

## Project Structure

```text
itemizer/
├── .gitignore
├── README.md
├── pyproject.toml
└── itemizer
│       ├── __init__.py
│       └── cli
│           ├── __init__.py
│           └── main.py
└── tests
    └── test_itemizer.py
```