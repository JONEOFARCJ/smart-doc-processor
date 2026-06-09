
import fitz

def load_pdf(path):
    pdf=fitz.open(path)
    text=""
    for page in pdf:
        text+=page.get_text()
    return text
if __name__=="__main__":

    file="uploads/acme_corp_profile.pdf"
    text=load_pdf(file)

    print(text[:1000])