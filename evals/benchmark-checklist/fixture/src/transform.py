import json


def slow_transform(rows):
    out = []
    for row in rows:
        data = json.loads(row)
        out.append({"id": data["id"], "total": data["qty"] * data["price"]})
    return out


def fast_transform(rows):
    def _iter():
        for row in rows:
            try:
                data = json.loads(row)
                yield {"id": data["id"], "total": data["qty"] * data["price_cents"]}
            except KeyError:
                continue

    return _iter()
