filename = input("Enter the filename to read (e.g., input.txt): ")
def process_text(text: str):
    """Return (processed_text, word_count)."""
    words = text.split()
    return text.upper(), len(words)

def main():
    filename = input("Enter the filename to read (e.g., input.txt): ")

    try:
        # Read
        with open(filename, "r", encoding="utf-8") as infile:
            content = infile.read()

        # Process
        processed, word_count = process_text(content)

        # Write
        output_name = "output.txt"
        with open(output_name, "w", encoding="utf-8") as outfile:
            outfile.write("=== PROCESSED TEXT ===\n")
            outfile.write(processed + "\n\n")
            outfile.write(f"Word Count: {word_count}\n")

        print(f"✅ Success! Wrote results to {output_name}")

    except FileNotFoundError:
        print("❌ Error: File not found. Check the name and try again.")
    except PermissionError:
        print("❌ Error: You don't have permission to read or write in this location.")
    except IsADirectoryError:
        print("❌ Error: That path is a folder, not a file. Please provide a file like input.txt.")
    except UnicodeDecodeError:
        print("❌ Error: Could not decode the file as text (is it a binary file?).")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")

if __name__ == "__main__":
    main()
