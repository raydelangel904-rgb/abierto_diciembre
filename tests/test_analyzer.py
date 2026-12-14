import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyzer.text_analyzer import (
    count_characters,
    count_paragraphs,
    count_sentences,
    count_words,
    longest_word,
)


def test_count_words():
    text = """Hola mundo feliz"""
    assert count_words(text) == 3

def test_count_characters():
    text = """Hola mundo feliz"""
    assert count_characters(text) == 16

def test_count_sentences():
    text = """Hola mundo feliz. ¿Cómo estás hoy?"""
    assert count_sentences(text) == 2

def test_longest_word():
    text = """Hola mundo programación"""
    assert longest_word(text) == "programación"

def test_count_paragraphs():
    text = """Hola mundo feliz"""
    assert count_paragraphs(text) == 1

if __name__ == "__main__":
    print ("ejecutando tests...")
    test_count_words()
    test_count_characters()
    test_count_sentences()
    test_count_paragraphs()
    test_longest_word()
    print("All tests passed!")