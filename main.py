import os
import pdfplumber
import streamlit as st
from docx import Document
os.environ["HF_HUB_OFFLINE"] = "1"

from sentence_transformers import SentenceTransformer, util

EXTENSIONS_ACCEPTEES = (".txt", ".pdf", ".docx")


def lire_txt(chemin):
    """Lit un fichier .txt et retourne tout son texte sous forme de chaîne"""
    with open(chemin, "r", encoding="utf-8") as fichier:
        return fichier.read()


def lire_pdf(chemin):
    """Lit un fichier .pdf page par page et retourne tout son texte."""
    texte = ""
    with pdfplumber.open(chemin) as pdf:
        for page in pdf.pages:
            texte = texte + (page.extract_text() or "") + "\n"
    return texte


def lire_docx(chemin):
    """Lit un fichier Word (.docx) paragraphe par paragraphe et retourne tout son texte"""
    document = Document(chemin)
    texte = ""
    for paragraphe in document.paragraphs:
        texte = texte + paragraphe.text + "\n"
    return texte


def lire_document(chemin):
    """Choisit la bonne fonction de lecture selon l'extension du fichier"""
    chemin_min = chemin.lower()
    if chemin_min.endswith(".txt"):
        return lire_txt(chemin)
    elif chemin_min.endswith(".pdf"):
        return lire_pdf(chemin)
    elif chemin_min.endswith(".docx"):
        return lire_docx(chemin)
    return ""


# Le modèle est chargé une seule fois
@st.cache_resource
def charger_modele():
    return SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")


# Les documents d'un dossier sont lus et encodés une seule fois
@st.cache_resource
def preparer_documents(dossier):
    documents = {}
    for nom in os.listdir(dossier):
        if nom.lower().endswith(EXTENSIONS_ACCEPTEES):
            texte = lire_document(os.path.join(dossier, nom))
            if texte.strip():
                documents[nom] = texte

    noms = list(documents.keys())
    textes = list(documents.values())
    vecteurs_documents = charger_modele().encode(textes)
    return documents, noms, vecteurs_documents


st.title("Moteur de recherche sémantique des documents administratifs")

dossier = st.text_input("Entrez le chemin du dossier contenant vos documents :")

if dossier:
    if not os.path.isdir(dossier):
        st.error("Dossier introuvable.")
    else:
        documents, noms, vecteurs_documents = preparer_documents(dossier)
        st.success(f"{len(documents)} documents lus, embeddings calculés.")

        with st.expander("Voir les documents lus"):
            for nom, texte in documents.items():
                st.text(f"{nom} -> {texte[:80]}")

        question = st.text_input("Votre question :")

        if question:
            vecteur_question = charger_modele().encode(question)
            scores = util.cos_sim(vecteur_question, vecteurs_documents)[0]
            resultats = sorted(zip(noms, scores), key=lambda x: x[1], reverse=True)

            for nom, score in resultats[:3]:
                st.text(f"{float(score):.2f}  {nom}")
