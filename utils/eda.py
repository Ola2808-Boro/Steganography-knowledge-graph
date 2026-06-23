import pandas as pd
import glob


articles=glob.glob('KRAI/Steganography-knowledge-graph/knowledge_graph/*.csv')
for article in articles:
    if 'paper.csv' not in article:
        data=pd.read_csv(article,header=1)
        property=data.iloc[:,1]
        property_unique=property.unique()
        print(f'Article: {article}')
        print(f'All property: {len(property.index)}, unique: {len(property_unique)}')