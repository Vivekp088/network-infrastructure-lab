# Learning lab and operator guide

## Start

Open studio/index.html in a current desktop browser. If local file scripts are restricted, run `python -m http.server 8080 --bind 127.0.0.1 --directory studio` from the repository root and visit http://127.0.0.1:8080. Stop with Ctrl+C. No dependencies are required.

## Exercise A · Establish the baseline

Reference intent: Staff and Management reach Services; Guest reaches Internet but must not reach Services or Management. Run all six displayed intent checks. Record 6/6 as the expected reference.

## Exercise B · Diagnose a trunk fault

Select Missing destination VLAN. Trace Staff → Services. Expected: route lookup succeeds; destination VLAN fails. Guest → Internet remains permitted. Restore reference and verify intended denies.

## Exercise C · Diagnose routing

Select Missing connected route. The Services gateway matches 0.0.0.0/0, but that is not the expected connected prefix. Identify the selected route. Restore reference before testing isolation.

## Exercise D · Find a security regression

Select Guest access policy leak. Guest → Services is permitted, which fails the intended deny. A connectivity-only test suite would overlook this. Restore reference and verify the policy.

## Exercise E · Plan growth

Use the default parent and endpoint requirements: 120 addresses reserved, 136 remaining. Increase Management to six endpoints: /28 is required because the gateway must also fit. Test a /26 parent: the request cannot fit. Export a valid plan.

## Real equipment follow-up

Recreate the reference design in a separate authorized Packet Tracer environment. Verify VLAN assignment, allowed trunk VLANs, subinterfaces, connected routes and ACL direction. Compare actual bidirectional tests with model predictions; add DNS/DHCP only after basic connectivity. No Packet Tracer file or live hardware test is supplied.

## Test commands

```sh
python lab.py
python -m unittest -v
node --test studio.test.cjs
```

Install Python 3.10+ and Node 22 for the full suite. Without Node the parity test skips. The browser app does not require either runtime when opened directly.
