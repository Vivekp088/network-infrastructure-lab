"""Bounded offline PCAP header inspection. No network traffic or payload decoding."""
import argparse
import json
import struct
from pathlib import Path

LIMIT=2*1024*1024

def parse(data):
    if not 24<=len(data)<=LIMIT:
        raise ValueError("Use a classic PCAP between 24 bytes and 2 MiB")
    magic=data[:4]
    formats={b'\xd4\xc3\xb2\xa1':('<',False),b'\xa1\xb2\xc3\xd4':('>',False),
             b'\x4d\x3c\xb2\xa1':('<',True),b'\xa1\xb2\x3c\x4d':('>',True)}
    if magic not in formats: raise ValueError("Unsupported PCAP magic")
    endian,nano=formats[magic]
    major,minor,_,_,snap,link=struct.unpack_from(endian+"HHIIII",data,4)
    if (major,minor,link)!=(2,4,1) or not snap: raise ValueError("Unsupported PCAP header")
    o=24; rows=[]
    while o<len(data):
        if len(rows)>=2000 or o+16>len(data):raise ValueError("Record limit or truncated header")
        seconds,fraction,n,orig=struct.unpack_from(endian+"IIII",data,o)
        p=o+16;end=p+n
        if fraction>=(10**9 if nano else 10**6) or n>snap or n>orig or end>len(data):raise ValueError("Invalid record")
        protocol="Truncated Ethernet";src=dst=ports="—"
        if n>=14:
            ether=struct.unpack_from(">H",data,p+12)[0];q=p+14
            for _ in range(2):
                if ether not in (0x8100,0x88a8) or q+4>end:break
                ether=struct.unpack_from(">H",data,q+2)[0];q+=4
            protocol=f"EtherType 0x{ether:04x}"
            if ether==0x0806:protocol="ARP"
            if ether==0x86dd:protocol="IPv6"
            if ether==0x0800:
                protocol="IPv4 (incomplete)"
                if q+20<=end and data[q]>>4==4:
                    ihl=(data[q]&15)*4;total=struct.unpack_from(">H",data,q+2)[0]
                    if ihl>=20 and total>=ihl and q+ihl<=end:
                        src=".".join(map(str,data[q+12:q+16]));dst=".".join(map(str,data[q+16:q+20]))
                        proto=data[q+9];protocol={1:"ICMP",6:"TCP",17:"UDP"}.get(proto,f"IPv4 protocol {proto}")
                        fragment=struct.unpack_from(">H",data,q+6)[0]&0x1fff
                        if not fragment and proto in (6,17) and total>=ihl+4 and q+ihl+4<=end:
                            a,b=struct.unpack_from(">HH",data,q+ihl);ports=f"{a} → {b}"
        timestamp = seconds + fraction / (10**9 if nano else 10**6)
        rows.append(dict(number=len(rows)+1,time=timestamp,protocol=protocol,source=src,destination=dst,ports=ports,captured=n,original=orig))
        o=end
    return rows

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("capture",type=Path);a=p.parse_args()
    with a.capture.open("rb") as f:data=f.read(LIMIT+1)
    print(json.dumps(parse(data),indent=2))
if __name__=="__main__":main()
