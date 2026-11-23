import json

from langchain_community.vectorstores import FAISS
from langchain_community.vectorstores.utils import DistanceStrategy
from langchain_huggingface import HuggingFaceEmbeddings
from transformers import AutoTokenizer

MODEL = "BAAI/bge-small-en-v1.5"
MAX_TOKENS = 512
PIECE_TOKENS = 510
OVERLAP = 50


def split_into_pieces(text, tokenizer):
    encoding = tokenizer(
        text, add_special_tokens=False, return_offsets_mapping=True, verbose=False
    )

    offsets = encoding["offset_mapping"]
    words = encoding.word_ids()

    if len(offsets) <= PIECE_TOKENS:
        return [text]

    pieces = []
    start = 0

    while True:
        end = start + PIECE_TOKENS

        if end >= len(offsets):
            pieces.append(text[offsets[start][0] :])
            return pieces

        while words[end] == words[end - 1]:
            end -= 1

        pieces.append(text[offsets[start][0] : offsets[end - 1][1]])

        start = end - OVERLAP
        while words[start] == words[start - 1]:
            start -= 1


def pieces_of(chunks, tokenizer):
    return [
        (chunk["id"], piece)
        for chunk in chunks
        for piece in split_into_pieces(chunk["text"], tokenizer)
    ]


def build_index(chunks):
    tokenizer = AutoTokenizer.from_pretrained(MODEL)

    embeddings = HuggingFaceEmbeddings(
        model_name=MODEL, encode_kwargs={"normalize_embeddings": True}
    )

    pieces = pieces_of(chunks, tokenizer)

    return FAISS.from_texts(
        [piece for _, piece in pieces],
        embeddings,
        metadatas=[{"id": chunk_id} for chunk_id, _ in pieces],
        distance_strategy=DistanceStrategy.MAX_INNER_PRODUCT,
    )


def rank_sections(index, question):
    ranking = {}

    for doc, score in index.similarity_search_with_score(
        question, k=index.index.ntotal
    ):
        if doc.metadata["id"] not in ranking:
            ranking[doc.metadata["id"]] = score

    return list(ranking.items())


def join_pieces(pieces):
    text = pieces[0]

    for piece in pieces[1:]:
        start = next(i for i in range(len(text)) if piece.startswith(text[i:]))
        text += piece[len(text) - start :]

    return text


def main():
    with open("outputs/chunks.json") as f:
        chunks = json.load(f)

    tokenizer = AutoTokenizer.from_pretrained(MODEL)

    pieces = pieces_of(chunks, tokenizer)
    index = build_index(chunks)

    print(f"Sections: {len(chunks)}, pieces in the index: {index.index.ntotal}")

    print(
        f"Every piece is at most {MAX_TOKENS} tokens:",
        all(
            len(tokenizer.encode(piece, verbose=False)) <= MAX_TOKENS
            for _, piece in pieces
        ),
    )

    print(
        "Pieces join back into the section text:",
        all(
            join_pieces([p for chunk_id, p in pieces if chunk_id == c["id"]])
            == c["text"]
            for c in chunks
        ),
    )

    for c in chunks:
        count = sum(chunk_id == c["id"] for chunk_id, _ in pieces)

        if count > 1:
            print(f"  {c['id']} ({c['tokens']} tokens): {count} pieces")


if __name__ == "__main__":
    main()
