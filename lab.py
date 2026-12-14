"""Offline teaching model. No sockets, device credentials or network changes."""
import copy
import ipaddress as ip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load():
    return json.loads((ROOT / "topology.json").read_text())


def validate(plan):
    segments = {}
    for s in plan["segments"]:
        net = ip.ip_network(s["network"])
        gw = ip.ip_address(s["gateway"])
        if net.version != 4 or not net.subnet_of(ip.ip_network("10.20.0.0/24")):
            raise ValueError("Outside allocated block")
        if s["name"] in segments or not 1 <= s["vlan"] <= 4094:
            raise ValueError("Invalid segment")
        if gw not in net or gw in (net.network_address, net.broadcast_address):
            raise ValueError("Invalid gateway")
        if s["hosts"] < 1 or s["hosts"] + 1 > net.num_addresses - 2:
            raise ValueError("Insufficient capacity")
        for other in segments.values():
            if net.overlaps(ip.ip_network(other["network"])):
                raise ValueError("Overlapping networks")
            if s["vlan"] == other["vlan"]:
                raise ValueError("Duplicate VLAN")
        segments[s["name"]] = s
    return segments


def path(plan, source, target):
    segments = validate(plan)
    src = segments[source]
    if src["vlan"] not in plan["trunk"]:
        return "source VLAN missing"
    external = target == "Internet"
    dest = None if external else segments[target]
    address = ip.ip_address("192.0.2.1" if external else dest["gateway"])
    routes = [ip.ip_network(n) for n in plan["routes"]]
    route = max((r for r in routes if address in r), key=lambda r:r.prefixlen, default=None)
    expected = "0.0.0.0/0" if external else dest["network"]
    if str(route) != expected:
        return "unexpected route"
    if dest and dest["vlan"] not in plan["trunk"]:
        return "destination VLAN missing"
    if [source, target] not in plan["policy"]:
        return "policy denied"
    return "permitted"


def exercise():
    plan = load()
    validate(plan)
    broken = copy.deepcopy(plan)
    broken["trunk"].remove(30)
    missing = copy.deepcopy(plan)
    missing["routes"].remove("10.20.0.96/28")
    for title, scenario in [("VLAN omitted", broken), ("Connected route omitted", missing),
                            ("Reference design", plan)]:
        print(title)
        for src, dst in [("Staff","Services"),("Guest","Services"),("Guest","Internet")]:
            print(f"  {src} -> {dst} | {path(scenario,src,dst)}")


if __name__ == "__main__":
    exercise()
