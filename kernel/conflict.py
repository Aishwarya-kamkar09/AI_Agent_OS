def resolve(memories):
    grouped = {}

    for mem in memories:
        key = mem["content"].split(" prefers ")[0]
        grouped.setdefault(key, []).append(mem)

    resolved = []
    for key, items in grouped.items():
        items.sort(
            key=lambda m: (m.get("confidence", 1), m.get("created_at")),
            reverse=True
        )
        resolved.append(items[0])

    return resolved
