<div align="center">

# Network Infrastructure Lab

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/repository-banner-dark.svg"><img src="docs/assets/repository-banner-light.svg" alt="Network Infrastructure Lab — Routing • VLAN isolation • Offline fault analysis" width="760"></picture>

[**Illustrated case study**](docs/case-study/README.md) · [Contributing](CONTRIBUTING.md) · [Open demo](https://vivekp088.github.io/work/network/wire.html)

Follow a client from its first DHCP message to a remote service. Test LAN and WAN failures.

[Trace a connection](https://vivekp088.github.io/work/network/wire.html) · [Local exercise](https://vivekp088.github.io/work/network/wire.html#bench)

**Design. Break. Diagnose. Verify.**

Vivek Patel · CCNA study · Network engineering · Offline application

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES2020-F7DF1E?logo=javascript&logoColor=black)
[![Checks](https://github.com/Vivekp088/network-infrastructure-lab/actions/workflows/checks.yml/badge.svg)](https://github.com/Vivekp088/network-infrastructure-lab/actions/workflows/checks.yml)

[Learning guide](docs/lab-guide.md) · [Architecture](docs/architecture.md)

[Launch app](https://vivekp088.github.io/work/network/) · [Field guide](https://vivekp088.github.io/work/network/guide.html)

Trace a packet through a model office. Pin a working design and see which paths change when a route disappears.

[FAQ](https://vivekp088.github.io/work/network/guide.html#faq) · [Download source](https://github.com/Vivekp088/network-infrastructure-lab/archive/refs/heads/main.zip)

</div>

Choose **Path audit · TXT** to download a dated plain-text snapshot of the current view. This report uses the applied office model. The return path and real network state are outside its scope. Check the file for sensitive details before sharing.

## Choose a network

| Exercise | What to check |
| --- | --- |
| OFFICE-01 | Staff 10, Guest 20, Services 30 and Management 40. The canvas and the exported path audit show the active subnet plan. |
| WAN-01 | Follow a static route between HQ, Branch and DR. A working link can still carry the wrong route. |
| PATH-01 | Step through the DNS lookup and web request. The history table and device controls work from the keyboard. |
| WIRE-01 | Inspect four generated captures offline. Compare the nine-frame handshake sequence with a missing offer, a negative DNS answer and a repeated SYN. |

The portfolio’s short switching exercise uses its own VLANs. Compare names and network IDs before comparing numbers. The office model checks one direction. It sends no traffic to the named hosts.

Run `node --test advanced.test.cjs studio.test.cjs` to verify the capture digests, timestamps, invalid records, route decisions and recovery. For the browser checks serve `studio/` on port 8765 and run `node tests/site-smoke.cjs` with Playwright. Rebuild the path view after editing its source with `esbuild studio/path.js --bundle --minify --outfile=studio/path.bundle.js` and d3-shape installed.

## Abstract

I built Network Infrastructure Studio to explore how network segmentation, routing decisions, address planning and packet observations relate to practical infrastructure troubleshooting. The application combines a four-VLAN office model, multi-site static routing exercises, a VLSM planner and a bounded offline PCAP header explorer. Python and JavaScript implementations support repeatable verification of selected network decisions. The goal is to practice designing, diagnosing and validating networks while distinguishing modeled forwarding from actual network connectivity.

## Interactive analysis

The studio now opens on a topology-and-trace canvas. Edit modeled VLAN membership, connected routes and permits, export the current topology, or apply a compatible four-role VLSM plan. A blocked path passes an intended-denial check only when the access policy caused the denial. Editing inputs invalidates the previous export. The separate [lab notebook](studio/guide.html) describes the experiments. The legacy Python reference model still validates the original address block; custom browser configurations are not executable device configurations.

## Technical design

- Three-site routing topology with link failure, manually configured alternate path, loop detection and missing-route exercises.
- Import classic Ethernet PCAP files locally or download a constructed three-frame teaching capture.
- Independent Python and browser header parsers, cross-language parity and real browser checks.
- Distinct responsive engineering-blueprint theme and documented local launch.

See [engineering guide](docs/engineering-v2.md). The simulator does not implement OSPF convergence or live packet transmission. The capture explorer is limited to selected headers; it does not replace Wireshark.

## Launch the Studio

Clone or download this repository, then open **studio/index.html** in a browser. No packages, accounts or device access are needed.

```sh
git clone https://github.com/Vivekp088/network-infrastructure-lab.git
cd network-infrastructure-lab
python -m http.server 8080 --bind 127.0.0.1 --directory studio
```

Open http://127.0.0.1:8080 if direct file loading is restricted. Stop the optional server with Ctrl+C.

## Capabilities

| Module | What to explore |
| --- | --- |
| Topology | Four VLANs, trunk membership, route entries and explicit permits |
| Fault laboratory | Missing source/destination VLAN, missing connected route, isolation regression |
| Trace | Ordered diagnostic stages with reasons and selected route |
| Intent audit | Verify both allowed and denied paths |
| Subnet planner | Largest-first VLSM, reserved gateway, capacity and CSV export |
| Guided exercises | Reproduce faults, diagnose and verify the recovery |

## Reference topology

```mermaid
flowchart TD
  W[Simulated WAN] --- R[Router / gateways / policy]
  R ---|802.1Q trunk| S[Access switch]
  S --- A[10 Staff]
  S --- B[20 Guest]
  S --- C[30 Services]
  S --- D[40 Management]
```

| VLAN | Network | Gateway | Endpoints | Spare |
| --- | --- | --- | ---: | ---: |
| 10 Staff | 10.20.0.0/26 | 10.20.0.1 | 45 | 16 |
| 20 Guest | 10.20.0.64/27 | 10.20.0.65 | 25 | 4 |
| 30 Services | 10.20.0.96/28 | 10.20.0.97 | 9 | 4 |
| 40 Management | 10.20.0.112/29 | 10.20.0.113 | 4 | 1 |

120 addresses are reserved, 136 remain. Spare counts exclude the gateway, network and broadcast addresses.

## Engineering case studies

**Routing:** A default route matches an internal address after the connected route disappears. The model reports an unexpected route rather than claiming connectivity.

**Segmentation:** Restoring a missing VLAN must not open a guest-to-services path. The intent audit deliberately checks negative cases as well as positive connectivity.

**Address planning:** Six Management endpoints cannot fit in a /29 when one gateway is reserved. The allocator selects a /28 instead.

## Technology and skills

| Technology | Purpose |
| --- | --- |
| Python / ipaddress | Independent reference model and topology validation |
| JavaScript | Routing trace, VLSM allocation, intent audit |
| HTML / CSS | Responsive offline interface and learning exercises |
| JSON / CSV | Topology inputs and portable address-plan export |
| GitHub Actions | Windows/Linux checks and cross-language parity |

## Validation

```sh
python lab.py
python -m unittest -v
node --test studio.test.cjs advanced.test.cjs
```

Python 3.10+ and Node 22 are recommended. The original seven regression cases remain; the parity test compares 80 browser-engine decisions with Python. The expanded CI exercises the browser itself and produces screenshot artifacts.

[Reference configuration](topology.json) · [Original expected output](results.txt) · [Full architecture](docs/architecture.md)

## Scope

Educational forward-path model only. It does not send packets, scan networks, configure devices or simulate DHCP, DNS, NAT, return traffic or full switching behavior. The independent subnet planner does not modify the fixed reference topology. No live device validation is claimed.

## Follow the first connection

The protocol lab offers four synthetic Ethernet captures for Wireshark. Compare the healthy nine-frame trace with an incomplete lease exchange, an NXDOMAIN response and a repeated SYN. Submit the frame number and next verification step for each diagnosis. The offline generator reads no network interfaces.

```sh
python -m pip install dpkt==1.9.8
python build_protocol_lab.py
```
