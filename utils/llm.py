import ollama
import glob
import re
import csv
import os
import chromadb





questions = [
    {
        "id": "authors",
        "text": (
            "Extract the authors of the paper. "
            "Return only the author names exactly as written in the paper."
        ),
    },
    {
        "id": "affiliations",
        "text": (
            "Extract the institutional affiliations of the authors. "
            "Affiliations are usually located directly below or near the author names "
            "on the first page of the paper. "
            "Look for department, faculty, school, university, institute, laboratory, "
            "company, or research center names. "
            "Return only the affiliation names."
        ),
    },
    {
        "id": "publication_date",
        "text": (
            "Extract the publication date of the paper. "
            "Prefer the published online date; if unavailable, use the accepted date "
            "or first online date. "
            "Return at least the year and month if available."
        ),
    },
    {
        "id": "venue",
        "text": (
            "Extract the publication venue of the paper. "
            "Look for journal, conference, proceedings, workshop, article source, "
            "or transaction names. "
            "Return only the venue name."
        ),
    },
    {
        "id": "model",
        "text": (
            "Extract the proposed model, method, framework, or architecture described "
            "in the paper. "
            "Return the main model or method name."
        ),
    },
    {
        "id": "datasets",
        "text": (
               "Extract only the datasets used in the experiments described in the paper. "
                "Datasets are usually mentioned in the experimental setup, training, evaluation, testing, or results sections. "
                "Do NOT extract author names, affiliations, institutions, or citations. "
                "For each dataset, specify whether it was used for training, validation, testing, evaluation, or cover/stego experiments. "
                "Return only dataset names together with their roles."
        ),
    },
    {
        "id": "psnr",
        "text": (
            "PSNR values are usually reported in experimental results sections "
            "or in tables comparing cover and stego images (e.g., Table 1, Table 2). "
            "Look for values in dB and extract the reported results."
        ),
    },
    {
        "id": "ssim",
        "text": (
           "SSIM values are usually reported in experimental results sections "
            "or tables describing image quality metrics (e.g., Table 1, Table 2). "
            "Look for values close to 1.0."
        ),
    },
    {
        "id": "steganalysis",
        "text": (
            "Extract the steganalysis methods, steganalyzers, or detection models used in the paper. "
            "Also extract the corresponding detection rate, classification accuracy, "
            "AUC, error rate, or other reported performance values. "
            "Return the method names together with the reported results."
        ),
    },
    {
        "id": "extraction_accuracy",
        "text": (
            "Extract the reported message extraction accuracy results. "
            "Look for accuracy, BER, bit error rate, recovery rate, decoding accuracymor success rate metrics. "
            "Extraction accuracy (or BER, decoding accuracy) is usually reported in tables or experimental results sections describing message recovery performance."
        ),
    },
    {
        "id": "weaknesses",
        "text": (
            "Extract the limitations, weaknesses, or drawbacks stated by the authors of the paper."
        ),
    },
    {
        "id": "strengths",
        "text": (
            "Extract the strengths, advantages, contributions, or benefits stated by "
            "the authors of the paper."
        ),
    },
    {
        "id": "doi",
        "text": (
            "Extract the DOI of the paper. "
            "Return only the DOI in the standard format beginning with '10.'."
        ),
    },
]


DATASET_PATH = "C:/Users/aleks/OneDrive - PROFITIA Management Consultants Mazurowski, Turek spółka jawna/Pulpit/KRAI/Steganography-knowledge-graph/data/txt"


def read_files(path: str):
    articles = glob.glob(f"{path}/*.txt")
    return articles


def safe_filename(text):
    text = re.sub(r'[<>:"/\\|?*]', "_", text)
    text = re.sub(r"\s+", "_", text)
    return text


def create_answers():
    articles=read_files(path=DATASET_PATH)
    client = chromadb.PersistentClient(path="./chroma_db")
    collection = client.get_collection(name="sentence_chunks")
    print(collection)

    for article in articles:

        for question in questions:
            print(f"Question: {question}")
            specified_question = f"{question['text']}"
            print(f"Article: {article}, question: {specified_question}")

            query_embedding = ollama.embed(
                model="embeddinggemma",
                input=specified_question
            )["embeddings"][0]

            results = collection.query(
                query_embeddings=[query_embedding],
                n_results=4,
                where={"title": article}
            )

            try:
                instruction_prompt = f"""
                    You are a the best research assistant for steganography scientific papers on this earth.

                    Extract ONLY the answer to the question using the provided context.

                    Return ONLY the answer value! Return answers as string

                    Rules:
                    - If unknown, return ONLY null
                    - Do NOT add explanations
                    - Do NOT add JSON
                    - Do NOT add extra text
                    {'\n\n'.join([result[0] for result in results['documents']])}
                    """
                user_prompt = f"""
                    Article title: {article}.
                    {specified_question} {article}.
                    Return only the answer.
                    """
    
                stream = ollama.chat(
                    model='gemma3',
                    messages=[
                        {"role": "system", "content": instruction_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                    stream=True,
                )
                path = "KRAI/Steganography-knowledge-graph/data/answers.csv"

                fieldnames = ["article", "question_id", "answer"]
                file_exists = os.path.isfile(path)
                with open(path, "a+", newline="", encoding="utf-8") as f:
                    writer = csv.DictWriter(f, fieldnames=fieldnames)
                    if not file_exists:
                        writer.writeheader()

                    content_txt = ""
                    for chunk in stream:

                        content_txt += chunk["message"]["content"]

                    print("Answer", content_txt)
                    content_txt = content_txt.replace("\n", " ").strip()
                    row = {
                        "article": article.split('txt')[1][1:-4],
                        "question_id": question["id"],
                        "answer": content_txt,
                    }
                    writer.writerow(row)
            except Exception as e:
                print(f'Problem with {article}')


create_answers()
