import pdfplumber
import glob
import logging
logging.basicConfig(
     filename="prepare_data.log",
     encoding="utf-8",
     filemode="w",
     format="{asctime} - {levelname} - {message}",
     style="{",
    datefmt="%Y-%m-%d %H:%M",
    level=logging.INFO,
 )
def read_pdf_files(pdf_dir:str)->list:
    pdf_files=glob.glob(f'{pdf_dir}/*.pdf')
    return pdf_files

def convert_pdf_to_txt(pdf_file:str):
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
    
def convert_pdfs(pdf_dir:str):
   pdf_files=read_pdf_files(pdf_dir=pdf_dir)
   for pdf_file in pdf_files:
    convert_pdf_to_txt(pdf_file=pdf_file)


pdf_dir=''
convert_pdfs(pdf_dir=pdf_dir)