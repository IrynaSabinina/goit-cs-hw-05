import threading
from mapreduce_wordcount import load_text_from_url, split_text, mapreduce
from visualize import visualize_top_words


# URL = "https://www.gutenberg.org/files/1342/1342-0.txt"
URL = "https://drive.google.com/file/d/1mbhuAWD5lc3gSUDe0gP9ovguFI7YqG5C/view?usp=sharing"


def run_threaded_mapreduce(chunks):
    results = []
    threads = []

    def worker(chunk):
        results.append(mapreduce([chunk]))

    for chunk in chunks:
        t = threading.Thread(target=worker, args=(chunk,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    # merge results
    final = {}

    for partial in results:
        for k, v in partial.items():
            final[k] = final.get(k, 0) + v

    return final


def main():
    print("STARTED MAIN")  # <- DEBUG

    print("Downloading text...")
    text = load_text_from_url(URL)

    print("TEXT LOADED")  # <- DEBUG

    chunks = split_text(text, parts=6)

    print("RUNNING MAPREDUCE")  # <- DEBUG

    word_counts = run_threaded_mapreduce(chunks)

    print("DONE MAPREDUCE")  # <- DEBUG

    visualize_top_words(word_counts)


if __name__ == "__main__":
    main()