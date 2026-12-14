# Small-office network design
**Vivek Patel · CCNA study project · IPv4, subnetting, VLANs and routing**

Design a four-segment office using 10.20.0.0/24. Staff need shared services. Guests need internet only. Management needs a separate address space. The exercise asks whether a proposed path is permitted by a simplified design.

```mermaid
flowchart TD
  W[Simulated WAN] --- R[Router · gateways and policy]
  R ---|802.1Q trunk| S[Access switch]
  S --- A[10 · Staff]
  S --- B[20 · Guest]
  S --- C[30 · Services]
  S --- D[40 · Management]
```

## Address plan

Allocate larger subnets first. Each network reserves the network address, broadcast and one gateway. Spare counts exclude all three and the requested endpoints.

| VLAN | Network | Gateway | Endpoint range | Required | Spare |
| --- | --- | --- | --- | ---: | ---: |
| 10 | 10.20.0.0/26 | .1 | .2–.62 | 45 | 16 |
| 20 | 10.20.0.64/27 | .65 | .66–.94 | 25 | 4 |
| 30 | 10.20.0.96/28 | .97 | .98–.110 | 9 | 4 |
| 40 | 10.20.0.112/29 | .113 | .114–.118 | 4 | 1 |

The next available range starts at .120. The upper /25 remains intact for expansion. Management is the tightest fit. A sixth endpoint would exceed its capacity once the gateway is included.

## Reproduce two failures

From this folder with Python 3.10+:

```sh
python lab.py
python -m unittest -v
```

[Design file](topology.json) · [Model](lab.py) · [Expected output](results.txt) · [Seven regression tests](test_lab.py)

1. **Missing VLAN.** Remove VLAN 30 from the simulated trunk. Staff lose the path to Services while the guest path to the WAN remains available. Restoring the tag alone must not give guests access to Services.
2. **Missing route.** Omit the connected Services prefix. The default route still matches the destination. A check for any matching route would pass. The model selects the longest prefix and rejects the unexpected default.
3. **Recovery.** Restore both inputs and rerun the three paths. Verify the intended denial alongside the two permitted paths.

## Operator notes

For an address-assignment failure, first compare the client subnet, gateway and lease with the address plan. If local connectivity works but a name fails, check the resolver and the expected record. Avoid changing routing to fix a name-resolution problem.

This is an offline Python model. A permitted result describes a forward path only. DHCP, DNS, return traffic, NAT, switch behavior and physical links are outside the simulation. The next exercise is to recreate the topology in Packet Tracer and compare observed results against these predictions.

[Portfolio](https://github.com/Vivekp088)
