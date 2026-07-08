import os
import pickle
import faiss
import numpy as np
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

# ==========================
# CONFIGURACIÓN
# ==========================

CARPETA_DOCUMENTOS = "documentos"
CARPETA_INDICE = "indice"

MODELO = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"

# ==========================
# CARGAR MODELO
# ==========================

print("📚 Cargando modelo...")

modelo = SentenceTransformer(MODELO)

print("✅ Modelo cargado")

# ==========================
# LEER PDF
# ==========================

fragmentos = []

for archivo in os.listdir(CARPETA_DOCUMENTOS):

    if not archivo.endswith(".pdf"):
        continue

    print(f"Leyendo {archivo}")

    pdf = PdfReader(os.path.join(CARPETA_DOCUMENTOS, archivo))

    for pagina in pdf.pages:

        texto = pagina.extract_text()

        if texto:

            fragmentos.append({
                "documento": archivo,
                "texto": texto
            })

print(f"\nFragmentos encontrados: {len(fragmentos)}")

# ==========================
# CREAR EMBEDDINGS
# ==========================

textos = [f["texto"] for f in fragmentos]

embeddings = modelo.encode(
    textos,
    convert_to_numpy=True,
    normalize_embeddings=True,
    show_progress_bar=True
)

# ==========================
# CREAR ÍNDICE FAISS
# ==========================

dimension = embeddings.shape[1]

indice = faiss.IndexFlatIP(dimension)

indice.add(np.array(embeddings, dtype=np.float32))

os.makedirs(CARPETA_INDICE, exist_ok=True)

faiss.write_index(indice, os.path.join(CARPETA_INDICE, "index.faiss"))

with open(os.path.join(CARPETA_INDICE, "documentos.pkl"), "wb") as f:
    pickle.dump(fragmentos, f)

print("\n✅ Vectorización terminada.")