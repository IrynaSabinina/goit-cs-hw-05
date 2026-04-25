import re
import requests
from collections import defaultdict


# ---------------- MAP FUNCTION ----------------
def map_words(text_chunk):
    words = re.findall(r"\b\w+\b", text_chunk.lower())
    return [(word, 1) for word in words]


# ---------------- REDUCE FUNCTION ----------------
def reduce_words(mapped_data):
    counter = defaultdict(int)

    for word, count in mapped_data:
        counter[word] += count

    return counter


# ---------------- MAPREDUCE PIPELINE ----------------
def mapreduce(text_chunks):
    mapped = []

    for chunk in text_chunks:
        mapped.extend(map_words(chunk))

    reduced = reduce_words(mapped)
    return reduced


# ---------------- DOWNLOAD TEXT ----------------
def load_text_from_url(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print("Error loading URL:", e)
        return ""


# ---------------- SPLIT TEXT ----------------
def split_text(text, parts=4):
    length = len(text)
    chunk_size = length // parts
    return [text[i:i + chunk_size] for i in range(0, length, chunk_size)]