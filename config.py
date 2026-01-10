import os

# Base project directory (local)
BASE_DIR = r"C:\Users\Or Chen\Desktop\Thesis\agri_rag_project"

DATA_DIR = os.path.join(BASE_DIR, "mop_data")
PDF_DIR = os.path.join(DATA_DIR, "pdfs")
TEXT_DIR = os.path.join(DATA_DIR, "texts")

BASE_URL = "https://mopdarom.org.il"
LIST_URL = BASE_URL + "/%d7%93%d7%95%d7%97%d7%95%d7%aa-%d7%9e%d7%a7%d7%a6%d7%95%d7%a2%d7%99%d7%99%d7%9d/"
