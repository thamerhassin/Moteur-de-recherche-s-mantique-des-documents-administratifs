import os
import pdfplumber
from docx import Document
os.environ["HF_HUB_OFFLINE"] = "1"

from sentence_transformers import SentenceTransformer, util

EXTENSIONS_ACCEPTEES = (".txt", ".pdf", ".docx")

"""Lit un fichier .txt et retourne tout son texte sous forme de chaîne"""
def lire_txt(chemin):
    with open(chemin, "r", encoding="utf-8") as fichier:
        return fichier.read()

"""Lit un fichier .pdf page par page et retourne tout son text."""
def lire_pdf(chemin):
    texte = ""
    with pdfplumber.open(chemin) as pdf:
        for page in pdf.pages:
            texte = texte + (page.extract_text() or "") + "\n"
    return texte

"""Lit un fichier Word (.docx) paragraphe par paragraphe et retourne tout son texte"""
def lire_docx(chemin):
    document = Document(chemin)
    texte = ""
    for paragraphe in document.paragraphs:
        texte = texte + paragraphe.text + "\n"
    return texte

"""Choisit la bonne fonction de lecture selon l'extension du fichier """
def lire_document(chemin):
    chemin_min = chemin.lower()
    if chemin_min.endswith(".txt"):
        return lire_txt(chemin)
    elif chemin_min.endswith(".pdf"):
        return lire_pdf(chemin)
    elif chemin_min.endswith(".docx"):
        return lire_docx(chemin)
    return ""

dossier = input("Entrez le chemin du dossier contenant vos documents : ")

if not os.path.isdir(dossier): # Vérifie que ce chemin existe et que c’est bien un dossier
    print("Dossier introuvable.")
else:
    Liste_noms_documents = []
    for nom_fichier in os.listdir(dossier): # Liste des noms de tout ce qui est dans le dossier.
        if nom_fichier.lower().endswith(EXTENSIONS_ACCEPTEES):
            print("Trouvé :", nom_fichier)
            Liste_noms_documents.append(nom_fichier)

    documents = {}
    for nom in Liste_noms_documents:
        chemin = os.path.join(dossier, nom)
        texte = lire_document(chemin)
        if texte.strip():
            documents[nom] = texte


    print(len(documents), "documents lus")
    for nom, texte in documents.items():
        print(nom, "->", texte[:80])

    modele = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

    noms = list(documents.keys())
    textes = list(documents.values())
    vecteurs_documents = modele.encode(textes)

    print("Embeddings calculés pour", len(noms), "documents")

    while True:
        question = input("\nVotre question (ou 'q' pour quitter) : ")
        if question == "q":
            break

        vecteur_question = modele.encode(question)
        scores = util.cos_sim(vecteur_question, vecteurs_documents)[0]

        # afficher les 3 meilleurs documents avec leur score.
        # Indice : sorted(zip(noms, scores), key=lambda x: x[1], reverse=True)
        # donne la liste triée du meilleur au moins bon.
        ...
    resultats = sorted(zip(noms, scores), key=lambda x: x[1], reverse=True)
    for nom, score in resultats[:3]:
        print(f"{score:.2f}  {nom}")










