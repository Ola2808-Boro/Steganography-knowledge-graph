from gliner2 import GLiNER2 
import json
import glob


def read_article():
    """
    Reads all .txt articles from a predefined directory.

    Args:
        None

    Returns:
        list[str]: List of file paths to .txt articles
    """
    articles=glob.glob('KRAI/Steganography-knowledge-graph/data/txt/*.txt')
    return articles

def split_text(text, chunk_size=1000):
    """
    Splits input text into fixed-size character chunks.

    Args:
        text (str): Input text to be split
        chunk_size (int): Maximum size of each chunk (in characters)

    Returns:
        list[str]: List of text chunks
    """
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]

def create_enetities():
    """
    Extracts named entities from text articles using GLiNER2 model.

    The function:
    - Loads pretrained GLiNER2 model
    - Reads entity labels from JSON file
    - Splits articles into chunks
    - Extracts entities from each chunk

    Args:
        None

    Returns:
        list[list[dict]]: Extracted entities per chunk (currently printed, not returned)
    """
    extractor = GLiNER2.from_pretrained("fastino/gliner2-base-v1", quantize=True)
    articles=read_article()
    with open('KRAI\Steganography-knowledge-graph\entities.json') as f:
            entities=json.load(f)
    for article in articles[:1]:
        with open(article,encoding='utf-8') as f:
            text = f.read()
  
        chunks = split_text(text)
        all_entities = []
        for chunk in chunks:
            result = extractor.extract_entities(chunk, entities)
            print(result)
        all_entities.extend(result)

create_enetities()