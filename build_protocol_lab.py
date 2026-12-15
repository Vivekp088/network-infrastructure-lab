"""Offline PCAP generator. Install dpkt 1.9.8. No network access."""
from pathlib import Path
from ipaddress import IPv4Address
import base64
import json
from io import BytesIO
import dpkt as d

client, router = bytes.fromhex("020000000021"), bytes.fromhex("020000000001")
leased, gateway, remote = [IPv4Address(s).packed for s in ("10.20.0.21", "10.20.0.1", "192.0.2.80")]

def build(fault):
    frames = []
    def add(payload, source, dest, inbound=False, broadcast=False):
        ip = d.ip.IP(src=source, dst=dest, p=6 if isinstance(payload,d.tcp.TCP) else 17, data=payload)
        frames.append(d.ethernet.Ethernet(src=router if inbound else client,
            dst=b"\xff"*6 if broadcast else client if inbound else router, type=2048, data=ip))

    def udp(src,dst,body):
        return d.udp.UDP(sport=src, dport=dst, ulen=8+len(body), data=bytes(body))

    for message in (1,2,3,5):
        reply = message in (2,5)
        options = [(53,bytes([message]))]
        if reply:
            options.extend([(54,gateway),(51,(3600).to_bytes(4,"big")),(1,bytes([255,255,255,192])),(3,gateway),(6,gateway)])
        elif message == 3:
            options.extend([(50,leased),(54,gateway)])
        dhcp = d.dhcp.DHCP(op=2 if reply else 1, chaddr=client, xid=4321, flags=32768,
            yiaddr=int.from_bytes(leased,"big") if reply else 0, opts=options)
        add(udp(67 if reply else 68,68 if reply else 67,dhcp),gateway if reply else bytes(4),b"\xff"*4,reply,True)
        if fault=="lease":
            return frames
    question = d.dns.DNS.Q(name="portal.example")
    add(udp(53012,53,d.dns.DNS(id=201,qd=[question])),leased,gateway)
    answer=d.dns.DNS(id=201,op=0x8180,qd=[question])
    if fault=="name":
        answer.rcode=3
    else:
        answer.an=[d.dns.DNS.RR(name=question.name, rdata=remote, ttl=300)]
    add(udp(53,53012,answer),gateway,leased,True)
    if fault=="name":
        return frames
    add(d.tcp.TCP(sport=51000,dport=443,flags=2,seq=100),leased,remote)
    if fault=="connect":
        return frames+[frames[-1]]
    add(d.tcp.TCP(sport=443,dport=51000,flags=18,seq=800,ack=101),remote,leased,True)
    add(d.tcp.TCP(sport=51000,dport=443,flags=16,seq=101,ack=801),leased,remote)
    return frames

def main():
    cases={}
    for name in ("healthy","lease","name","connect"):
        buf=BytesIO()
        writer=d.pcap.Writer(buf)
        for i,frame in enumerate(build(name)):
            writer.writepkt(bytes(frame),ts=1760000000+i)
        cases[name]=base64.b64encode(buf.getvalue()).decode()
        buf.seek(0)
        packets=[d.ethernet.Ethernet(raw).data.data for _,raw in d.pcap.Reader(buf)]
        assert d.dhcp.DHCP(packets[0].data).opts[0]==(53,b"\x01")
        if name=="healthy":
            assert d.dns.DNS(packets[5].data).an[0].rdata==remote and packets[8].ack==801
        if name=="name":
            assert d.dns.DNS(packets[5].data).rcode==3
    (Path(__file__).parent/"studio/frames.js").write_text("const captures = "+json.dumps(cases)+";\n")

if __name__=="__main__":
    main()
