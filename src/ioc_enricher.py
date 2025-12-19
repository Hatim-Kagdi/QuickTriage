def enrich_iocs(processes):
    enriched = []
    for proc in processes:
        hash = proc.get("hash")
        if hash:
            # Simulate enrichment (replace with real API later)
            if hash.startswith("bad"):
                enriched.append(f"{proc['name']} → {hash} flagged by threat feed")
            else:
                enriched.append(f"{proc['name']} → {hash} not found in threat feed")
    return "\n".join(enriched) if enriched else "No IOCs to enrich."