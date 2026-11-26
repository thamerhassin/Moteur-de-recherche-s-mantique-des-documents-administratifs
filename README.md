# Moteur-de-recherche-s-mantique-des-documents-administratifs

Projet d'intelligence artificielle (Sujet 10) : rechercher des documents selon leur **signification**
et non uniquement selon des mots-clés.

> Exemple : la requête « documents nécessaires pour créer une entreprise » doit retrouver les documents
> qui traitent de la création d'une société, même s'ils n'utilisent pas exactement ces mots.

**Techniques utilisées :** embeddings de phrases (SentenceTransformers) et recherche vectorielle par similarité cosinus.

---

## 1. Principe de fonctionnement

```
Dossier de documents (.txt, .pdf, .docx)
        │  extraction du texte
        ▼
Textes bruts ──► Embeddings (modèle multilingue, vecteurs de dimension 384)
                                      │
Question de l'utilisateur ──► Embedding de la question
                                      │
                      Similarité cosinus question / documents
                                      │
                                      ▼
                 Documents classés du plus proche au moins proche
```

1. **Lecture** : le programme parcourt un dossier et lit chaque fichier `.txt`, `.pdf` (pdfplumber) ou `.docx` (python-docx).
2. **Vectorisation** : chaque document est transformé en vecteur avec le modèle
   `paraphrase-multilingual-MiniLM-L12-v2`, qui comprend le français.
3. **Requête** : la question de l'utilisateur est transformée en vecteur avec le même modèle.
4. **Comparaison** : la similarité cosinus (`util.cos_sim`) mesure la proximité de sens entre la question et chaque document.
5. **Affichage** : les documents sont triés par score décroissant (les 3 meilleurs sont affichés).

## 2. Fonctionnalités actuelles

- Lecture de documents aux formats `.txt`, `.pdf` et `.docx`
- Interface en ligne de commande : saisie du dossier puis questions en boucle (`q` pour quitter)
- Recherche sémantique multilingue (français inclus)
- Affichage du score de similarité et du nom du document

## 3. Structure du dépôt

```
.
├── moteur de recherche sématique des documents administratifs.py   # programme principal
├── requirements.txt                                                # dépendances Python
└── README.md                                                       # documentation
```

## 4. Installation

Prérequis : Python 3.10 à 3.12 (recommandé), pip, et une connexion Internet au premier lancement
(téléchargement du modèle, environ 470 Mo).

```bash
git clone <url-du-depot>
cd <nom-du-depot>

python -m venv .venv
# Windows (PowerShell) :
.venv\Scripts\Activate.ps1
# macOS / Linux :
# source .venv/bin/activate

python -m pip install -r requirements.txt
```

## 5. Utilisation

```bash
python "moteur de recherche sématique des documents administratifs.py"
```

Le programme demande :

1. le chemin du dossier contenant les documents à indexer ;
2. une question (par exemple « mécanique automobile »), puis affiche les documents les plus proches ;
3. `q` pour quitter.

Format de l'affichage (les scores sont des valeurs de similarité cosinus entre -1 et 1) :

```
Votre question (ou 'q' pour quitter) : automobile
0.xx  Mécanique automobile.txt
0.xx  Mécanique industrielle.txt
0.xx  Mécanique classique.txt
```

### Remarque sur le mode hors ligne

Le script active `HF_HUB_OFFLINE = "1"`, ce qui empêche tout accès à Internet.
**Au tout premier lancement**, il faut mettre cette ligne en commentaire pour télécharger le modèle.
Ensuite, le modèle est en cache local et la ligne peut être réactivée.

## 6. Limites connues et perspectives

Cette version est un prototype de recherche sémantique. Par rapport au cahier des charges du sujet,
les évolutions prévues sont :

| Élément du sujet | État |
|---|---|
| Lecture et extraction du texte (txt, pdf, docx) | Réalisé |
| Calcul des embeddings | Réalisé |
| Top-k résultats avec score de similarité | Réalisé (Top-3, extensible à Top-5) |
| Index vectoriel FAISS ou ChromaDB | À faire (actuellement comparaison directe par `cos_sim`) |
| Corpus de 20 documents avec métadonnées | À faire |
| Extrait pertinent par résultat | À faire |
| Comparaison avec une recherche par mots-clés (10 requêtes) | À faire |
| Interface Streamlit | À faire |

Limites techniques actuelles : chaque document est encodé en un seul vecteur (les longs documents sont tronqués par le modèle,
environ 128 tokens), et l'index est recalculé à chaque lancement. Un découpage des documents en passages améliorerait la précision.

## 7. Technologies

- [sentence-transformers](https://www.sbert.net/) : embeddings et similarité cosinus
- [pdfplumber](https://github.com/jsvine/pdfplumber) : extraction de texte des PDF
- [python-docx](https://python-docx.readthedocs.io/) : lecture des fichiers Word

## 8. Auteur

Nom Prénom : _à compléter_
Formation / Module : _à compléter_
Encadrant : _à compléter_
