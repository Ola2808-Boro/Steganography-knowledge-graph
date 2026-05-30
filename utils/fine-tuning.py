import json
from pathlib import Path

from gliner2 import GLiNER2
from gliner2.training.data import InputExample
from gliner2.training.trainer import GLiNER2Trainer, TrainingConfig


ENTITY_DESCRIPTIONS = {
    "ARTICLE_TITLE": "Title of the steganography paper.",
    "PUBLICATION_DATE": "Publication date of the paper.",
    "ARCHITECTURE_COMPONENT": "Model components such as encoder, decoder, generator, discriminator, CNN, ResNet, or attention modules.",
    "METHOD_ROLE": "What the proposed method does, for example embedding a secret image or generating a stego object.",
    "DATASET_NAME": "Dataset names used for training, validation, or testing.",
    "SHARED_ELEMENT": "Information shared between sender and receiver, such as private key or chaotic map parameters.",
    "EMBEDDING_LOCATION": "Where the secret is embedded, such as DCT coefficients, pixels, or frequency coefficients.",
    "STEGANOGRAPHIC_TERM": "Common steganography vocabulary such as cover image, secret image, stego image, or DCT coefficients.",
    "METRIC_NAME": "Metric names such as PSNR, SSIM, LPIPS, BER, or ACC.",
    "METRIC_VALUE": "Numeric metric values or reported scores.",
    "STEGANALYSIS_MODEL": "A steganalysis or detection model such as XuNet or SRNet.",
    "LIMITATION": "Limitations, weaknesses, or failure cases described by the paper.",
}

def load_examples_from_span_jsonl(path: str):
    examples = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            text = row["text"]

            grouped = {}
            for ent in row["entities"]:
                mention = text[ent["start"]:ent["end"]]
                grouped.setdefault(ent["label"], [])
                if mention not in grouped[ent["label"]]:
                    grouped[ent["label"]].append(mention)

            desc = {label: ENTITY_DESCRIPTIONS.get(label, "") for label in grouped}
            examples.append(
                InputExample(
                    text=text,
                    entities=grouped,
                    entity_descriptions=desc
                )
            )
    return examples


train_examples = load_examples_from_span_jsonl("C:/Users/aleks/OneDrive - PROFITIA Management Consultants Mazurowski, Turek spółka jawna/Pulpit/KRAI/Steganography-knowledge-graph/data/train.jsonl")
val_examples = load_examples_from_span_jsonl("C:/Users/aleks/OneDrive - PROFITIA Management Consultants Mazurowski, Turek spółka jawna/Pulpit/KRAI/Steganography-knowledge-graph/data/val.jsonl")

model = GLiNER2.from_pretrained("fastino/gliner2-base-v1")

config = TrainingConfig(
    output_dir="C:/Users/aleks/OneDrive - PROFITIA Management Consultants Mazurowski, Turek spółka jawna/Pulpit/KRAI/Steganography-knowledge-graph/data/model",
    num_epochs=10,
    batch_size=8,
    encoder_lr=1e-5,
    task_lr=5e-4,
    use_lora=True,
    lora_r=16,              # Rank (higher = more params, better approximation)
    lora_alpha=32,          # Scaling factor (typically 2*r)
    lora_dropout=0.1,       # Dropout for regularization
    lora_target_modules=["encoder"],  # All encoder layers (query, key, value, dense)
    save_adapter_only=True, #
)

trainer = GLiNER2Trainer(model, config)
trainer.train(train_data=train_examples, eval_data=val_examples)