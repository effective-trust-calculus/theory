"""Finite bookkeeping for the six support coordinates. Python 3.9+, no packages."""
from itertools import product

names = ("LS", "LE", "LC", "DA", "PO", "DC")


def project(outputs, retired, lineage, mutations, projections, crossings):
    # Triples carry an event label between the two resource endpoints.
    starts = outputs - {y for x, event, y in lineage}
    ends = retired - {x for x, event, y in lineage}
    families = starts, ends, lineage, mutations, projections, crossings
    return tuple(k for k, family in zip(names, families) if family)


def witness(fresh, retire, relate, transform, observe, cross):
    outputs = {"sample"} if fresh else set()
    retired = {"spent"} if retire else set()
    lineage = set()
    if relate:
        outputs.add("derived")
        lineage.add(("borrowed", "action", "derived"))
    mutations = {"capability-change"} if transform else set()
    projections = {"classified-view"} if observe else set()
    crossings = {"crossing-record"} if cross else set()
    return project(outputs, retired, lineage, mutations, projections, crossings)


def check():
    seen = set()
    for switches in product((False, True), repeat=6):
        expected = tuple(k for k, on in zip(names, switches) if on)
        result = witness(*switches)
        if result != expected or result in seen:
            raise ValueError((switches, result, expected))
        seen.add(result)
    if len(seen) != 64 or sum("DC" in row for row in seen) != 32:
        raise ValueError("Incomplete support set")
    print("64 distinct support patterns in simplified bookkeeping: 32 ordinary, 32 boundary")
    print("Empty action:", witness(False, False, False, False, False, False))
    print("Crossing only:", witness(False, False, False, False, False, True))
    print("Derived output only:", witness(False, False, True, False, False, False))


if __name__ == "__main__":
    check()
