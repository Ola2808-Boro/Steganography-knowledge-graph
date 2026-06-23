import os
import pathlib
import pandas as pd

ROOT_PATH = r"C:/Users/aleks/OneDrive - PROFITIA Management Consultants Mazurowski, Turek spółka jawna/Pulpit/KRAI/Steganography-knowledge-graph/knowledge_graph"
ANSWERS_PATH = r"C:/Users/aleks/OneDrive - PROFITIA Management Consultants Mazurowski, Turek spółka jawna/Pulpit/KRAI/Steganography-knowledge-graph/data/answers.csv"


def is_missing(value):
    return pd.isna(value) or str(value).strip() == "" or str(value).strip().lower() == "nan"


def parse_value(value):
    if is_missing(value):
        return None

    value = str(value).strip()

    if ";" in value:
        items = [x.strip() for x in value.split(";")]
        items = [x for x in items if x]
        return items if items else None
    elif "," in value:
        items = [x.strip() for x in value.split(",")]
        items = [x for x in items if x]
        return items if items else None

    return value


def validate_numeric(value):

    if is_missing(value):
        return None

    try:
        return float(str(value).replace(",", ".").strip())
    except ValueError:
        return None


def validate_doi(value):

    if is_missing(value):
        return None

    value = str(value).strip()
    if value.startswith("10.") or value.startswith("https://doi.org/"):
        return value

    return None


def validate_text(value):

    if is_missing(value):
        return None
    return str(value).strip()


def append_row_csv(file_path, row_dict, columns):

    file_exists = os.path.exists(file_path)
    df = pd.DataFrame([row_dict], columns=columns)
    df.to_csv(
        file_path,
        mode="a",
        header=not file_exists,
        index=False,
        encoding="utf-8"
    )


def save_simple_value(file_path, columns, row_dict):
    append_row_csv(file_path, row_dict, columns)


def read_answers():
    root = pathlib.Path(ROOT_PATH)
    root.mkdir(parents=True, exist_ok=True)

    data = pd.read_csv(ANSWERS_PATH, encoding="utf-8")
    data_pivoted=data.pivot(index='article',columns='property',values='answer')
    id=0
    for idx, row in data_pivoted.iterrows():
        print(idx)
        article = validate_text(idx)
        article_id = f"P_{id}"
        id+=1
        authors = parse_value(row.get("authors"))
        affiliations = parse_value(row.get("affiliations"))
        publication_date = validate_text(row.get("publication_date"))
        venue = validate_text(row.get("venue"))
        model = parse_value(row.get("model"))
        datasets = parse_value(row.get("datasets"))
        psnr = validate_numeric(row.get("psnr"))
        ssim = validate_numeric(row.get("ssim"))
        steganalysis = parse_value(row.get("steganalysis"))
        extraction_accuracy = validate_numeric(row.get("extraction_accurac"))
        weaknesses = validate_text(row.get("weaknesses"))
        strengths = validate_text(row.get("strengths"))
        doi = validate_doi(row.get("doi"))
        print({
                "article_id": article_id,
                "article": article,
                "publication_date": publication_date,
                "psnr": psnr,
                "ssim": ssim,
                "extraction_accuracy": extraction_accuracy,
                "weaknesses": weaknesses,
                "strength": strengths,
                "doi": doi,
                "venu":venue
            })
        papers_path = str(root/"papers.csv")
        save_simple_value(
            papers_path,
            ["article_id", "article", "publication_date", "psnr", "ssim", "extraction_accuracy", "weaknesses", "strength", "doi","venue"],
            {
                "article_id": article_id,
                "article": article,
                "publication_date": publication_date,
                "psnr": psnr,
                "ssim": ssim,
                "extraction_accuracy": extraction_accuracy,
                "weaknesses": weaknesses,
                "strength": strengths,
                "doi": doi,
                "venu":venue
            }
        )

        authors_path = str(root / "authors.csv")
        if isinstance(authors, list):
            for author in authors:
                save_simple_value(
                    authors_path,
                    ["article_id", "author"],
                    {
                        "article_id": article_id,
                        "author": validate_text(author),
                    }
                )
        elif authors is not None:
            save_simple_value(
                authors_path,
                ["article_id", "author"],
                {
                    "article_id": article_id,
                    "author": validate_text(authors),
                }
            )


        affiliations_path = str(root / "affiliations.csv")
        if isinstance(affiliations, list):
            for affiliation in affiliations:
                save_simple_value(
                    affiliations_path,
                    ["article_id", "affiliation"],
                    {
                        "article_id": article_id,
                        "affiliation": validate_text(affiliation),
                    }
                )
        elif affiliations is not None:
            save_simple_value(
                affiliations_path,
                ["article_id", "affiliation"],
                {
                    "article_id": article_id,
                    "affiliation": validate_text(affiliations),
                }
            )


        dataset_path = str(root / "dataset.csv")
        if isinstance(datasets, list):
            for dataset in datasets:
                save_simple_value(
                    dataset_path,
                    ["article_id", "dataset"],
                    {
                        "article_id": article_id,
                        "dataset": validate_text(dataset),
                    }
                )
        elif datasets is not None:
            save_simple_value(
                dataset_path,
                ["article_id", "dataset"],
                {
                    "article_id": article_id,
                    "dataset": validate_text(datasets),
                }
            )

        model_path = str(root / "model.csv")
        if isinstance(model, list):
            for m in model:
                save_simple_value(
                    model_path,
                    ["article_id", "model"],
                    {
                        "article_id": article_id,
                        "model": validate_text(m),
                    }
                )
        elif model is not None:
            save_simple_value(
                model_path,
                ["article_id", "model"],
                {
                    "article_id": article_id,
                    "model": validate_text(model),
                }
            )

        steganalysis_path = str(root / "steganalysis.csv")
        if isinstance(steganalysis, list):
            for method in steganalysis:
                save_simple_value(
                    steganalysis_path,
                    ["article_id", "steganalysis"],
                    {
                        "article_id": article_id,
                        "steganalysis": validate_text(method),
                    }
                )
        elif steganalysis is not None:
            save_simple_value(
                steganalysis_path,
                ["article_id", "steganalysis"],
                {
                    "article_id": article_id,
                    "steganalysis": validate_text(steganalysis),
                }
            )



read_answers()