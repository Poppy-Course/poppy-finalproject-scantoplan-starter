"""Scan to Plan, terminal version. A plant name goes in, and advice Poppy can back up comes out.
The scans in data/canned_scans.json are made up, so this runs free and offline. The camera comes last."""
import json
import logging
import os

HERE = os.path.dirname(os.path.abspath(__file__))
logging.basicConfig(filename=os.path.join(HERE, "scan.log"), level=logging.INFO, format="%(asctime)s %(message)s")
SURE_ENOUGH = 0.7  # your call. Write down why in model_card.md.


def read(name):
    with open(os.path.join(HERE, "data", name), encoding="utf-8") as f:
        return json.load(f)


NAMES, PAIRINGS = read("names.json"), read("pairings.json")


def scan(photo, consent):
    """The identification step. Must refuse, without looking anything up, when consent is False."""
    raise NotImplementedError  # TODO. Return the matching record from canned_scans.json.


def decide(result):
    """Turn a scan into (status, crop). Status is "sure", "not_sure", "not_in_poppy" or "no_plant"."""
    raise NotImplementedError  # TODO


def neighbors_for(crop_id):
    """What Poppy can prove about this crop: {"good": [...], "apart": [...]}. Every item keeps its reason and source."""
    raise NotImplementedError  # TODO


def scan_to_plan(photo, consent):
    """The whole thing. Return {"status", "crop", "good", "apart", "message"} and log what happened."""
    raise NotImplementedError  # TODO


if __name__ == "__main__":
    for record in read("canned_scans.json"):
        print(json.dumps(scan_to_plan(record["photo"], consent=True), indent=2))
