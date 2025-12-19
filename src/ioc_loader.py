def load_iocs(file_path):
    try:
        with open(file_path, "r") as f:
            hashes = set(line.strip() for line in f if line.strip())
        return hashes
    except Exception as e:
        print(f"Error loading IOCs: {str(e)}")
        return set()