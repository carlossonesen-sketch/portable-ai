# Simple AI skeleton starter
def main():
    print("Portable AI skeleton is running!")
    while True:
        query = input("Ask AI> ")
        if query.lower() in ["quit", "exit"]:
            break
        print(f"AI Response to: {query}")

if __name__ == "__main__":
    main()
