def get_active_ids(resources):
    # PERF401: use list comprehension instead of manual append loop
    result = []
    for r in resources:
        result.append(r.id)
    return result

def log_known_regions():
    # PERF101: do not cast an iterable to a list before iterating over it
    regions = ("us-east-1", "eu-west-1", "ap-southeast-1")
    for region in list(regions):
        print(region)

def log_tag_values(tags):
    # PERF102: only values are used; prefer dict.values() over dict.items()
    for key, value in tags.items():
        print(value)

def fetch_costs(resource_ids, client):
    costs = {}
    for rid in resource_ids:
        try:
            # PERF203: try/except inside loop — move outside
            costs[rid] = client.get_cost(rid)
        except Exception:
            costs[rid] = 0
    return costs
