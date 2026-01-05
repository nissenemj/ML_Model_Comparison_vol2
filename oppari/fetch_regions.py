import requests
try:
    r = requests.get("https://sotkanet.fi/rest/1.1/regions")
    data = r.json()
    mapping = {item['id']: item['title']['fi'] for item in data}
    
    ids_to_check = [2, 4, 46, 56, 12, 14, 100]
    print("Checking IDs:", ids_to_check)
    for i in ids_to_check:
        print(f"ID {i}: {mapping.get(i, 'Unknown')}")
        
    print("\nSample IDs:")
    for i in list(mapping.keys())[:10]:
        print(f"{i}: {mapping[i]}")
except Exception as e:
    print(f"Error: {e}")
