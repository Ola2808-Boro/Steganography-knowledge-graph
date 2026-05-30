from transformers import T5Tokenizer, T5ForConditionalGeneration
import glob

def read_article():
    articles=glob.glob('C:/Users/aleks/OneDrive - PROFITIA Management Consultants Mazurowski, Turek spółka jawna/Pulpit/KRAI/Steganography-knowledge-graph/data/txt/*.txt')
    return articles

def summary():
    articles=read_article()
    model_name = "google/flan-t5-large"

    tokenizer = T5Tokenizer.from_pretrained(model_name)
    model = T5ForConditionalGeneration.from_pretrained(model_name)

    for article in articles[:1]:
        with open(article, "r", encoding="utf-8") as f:
            text = f.read()

        input_text = "summarize: " + text
        inputs = tokenizer.encode(
                input_text,
                return_tensors="pt",
                max_length=512,
                truncation=True
            )
        summary_ids = model.generate(
            inputs,
            max_length=1000,
            min_length=500,
            length_penalty=2.0,
            num_beams=4,
            early_stopping=True
        )
        summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
        with open('C:/Users/aleks/OneDrive - PROFITIA Management Consultants Mazurowski, Turek spółka jawna/Pulpit/KRAI/Steganography-knowledge-graph/datasummary.txt','w') as f:
            f.write(summary)

        print("Summary:", summary)

summary()