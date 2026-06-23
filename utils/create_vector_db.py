import chromadb
import glob
import tiktoken
import logging
import ollama
import nltk
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)

from nltk.tokenize import sent_tokenize

logging.basicConfig(
     filename="prepare_data.log",
     encoding="utf-8",
     filemode="a",
     format="{asctime} - {levelname} - {message}",
     style="{",
    datefmt="%Y-%m-%d %H:%M",
    level=logging.INFO,
 )

DATASET_PATH = "C:/Users/aleks/OneDrive - PROFITIA Management Consultants Mazurowski, Turek spółka jawna/Pulpit/KRAI/Steganography-knowledge-graph/data/txt"


def read_files(path: str):
    articles = glob.glob(f"{path}/*.txt")
    return articles



def chunk_sentence_based(text,target_words=400, min_words=100):
    sentences = sent_tokenize(text)

    chunks = []
    current_chunk = []
    current_word_count = 0

    for sentence in sentences:
        sentence_words = len(sentence.split())
        if current_word_count > 0 and current_word_count + sentence_words > target_words:
            chunks.append(' '.join(current_chunk))
            current_chunk = [sentence]
            current_word_count = sentence_words
        else:
            current_chunk.append(sentence)
            current_word_count += sentence_words

    if current_chunk and current_word_count >= min_words:
        chunks.append(' '.join(current_chunk))

    return chunks

def chunk_text_fixed_tokens(text, chunk_size=512, overlap=100):
    encoding = tiktoken.get_encoding("cl100k_base")
    tokens = encoding.encode(text)

    chunks = []
    start_idx = 0

    while start_idx < len(tokens):
        end_idx = start_idx + chunk_size
        chunk_tokens = tokens[start_idx:end_idx]
        chunk_text = encoding.decode(chunk_tokens)
        chunks.append(chunk_text)
        start_idx += chunk_size - overlap
        if end_idx >= len(tokens):
            break
    return chunks


def create_chunks(option:str):
    all_chunks = []
    chunk_metadata = []
    articles = read_files(path=DATASET_PATH)
    for article in articles:
        print(f'Article: {article}')
        with open(article, "r", encoding="utf-8") as f:
            dataset = f.read()
        if option=='fixed-token':
            chunks = chunk_text_fixed_tokens(dataset)
        elif option=='sentence':
            chunks = chunk_sentence_based(dataset)
            
        for chunk_idx, chunk in enumerate(chunks):
            all_chunks.append(chunk)
            chunk_metadata.append(
              {
                        "title": article,
                        "chunk_index": chunk_idx,
                        "total_chunks": len(chunks),
                        "chunking_strategy": f"{option}",
                    }
            )
            print(f'Chunk idx: {chunk_idx}')
    return all_chunks, chunk_metadata


def generate_embedding(all_chunks: list):
    all_embeddings = []
    for chunk in all_chunks:
        embedding = ollama.embed(model="embeddinggemma", input=chunk)["embeddings"][0]
        all_embeddings.append(embedding)
    logging.info(f"Generated {len(all_embeddings)} embeddings")
    return all_embeddings


def create_vector_db(all_embedding, all_chunks, chunk_metadata,option):
    client = chromadb.PersistentClient(path="./chroma_db")
    try:
        client.delete_collection(name=f"{option}_chunks")
        print("Deleted existing collection")
    except:
        pass
    if option=='fixed-token':
          metadata={
            "description": "steganography papers chunked with fixed token windows",
            "chunking_strategy": "fixed_token_windows",
            "chunk_size": 512,
            "overlap": 100,
        }
    elif option=='sentence':
          metadata={
            "description": "steganography papers chunked with fixed token windows",
            "chunking_strategy": "sentence",
            "target_words":400, 
            "min_words":100
        }
    collection = client.create_collection(
        name=f"{option}_chunks",
        metadata=metadata,
    )
    ids = [f"chunk_{i}" for i in range(len(all_chunks))]

    logging.info(f"Inserting {len(all_chunks)} chunks into ChromaDB...")

    collection.add(
        ids=ids,
        embeddings=all_embedding,
        documents=all_chunks,
        metadatas=chunk_metadata,
    )

    logging.info(f" Collection contains {collection.count()} chunks")


def main(option:str):
    all_chunks, chunk_metadata = create_chunks(option=option)
    all_embedding = generate_embedding(
        all_chunks=all_chunks,
    )
    create_vector_db(
        all_embedding=all_embedding,
        all_chunks=all_chunks,
        chunk_metadata=chunk_metadata,
        option=option
    )

OPTION='sentence'
main(option=OPTION)