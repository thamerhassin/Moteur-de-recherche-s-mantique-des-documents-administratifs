# Moteur de recherche sémantique des documents administratifs

Recherche des documents selon leur **signification**, et pas seulement selon des mots-clés.

## Installation

```bash
pip install -r requirements.txt
```

Bibliothèques : streamlit, sentence-transformers, pdfplumber, python-docx, faiss-cpu, pandas.

Le code force le mode hors ligne (`HF_HUB_OFFLINE`). Au premier lancement sur une nouvelle machine, si le modèle n’est pas encore téléchargé, mettre cette ligne en commentaire et se connecter à Internet.

## Lancement

```bash
python -m streamlit run app_v2.py
```

Saisir ensuite le chemin du dossier contenant les documents (`.txt`, `.pdf`, `.docx`).

## Fonctionnement

1. Lecture et nettoyage des textes.
2. Découpage en passages de 80 mots, avec un chevauchement de 20 mots.
3. Calcul des embeddings avec `paraphrase-multilingual-MiniLM-L12-v2`.
4. Indexation avec FAISS (similarité cosinus).
5. Affichage des 5 meilleurs documents : titre, score et extrait.

## Corpus

20 passages administratifs **fictifs et simplifiés**, avec leurs métadonnées dans `metadata.csv` (fichier, titre, catégorie, source). Ils ne constituent pas des informations officielles.

## Évaluation

L’onglet **Comparaison** teste 10 requêtes avec la recherche sémantique et la recherche par mots-clés (rang du document attendu, Top-1 et Top-5).

## Limites

- Les PDF scannés (images) ne sont pas lus.
- Les négations peuvent être mal comprises.
- L’évaluation porte sur un petit corpus et seulement 10 requêtes.


Auteurs : 
Hassin Thamer
Jridi Mohamed Zakaria
