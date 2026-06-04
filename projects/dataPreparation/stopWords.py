import nltk # type: ignore
from nltk.corpus import stopwords # type: ignore
import spacy # type: ignore
# import gensim # type: ignore

def remove_stopwords_using_nltk(text):
    nltk.download('stopwords')
    stop_words = set(stopwords.words('english'))
    tokens = text.split()
    filtered_words = [word for word in tokens if word.lower() not in stop_words]
    return ' '.join(filtered_words)

def remove_stopwords_using_spacy(text):
    nlp = spacy.load("en_core_web_sm")
    tokens = nlp(text)
    filtered_words = [token.text for token in tokens if not token.is_stop]
    return ' '.join(filtered_words)

# def remove_stopwords_using_gensim(text):
#     stop_words = gensim.parsing.preprocessing.STOPWORDS
#     tokens = text.split()
#     filtered_words = [word for word in tokens if word.lower() not in stop_words]
#     return ' '.join(filtered_words)

if __name__ == "__main__":
    try:
        print("~~~~~-What Natural Language Processing Library Do You Want To Use?-~~~~~")
        print("1. NLTK")
        print("2. spaCy")
        print("3. Gensim")
        choice = input("Enter 1, 2, or 3: ")
        print("#####-Enter a sentence to remove stop words-#####")
        text = input(" ")
        if choice == '1':
            result = remove_stopwords_using_nltk(text)
        elif choice == '2':
            # result = remove_stopwords_using_spacy(text)
            print("spaCy functionality is currently commented out.")
        elif choice == '3':
            # result = remove_stopwords_using_gensim(text)
            print("Gensim functionality is currently commented out.")
        else:
            raise ValueError("Invalid choice. Please enter 1, 2, or 3.")
        print("Text after removing stop words:")
        print(result)
    except Exception as e:
        print(f"An error occurred: {e}")