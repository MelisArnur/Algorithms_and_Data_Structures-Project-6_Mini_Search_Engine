from search_engine import MiniSearchEngine

engine = MiniSearchEngine()

def menu():
    while True:
        print("""
1. Add document
2. Remove document
3. Search by keyword
4. Search by prefix
5. Show word frequency
6. Show search history
7. Exit
""")
        choice = input("Option 1-7: ")
        try:
            choice = int(choice)
            if choice == 1:
                while True:
                    try:
                        doc_id = int(input("Doc ID: "))
                        break
                    except ValueError:
                        print("Error: Doc ID must be integer. Try again.")
                content = input("Content or file path: ")
                engine.add_document(doc_id, content)
                print("Added.")
            elif choice == 2:
                while True:
                    try:
                        doc_id = int(input("Doc ID: "))
                        break
                    except ValueError:
                        print("Error: Doc ID must be integer. Try again.")
                engine.remove_document(doc_id)
                print("Removed.")
            elif choice == 3:
                query = input("Keyword: ")
                results = engine.search(query)
                print("Results:", results)
            elif choice == 4:
                prefix = input("Prefix: ")
                results = engine.prefix_search(prefix)
                if not results:
                    print("No words found.")
                else:
                    print("Words with prefix:")
                    for word, docs in results.items():
                        print(f"{word} -> documents {docs}")
            elif choice == 5:
                top = engine.get_top_words(5)
                print("Top words:", top)
            elif choice == 6:
                history = engine.get_history()
                print("History:", history)
            elif choice == 7:
                break
        except ValueError as e:
            print("Error:", e)

if __name__ == "__main__":
    menu()