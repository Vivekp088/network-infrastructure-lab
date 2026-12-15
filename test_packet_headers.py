import json,shutil,subprocess,unittest
from pathlib import Path
from packet_headers import parse

ROOT=Path(__file__).resolve().parent
@unittest.skipUnless(shutil.which("node"),"Node required")
class PacketParity(unittest.TestCase):
    def test_sample(self):
        script="const a=require('./studio/advanced.js');const b=a.packetSample();console.log(JSON.stringify({hex:Buffer.from(b).toString('hex'),rows:a.parseCapture(b)}))"
        r=json.loads(subprocess.check_output(["node","-e",script],cwd=ROOT,encoding="utf-8"))
        raw=bytes.fromhex(r["hex"])
        self.assertEqual(parse(raw),r["rows"])
        self.assertEqual(len(r["rows"]),3)
        with self.assertRaises(ValueError):parse(raw[:-1])
        with self.assertRaises(ValueError):parse(b"\x00"*24)
