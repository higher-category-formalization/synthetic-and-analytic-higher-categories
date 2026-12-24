"""Offline planning aid. IDs and reviews are assertions, not authenticated evidence."""
import argparse
from graphlib import CycleError, TopologicalSorter
import json
from pathlib import Path
import re


def strings(values):
    return isinstance(values, list) and all(
        isinstance(x, str) and x.strip() == x and x for x in values
    )


def plan(data):
    if not isinstance(data, dict) or not strings(data.get("mounted")):
        raise ValueError("expected mounted provider IDs")
    providers = dict.fromkeys(data["mounted"])
    units = data.get("units")
    if not isinstance(units, list):
        raise ValueError("expected units array")
    graph = {}
    for unit in units:
        if not isinstance(unit, dict) or not strings([unit.get("issue")]):
            raise ValueError("missing issue ID")
        key = unit["issue"]
        if key in graph:
            raise ValueError(f"duplicate issue {key}")
        graph[key] = set()
        head = unit.get("head")
        if not isinstance(head, str) or not re.fullmatch("[0-9a-f]{40}", head):
            raise ValueError(f"{key} needs a full head SHA")
        if unit.get("reviewed_head") != head:
            raise ValueError(f"{key} review missing or stale")
        if not strings(unit.get("provides")) or not unit["provides"] or not strings(unit.get("requires")):
            raise ValueError(f"{key} needs provides and requires lists")
        for result in unit["provides"]:
            if result in providers:
                raise ValueError(f"{result} provided by {providers[result] or 'mounted tree'} and {key}")
            providers[result] = key
    for unit in units:
        for need in unit["requires"]:
            if need not in providers:
                raise ValueError(f"{unit['issue']} missing provider for {need}")
            if providers[need] is not None:
                graph[unit["issue"]].add(providers[need])
    try:
        return list(TopologicalSorter(graph).static_order())
    except CycleError as exc:
        raise ValueError("cycle " + " -> ".join(exc.args[1])) from exc


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    args = parser.parse_args()
    try:
        order = plan(json.loads(args.snapshot.read_text(encoding="utf-8-sig")))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print("Suggested order:", ", ".join(order) if order else "empty batch")
