import pdfplumber
import glob
import logging
from docling.document_converter import DocumentConverter
from liteparse import LiteParse


logging.basicConfig(
     filename="prepare_data.log",
     encoding="utf-8",
     filemode="a",
     format="{asctime} - {levelname} - {message}",
     style="{",
    datefmt="%Y-%m-%d %H:%M",
    level=logging.INFO,
 )



def read_pdf_files(pdf_dir:str)->list:
    """
    Reads all PDF files from a given directory.

    Args:
        pdf_dir (str): Path to the directory containing PDF files.

    Returns:
        list: List of PDF file paths.
    """
    pdf_files=glob.glob(f'{pdf_dir}/*.pdf')
    return pdf_files

def convert_pdf_docling(pdf_file:str):
    """
    Converts a PDF file to text using Docling and saves the result as a .txt file.

    Args:
        pdf_file (str): Path to the PDF file.

    Returns:
        None
    """
    try:
        converter = DocumentConverter()
        result = converter.convert(pdf_file)
        text_str=result.document.export_to_markdown()
        path=pdf_file.replace('pdf','txt')
        logging.info(f'Path: {path}')
        with open(f'{path}','w',encoding='utf-8') as txt:
            txt.write(text_str)
        logging.info(f'Convert pdf: {pdf_file}')
    except Exception as e:
        logging.error(f"Problem with {pdf_file}: {e}")
    finally:
        logging.info(f'End process for pdf: {pdf_file}')

def convert_pdf_liteparse(pdf_file:str):
    """
    Converts a PDF file to text using LiteParse and saves the result as a .txt file.

    Args:
        pdf_file (str): Path to the PDF file.

    Returns:
        None
    """
    try:
        parser = LiteParse()
        result = parser.parse(pdf_file)
        path=pdf_file.replace('pdf','txt')
        logging.info(f'Path: {path}')
        print(f'Path:{path}')
        with open(f'{path}','w',encoding='utf-8') as txt:
            txt.write(result.text)

        logging.info(f'Convert pdf: {pdf_file}')
    except Exception as e:
        logging.error(f"Problem with {pdf_file}: {e}")
    finally:
        logging.info(f'End process for pdf: {pdf_file}')


def convert_pdf_to_txt(pdf_file:str):
    """
    Converts a PDF file to text using pdfplumber and saves the result as a .txt file.

    Args:
        pdf_file (str): Path to the PDF file.

    Returns:
        None
    """
    try:
        with pdfplumber.open(pdf_file) as pdf:
            path=pdf_file.replace('pdf','txt')
            logging.info(f'Path: {path}')
            with open(f'{path}','w',encoding='utf-8') as txt:
                for page in pdf.pages:
                    print(page)
                    t = page.extract_text()
                    if t:
                        txt.write(t + '\n')
        logging.info(f'Convert pdf: {pdf_file}')
    except Exception as e:
        logging.error(f"Problem with {pdf_file}: {e}")
    finally:
        logging.info(f'End process for pdf: {pdf_file}')
    
def convert_pdfs(pdf_dir:str,option:str):
   pdf_files=read_pdf_files(pdf_dir=pdf_dir)
   for pdf_file in pdf_files:
    if option=='pdfplumber':
        convert_pdf_to_txt(pdf_file=pdf_file)
    elif option=='liteparse':
        convert_pdf_liteparse(pdf_file=pdf_file)
    else:
        convert_pdf_docling(pdf_file=pdf_file)



pdf_dir='KRAI/Steganography-knowledge-graph/data/pdf'
convert_pdfs(pdf_dir=pdf_dir,option='liteparse')