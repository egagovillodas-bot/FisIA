import faiss
import pickle
from sentence_transformers import SentenceTransformer

# ==========================================
# MODELO DE EMBEDDINGS
# ==========================================

MODELO = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"

modelo = SentenceTransformer(MODELO)

# ==========================================
# CARGAR ÍNDICE
# ==========================================

indice = faiss.read_index("indice/index.faiss")

with open("indice/documentos.pkl", "rb") as f:
    fragmentos = pickle.load(f)

# ==========================================
# BUSCAR CONTEXTO
# ==========================================

def buscar_contexto(pregunta, k=2):

    embedding = modelo.encode(
        [pregunta],
        normalize_embeddings=True
    )

    _, indices = indice.search(embedding, k)

    contexto = ""

    for numero, i in enumerate(indices[0], start=1):

        if i == -1:
            continue

        contexto += f"\n\n========== Fragmento {numero} ==========\n\n"

        contexto += fragmentos[i]["texto"]

    return contexto


# ==========================================
# PRUEBA
# ==========================================

if __name__ == "__main__":

    while True:

        pregunta = input("\nPregunta: ")

        if pregunta.lower() == "salir":
            break

        print(buscar_contexto(pregunta))