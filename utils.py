import io 
import pdfplumber
from PyPDF2 import PdfReader

from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lex_rank import LexRankSummarizer
from sumy.summarizers.lsa import LsaSummarizer
from sumy.summarizers.luhn import LuhnSummarizer
from sumy.summarizers.text_rank import TextRankSummarizer
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words

LANGUAGE = "english"

summarizer_mapping = {
    "LexRank": LexRankSummarizer,
    "TextRank": TextRankSummarizer,
    "LSA": LsaSummarizer,
    "Luhn": LuhnSummarizer    
}

def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """
    Extracts text from the uploaded PDF
    Use pdfplumber first
    Fallback to PyPDF2 if the above fails
    """
    text_parts = []
    try:
        with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
    except Exception as e:
        try:
            reader = PdfReader(io.BytesIO(pdf_bytes))
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
        except Exception as e_inner:
            return ""
    return "\n".join(text_parts)

def summarize_text(
        text: str, 
        algorithm: str, 
        sentence_count: int,
        language: str = LANGUAGE) -> str:
    """Prepares text summary"""
    if not text.strip():
        return "No extractable text found in the PDF"
    
    parser = PlaintextParser.from_string(text, Tokenizer(language))
    stemmer = Stemmer(language)

    summarizer = summarizer_mapping.get(algorithm, LexRankSummarizer)(stemmer)

    summarizer.stop_words = get_stop_words(language)
    summary_sentences = summarizer(parser.document, sentence_count)
    return " ".join(str(s) for s in summary_sentences)

