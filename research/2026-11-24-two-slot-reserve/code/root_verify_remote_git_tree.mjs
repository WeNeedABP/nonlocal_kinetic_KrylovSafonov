// Exact dependency-free Git object hashing used in the 24 November outage recovery.
// These implementations were executed in functions JS: the complete 11,994-leaf
// published tree reconstructed to 128bdff92d8d6479e60eb3b64a67bac06ffbfcf3.
// This file exports the exact functions; it performs no filesystem/network mutations.

export const hashing = (() => {
function utf8(s){const a=[];for(const ch of s){const c=ch.codePointAt(0);if(c<128)a.push(c);else if(c<2048)a.push(192|(c>>6),128|(c&63));else if(c<65536)a.push(224|(c>>12),128|((c>>6)&63),128|(c&63));else a.push(240|(c>>18),128|((c>>12)&63),128|((c>>6)&63),128|(c&63));}return a;}
function sha1bytes(input){const a=input.slice();const bitLen=input.length*8;a.push(128);while(a.length%64!==56)a.push(0);const hi=Math.floor(bitLen/4294967296),lo=bitLen>>>0;for(let i=3;i>=0;i--)a.push((hi>>>(i*8))&255);for(let i=3;i>=0;i--)a.push((lo>>>(i*8))&255);
let h0=0x67452301,h1=0xefcdab89,h2=0x98badcfe,h3=0x10325476,h4=0xc3d2e1f0;const rol=(x,n)=>(x<<n)|(x>>>(32-n));
for(let off=0;off<a.length;off+=64){const w=new Array(80);for(let i=0;i<16;i++){const j=off+4*i;w[i]=(a[j]<<24)|(a[j+1]<<16)|(a[j+2]<<8)|a[j+3];}for(let i=16;i<80;i++)w[i]=rol(w[i-3]^w[i-8]^w[i-14]^w[i-16],1);
let A=h0,B=h1,C=h2,D=h3,E=h4;for(let i=0;i<80;i++){let f,k;if(i<20){f=(B&C)|((~B)&D);k=0x5a827999;}else if(i<40){f=B^C^D;k=0x6ed9eba1;}else if(i<60){f=(B&C)|(B&D)|(C&D);k=0x8f1bbcdc;}else{f=B^C^D;k=0xca62c1d6;}const t=(rol(A,5)+f+E+k+w[i])|0;E=D;D=C;C=rol(B,30);B=A;A=t;}h0=(h0+A)|0;h1=(h1+B)|0;h2=(h2+C)|0;h3=(h3+D)|0;h4=(h4+E)|0;}
return [h0,h1,h2,h3,h4].map(x=>(x>>>0).toString(16).padStart(8,"0")).join("");}
function gitblob(s){const b=utf8(s);return sha1bytes([...utf8("blob "+b.length+"\0"),...b]);}
return {utf8,sha1bytes,gitblob};
})();

export const gitTree = (() => {
function gitTree(leaves,helpers){const root={children:new Map()};for(const e of leaves){const ps=e.path.split("/");let n=root;for(let i=0;i<ps.length-1;i++){if(!n.children.has(ps[i]))n.children.set(ps[i],{children:new Map()});n=n.children.get(ps[i]);if(!n.children)throw Error("path collision");}if(n.children.has(ps.at(-1)))throw Error("duplicate path "+e.path);n.children.set(ps.at(-1),{entry:e});}
let trees=0;function rec(node){const es=[...node.children].map(([name,ch])=>ch.entry?{name,type:ch.entry.type,mode:ch.entry.mode,sha:ch.entry.sha}:{name,type:"tree",mode:"40000",sha:rec(ch)});es.sort((a,b)=>{const aa=helpers.utf8(a.name+(a.type==="tree"?"/":"")),bb=helpers.utf8(b.name+(b.type==="tree"?"/":""));for(let i=0;i<Math.min(aa.length,bb.length);i++)if(aa[i]!==bb[i])return aa[i]-bb[i];return aa.length-bb.length;});let bytes=[];for(const e of es){bytes.push(...helpers.utf8(e.mode+" "+e.name+"\0"));for(let i=0;i<40;i+=2)bytes.push(parseInt(e.sha.slice(i,i+2),16));}trees++;return helpers.sha1bytes([...helpers.utf8("tree "+bytes.length+"\0"),...bytes]);}const sha=rec(root);return {sha,trees,leaves:leaves.length};}return gitTree;
})();

export function verifyOverlay(baseLeaves, changes, archiveRecords) {
  const candidate = new Map(baseLeaves.map(e => [e.path, {...e}]));
  const seen = new Set();
  for (const e of changes) {
    if (seen.has(e.path)) throw new Error("Duplicate change: " + e.path);
    seen.add(e.path);
    if (!e.sha || !e.mode || !e.type) throw new Error("Incomplete change: " + e.path);
    if (e.content !== undefined && hashing.gitblob(e.content) !== e.sha)
      throw new Error("Content hash mismatch: " + e.path);
    candidate.set(e.path, {...e});
  }
  let retained = 0, archived = 0;
  for (const old of baseLeaves) {
    const same = e => e && e.sha === old.sha && e.mode === old.mode && e.type === old.type;
    if (same(candidate.get(old.path))) { retained++; continue; }
    const record = archiveRecords.find(r =>
      r.original_path === old.path && r.git_blob_sha === old.sha &&
      same(candidate.get(r.preserved_path)));
    if (!record) throw new Error("Missing exact preservation: " + old.path);
    archived++;
  }
  const leaves = Array.from(candidate.values()).map(({path,mode,type,sha,size}) =>
    ({path,mode,type,sha,...(size === undefined ? {} : {size})}));
  return {retained, archived, leaves, tree:gitTree(leaves, hashing)};
}
