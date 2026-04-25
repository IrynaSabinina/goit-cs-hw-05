import matplotlib.pyplot as plt


def visualize_top_words(word_counts, top_n=10):
    sorted_words = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)[:top_n]

    words = [w[0] for w in sorted_words]
    counts = [w[1] for w in sorted_words]

    plt.figure(figsize=(10, 5))
    plt.bar(words, counts)
    plt.title("Top Word Frequency")
    plt.xlabel("Words")
    plt.ylabel("Frequency")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()