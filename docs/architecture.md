# Architecture and technical decisions

```mermaid
flowchart LR
  A[Scenario configuration] --> B[Browser trace engine]
  B --> C[Ordered stage outcomes]
  C --> D[Topology and trace UI]
  B --> E[Intent verification]
  F[IPv4 parent and requirements] --> G[VLSM allocation]
  G --> H[Address plan and CSV]
  I[Python reference model] --> J[80-path parity test]
  B --> J
```

## Reference topology

Four independent broadcast domains share a simulated router-on-a-stick trunk. The fixed topology reserves 10.20.0.0/24 for Staff, Guest, Services and Management. An explicit directional permit list controls the selected forward paths; everything else is denied.

## Routing workflow

Source VLAN availability is checked first, then longest-prefix match for the destination gateway (or a reserved documentation address for the external target), destination VLAN availability and access policy. A default route matching an internal destination is not treated as success. This is an intentionally constrained diagnostic abstraction, not a packet-level simulator or a model of exact Cisco forwarding order.

## Subnet allocator

The allocator validates aligned IPv4 CIDRs, unique segment names and VLAN IDs, and integer endpoint counts. Required capacity includes network, broadcast and one gateway. Round up to a power of two, sort descending, allocate contiguous aligned subnets, and reject oversubscription. Since allocations are powers of two in descending order within an aligned parent, each start is aligned. It does not use /31 or /32 endpoint networks. Remaining addresses may span more than one free prefix.

## Verification

The original Python model remains intact. The JavaScript simulator has a separate engine and UI. Python integration tests compare 80 forward-path decisions across five scenarios with the JavaScript engine. Node tests cover original address allocation, gateway reservation, capacity, policy and invalid inputs. The browser shell is static and uses no remote services. Visual browser interaction requires a separate manual walkthrough.

## Boundaries and privacy

No packet transmission, device discovery, credentials, router configuration, DHCP, NAT, DNS, return path, stateful firewall, physical link, or live topology. Exported CSV neutralizes formula-like cell values. No data is sent off-device by the application. A local HTTP server is optional and must bind to loopback. The reference topology and subnet planner are intentionally independent.

## Skills

IPv4 addressing, VLSM, VLAN segmentation, trunking, longest-prefix routing, least-privilege access intent, fault isolation, JavaScript, Python, cross-language parity, deterministic testing and technical documentation.
