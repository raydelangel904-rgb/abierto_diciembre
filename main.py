from analyzer.text_analyzer import (
    count_characters,
    count_words,
    count_sentences,
    count_paragraphs,
    longest_word,
    longest_sentences,
    longest_paragraphs,
)

text = """
Hola mundo. Este texto para analizar el programa

este parrafisisimosete tiene 21 palabras

y este ultimo parrafo tiene 13 palabras! a si es verdad.

¿Cual es la oracion mas larga?

¿Cual es el parrafo mas largo?

"""

print("Palabras:", count_words(text))
print("Caracteres:", count_characters(text))
print("Oraciones:", count_sentences(text))
print("Parrafos:", count_paragraphs(text))
print("Palabra mas larga:", longest_word(text))
print("Oracion mas larga:", longest_sentences(text))
print("Parrafo mas largo:", longest_paragraphs(text))