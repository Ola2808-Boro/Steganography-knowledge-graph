from gliner2 import GLiNER2 
import json
import glob
import time

def read_article():
    articles=glob.glob('KRAI/Steganography-knowledge-graph/data/txt/*.txt')
    return articles

def split_text(text, chunk_size=1000):
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]

def create_enetities():
    extractor = GLiNER2.from_pretrained("fastino/gliner2-base-v1", quantize=True)
    articles=read_article()
    with open('KRAI\Steganography-knowledge-graph\entities.json') as f:
            entities=json.load(f)
    for article in articles[:1]:
        point1 = time.perf_counter()
        with open(article,encoding='utf-8') as f:
            text = f.read()
        point2 = time.perf_counter()   
        print(f'Read article in {point2 - point1:0.4f} seconds') 
        chunks = split_text(text)

        all_entities = []
        for chunk in chunks:
            result = extractor.extract_entities(chunk, entities)
            print(result)
        all_entities.extend(result)
        # result = extractor.extract_entities(text, entities)
        # point3 = time.perf_counter() 
        # print(f'Creating entitites in {point3 - point3:0.4f} seconds') 
        # with open(f"{article.replace('.txt','.json').replace('txt','entities')}", "w") as f:
        #     json.dump(result, f,indent=12)
        point4 = time.perf_counter()
        print(f"End process in {point4 - point1:0.4f} seconds")
        # schema = (extractor.create_schema()
        # .entities(['authors','Article_title'])
        # .relations({
        #     "is_written_by": "Authors who wrote this article",
        #     "has_extraction_accuracy": "Extraction accuracy of presented method",
        # })
        # )

        # results = extractor.extract(article, schema)
        print(all_entities)
create_enetities()