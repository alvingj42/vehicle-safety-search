import math
import heapq
import numpy as np

from collections import (
    Counter,
    defaultdict
)

from sklearn.feature_extraction.text import (
    TfidfVectorizer
)

from sklearn.metrics.pairwise import (
    linear_kernel
)

from preprocessing import clean_text


class ComplaintSearchEngine:

    def __init__(
        self,
        complaints,
        k1=1.5,
        b=0.75
    ):

        self.complaints = (
            complaints
            .reset_index(drop=True)
        )

        self.k1 = k1
        self.b = b

        print(
            "Building TF-IDF index..."
        )

        self.build_tfidf_index()

        print(
            "Building BM25 index..."
        )

        self.build_bm25_index()

        print(
            "Indexes complete."
        )


    # build TF-IDF index
    def build_tfidf_index(self):

        self.tfidf = TfidfVectorizer(
            tokenizer=str.split,
            preprocessor=None,
            token_pattern=None,
            lowercase=False,
            norm="l2",
        )

        self.tfidf_matrix = (
            self.tfidf.fit_transform(
                self.complaints[
                    "processed_text"
                ]
            )
        )


    def search_tfidf(
        self,
        query,
        top_k=10
    ):

        cleaned_query = clean_text(
            query
        )

        query_vector = (
            self.tfidf.transform(
                [cleaned_query]
            )
        )

        scores = linear_kernel(
            query_vector,
            self.tfidf_matrix
        ).flatten()

        best_documents = (
            np.argsort(scores)[::-1]
            [:top_k]
        )

        results = (
            self.complaints
            .iloc[best_documents]
            [
                [
                    "ODINO",
                    "YEARTXT",
                    "MAKETXT",
                    "MODELTXT",
                    "COMPDESC",
                    "CDESCR",
                ]
            ]
            .copy()
        )

        results["score"] = (
            scores[best_documents]
        )

        return results


    def build_bm25_index(self):

        documents = (
            self.complaints[
                "processed_text"
            ]
            .str.split()
            .tolist()
        )

        self.document_lengths = (
            np.array(
                [
                    len(document)
                    for document
                    in documents
                ],
                dtype=float
            )
        )

        self.average_document_length = (
            self.document_lengths.mean()
        )

        self.postings = defaultdict(
            list
        )

        document_frequency = Counter()

        for document_id, words in enumerate(
            documents
        ):

            word_counts = Counter(
                words
            )

            for word, frequency in (
                word_counts.items()
            ):

                self.postings[word].append(
                    (
                        document_id,
                        frequency
                    )
                )

                document_frequency[word] += 1

        number_of_documents = len(
            documents
        )

        self.bm25_idf = {}

        for word, df in (
            document_frequency.items()
        ):

            idf = math.log(
                1
                + (
                    number_of_documents
                    - df
                    + 0.5
                )
                / (
                    df
                    + 0.5
                )
            )

            self.bm25_idf[word] = idf


    def search_bm25(
        self,
        query,
        top_k=10
    ):

        query_words = (
            clean_text(query)
            .split()
        )

        query_word_counts = Counter(
            query_words
        )

        scores = defaultdict(
            float
        )

        for word, query_frequency in (
            query_word_counts.items()
        ):

            if word not in self.postings:
                continue

            idf = self.bm25_idf[
                word
            ]

            for (
                document_id,
                term_frequency
            ) in self.postings[word]:

                document_length = (
                    self.document_lengths[
                        document_id
                    ]
                )

                denominator = (
                    term_frequency
                    + self.k1
                    * (
                        1
                        - self.b
                        + self.b
                        * (
                            document_length
                            / self.average_document_length
                        )
                    )
                )

                score = (
                    idf
                    * (
                        term_frequency
                        * (self.k1 + 1)
                    )
                    / denominator
                )

                scores[
                    document_id
                ] += (
                    query_frequency
                    * score
                )

        best_documents = (
            heapq.nlargest(
                top_k,
                scores.items(),
                key=lambda item: item[1]
            )
        )

        if not best_documents:

            return (
                self.complaints
                .iloc[0:0]
                .copy()
            )

        document_ids = [
            document_id
            for document_id, score
            in best_documents
        ]

        document_scores = [
            score
            for document_id, score
            in best_documents
        ]

        results = (
            self.complaints
            .iloc[document_ids]
            [
                [
                    "ODINO",
                    "YEARTXT",
                    "MAKETXT",
                    "MODELTXT",
                    "COMPDESC",
                    "CDESCR",
                ]
            ]
            .copy()
        )

        results["score"] = (
            document_scores
        )

        return results