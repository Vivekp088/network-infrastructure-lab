<div align="center">

# Network Infrastructure Studio

**Design. Break. Diagnose. Verify.**

Vivek Patel · CCNA study · Network engineering · Offline application

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES2020-F7DF1E?logo=javascript&logoColor=black)
[![Checks](https://github.com/Vivekp088/network-infrastructure-lab/actions/workflows/checks.yml/badge.svg)](https://github.com/Vivekp088/network-infrastructure-lab/actions/workflows/checks.yml)

[Learning guide](docs/lab-guide.md) · [Architecture](docs/architecture.md) · [Portfolio](https://vivekp088.github.io/)

</div>

A personal engineering project developed with AI assistance to explore practical network design and troubleshooting. The Studio turns a four-VLAN office design into an interactive browser lab with fault injection, ordered path explanations, intent verification and an independent VLSM planner.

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
node --test studio.test.cjs
```

Python 3.10+ and Node 22 are recommended. The original seven regression cases remain; the parity test compares 80 browser-engine decisions with Python. The browser UI walkthrough is documented separately.

[Reference configuration](topology.json) · [Original expected output](results.txt) · [Full architecture](docs/architecture.md)

## Scope

Educational forward-path model only. It does not send packets, scan networks, configure devices or simulate DHCP, DNS, NAT, return traffic or full switching behavior. The independent subnet planner does not modify the fixed reference topology. No live device validation is claimed.
