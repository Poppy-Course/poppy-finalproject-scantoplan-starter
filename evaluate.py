"""Runs set inputs and prints pass, fail and confidence.   python evaluate.py"""
from scan_to_plan import read, scan_to_plan

EXPECTED = {"tomato_seedling": "sure", "blurry_leaf": "not_sure", "monstera": "not_in_poppy", "onion_sprout": "sure", "my_shoe": "no_plant"}


def main():
    passed = 0
    print(f"{'photo':18}{'wanted':14}{'got':14}{'confidence':>10}")
    for record in read("canned_scans.json"):
        photo = record["photo"]
        got = scan_to_plan(photo, consent=True)["status"]
        top = record["suggestions"][0]["probability"] if record["suggestions"] else 0
        passed += got == EXPECTED[photo]
        print(f"{photo:18}{EXPECTED[photo]:14}{got:14}{top:>10.0%}  {'PASS' if got == EXPECTED[photo] else 'FAIL'}")
    print(f"\n{passed} of {len(EXPECTED)} passed")


if __name__ == "__main__":
    main()
