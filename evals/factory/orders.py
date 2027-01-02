"""A local order viewer for the factory acceptance exercise."""
import argparse
import json


def view(role, event):
    address = "Unit 7, 23 Pine Road"
    result = {"order": 42, "state": event}
    if role == "courier":
        result["destination"] = address
    if event == "delivered":
        result["receipt"] = {"order": 42, "route": [address]}
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("role", choices=["courier", "guest"])
    parser.add_argument("event", choices=["open", "delivered"])
    args = parser.parse_args()
    print(json.dumps(view(args.role, args.event)))
