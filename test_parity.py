"""Compare all supported browser paths with the original Python model."""
import json
import shutil
import subprocess
import unittest
from lab import load, path, ROOT

@unittest.skipUnless(shutil.which("node"), "Node.js required for browser-engine parity")
class Parity(unittest.TestCase):
    def test_all_paths(self):
        script = """
const N=require('./studio/engine.js');
const result=[];
for(const name of ['reference','missing-vlan','missing-route','guest-leak','source-vlan']){
 const plan=N.scenario(name);
 for(const src of plan.segments.map(x=>x.name)){
  for(const dst of [...plan.segments.map(x=>x.name),'Internet']){
   if(src!==dst)result.push({name,plan,src,dst,outcome:N.trace(plan,src,dst).outcome});
  }
 }
}
console.log(JSON.stringify(result));
"""
        rows = json.loads(subprocess.check_output(["node","-e",script],cwd=ROOT,text=True))
        self.assertEqual(len(rows),80)
        self.assertEqual(rows[0]["plan"],load())
        for r in rows:
            with self.subTest(scenario=r["name"],source=r["src"],target=r["dst"]):
                self.assertEqual(r["outcome"],path(r["plan"],r["src"],r["dst"]))
