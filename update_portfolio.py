import os

PORTFOLIO_DRIVE_URL = os.getenv(
    "PORTFOLIO_DRIVE_URL",
    "https://drive.google.com/drive/folders/1SZH3tIW6aDTqwsx7QEhWSjD546H7q5TD",
)


def update_readme() -> None:
    """Reads README_template.md, inserts the Drive folder URL, and writes README.md."""
    with open("README_template.md", "r", encoding="utf-8") as template_file:
        content = template_file.read()

    content = content.replace("https://drive.google.com", PORTFOLIO_DRIVE_URL)

    with open("README.md", "w", encoding="utf-8") as readme_file:
        readme_file.write(content)

    print(f"Successfully updated README.md using {PORTFOLIO_DRIVE_URL}")


if __name__ == "__main__":
    update_readme()
