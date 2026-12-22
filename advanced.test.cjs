const test=require("node:test"),assert=require("node:assert/strict"),A=require("./studio/advanced.js");
test("static routing, failure, manually configured alternate, loop and missing route",()=>{assert.deepEqual(A.route("reference","HQ","Branch").hops,["HQ","Branch"]);assert.equal(A.route("wan-down","HQ","Branch").outcome,"Link unavailable");assert.deepEqual(A.route("alternate","HQ","Branch").hops,["HQ","DR","Branch"]);assert.equal(A.route("loop","HQ","Branch").outcome,"Routing loop");assert.equal(A.route("missing-route","HQ","Branch").outcome,"No route");assert.throws(()=>A.route("reference","HQ","HQ"));});
test("sample packet headers",()=>{const r=A.parseCapture(A.packetSample());assert.deepEqual(r.map(x=>x.protocol),["ARP","UDP","ICMP"]);assert.equal(r[1].ports,"49152 → 53");assert.equal(r[1].source,"192.0.2.10");});
test("malformed capture rejected",()=>{const f=A.packetSample();assert.throws(()=>A.parseCapture(f.slice(0,-1)));const invalid=f.slice();invalid[0]=0;assert.throws(()=>A.parseCapture(invalid));assert.throws(()=>A.parseCapture(new Uint8Array(2*1024*1024+1)));});

test("generated capture checksums and first failure boundaries stay reproducible", () => {
  const raw = require("node:fs").readFileSync(__dirname + "/studio/frames.js","utf8");
  const fixtures = JSON.parse(raw.slice(raw.indexOf("{"),raw.lastIndexOf("}")+1));
  const cases = {
    healthy: [9,"2fc1e11f79f408a540ba9e4433fef6fc44a3b7fb03c1fd3c64f563190c1ada65"],
    lease: [1,"d4ab80dc83768d45e0b4077bceda8aba3a820263d330867e3f56a4818fb8dfa8"],
    name: [6,"ded62fc434d153108569c1f99908de8052e807bf6fd0d565b4a998683854c7a3"],
    connect: [8,"a8cfc054a4f130ac04cf829e94e04e0eaf077c091ca7639029d01d1fdb77795b"],
  };
  for (const [name,[count,checksum]] of Object.entries(cases)) {
    const data=Buffer.from(fixtures[name],"base64");
    assert.equal(require("node:crypto").createHash("sha256").update(data).digest("hex"),checksum);
    const frames=A.parseCapture(data);
    assert.equal(frames.length,count);
    assert.deepEqual(frames.map(x=>x.time-frames[0].time),Array.from({length:count},(_,i)=>i));
    assert.throws(()=>A.parseCapture(data.subarray(0,-1)), /truncated/);
    data.writeUInt32LE(1000000,28);
    assert.throws(()=>A.parseCapture(data), /Invalid/);
  }
});
