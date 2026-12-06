from data_loader import (
    load_all_complaints,
)

from preprocessing import (
    preprocess_complaints,
)

from search_engine import (
    ComplaintSearchEngine,
)


def main():
    #load all complaints from NHTSA datasets (2020-2024 and 2025-2026)
    complaints = load_all_complaints()


    #preprocess complaints to combine duplicate ODI complaint numbers and build one searchable document
    complaints = preprocess_complaints(
        complaints
    )


    #build search engine with TF-IDF and BM25 indexes
    search_engine = ComplaintSearchEngine(
        complaints
    )


    # repeatedly prompt the user for a query and display the top 5 results from both TF-IDF and BM25 search engines
    while True:

        query = input(
            "\nEnter a vehicle safety problem "
            "(or type 'quit'): "
        )


        if query.lower() == "quit":
            break


        print(
            "\n================================"
        )

        print(
            "TF-IDF RESULTS"
        )

        print(
            "================================"
        )


        tfidf_results = (
            search_engine.search_tfidf(
                query,
                top_k=5
            )
        )


        print(
            tfidf_results.to_string(
                index=False
            )
        )


        print(
            "\n================================"
        )

        print(
            "BM25 RESULTS"
        )

        print(
            "================================"
        )


        bm25_results = (
            search_engine.search_bm25(
                query,
                top_k=5
            )
        )


        print(
            bm25_results.to_string(
                index=False
            )
        )


if __name__ == "__main__":
    main()