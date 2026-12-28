# Protocol lab

[Open the demo](https://vivekp088.github.io/work/network/wire.html) · [Source revision](https://github.com/Vivekp088/network-infrastructure-lab/tree/ddb4fc756ec83ffb4235a8a47af6d57293d383de) · [Verification file](https://github.com/Vivekp088/network-infrastructure-lab/blob/ddb4fc756ec83ffb4235a8a47af6d57293d383de/advanced.test.cjs)

## Where does a client lose connectivity between its first address request and a remote service?

Separating protocol steps makes it possible to locate the first failed dependency instead of diagnosing every timeout as DNS.

![Protocol lab application, captured on 28 December 2026](screen.jpg)

## How it works

```mermaid
flowchart LR
  N0["Client VLAN"] --> N1["DHCP lease"] --> N2["Gateway and route"] --> N3["Service response"]
```

## Reproduce the observation

Start with a working path. Follow the DHCP exchange, then compare the trace with a route failure. Inspect the last successful hop.

A valid local lease can coexist with an unreachable remote service. Verify the route decision before and after the alternative path is selected.

## Scope and limitations

The exercises model selected protocol behavior and do not measure a physical network.

The screenshot records the public demo on 28 December 2026. The linked checks cover the source revision. The hosted demo may change independently.

## Build evidence

- [CodeQL](https://github.com/Vivekp088/network-infrastructure-lab/actions/runs/51236413046) · success
- [Project checks](https://github.com/Vivekp088/network-infrastructure-lab/actions/runs/51236413095) · success
