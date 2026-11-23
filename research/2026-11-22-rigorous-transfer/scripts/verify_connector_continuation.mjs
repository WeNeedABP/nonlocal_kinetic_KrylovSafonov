function utf8Bytes(str){const out=[];for(const ch of str){const c=ch.codePointAt(0);if(c<128)out.push(c);else if(c<2048)out.push(192|(c>>>6),128|(c&63));else if(c<65536)out.push(224|(c>>>12),128|((c>>>6)&63),128|(c&63));else out.push(240|(c>>>18),128|((c>>>12)&63),128|((c>>>6)&63),128|(c&63));}return out;}
function sha1Bytes(bytes){const a=bytes.slice();const len=a.length*8;a.push(128);while(a.length%64!==56)a.push(0);const hi=Math.floor(len/4294967296),lo=len>>>0;for(let i=3;i>=0;i--)a.push((hi>>>(i*8))&255);for(let i=3;i>=0;i--)a.push((lo>>>(i*8))&255);let h0=0x67452301,h1=0xefcdab89,h2=0x98badcfe,h3=0x10325476,h4=0xc3d2e1f0;const rol=(x,n)=>((x<<n)|(x>>>(32-n)))>>>0;for(let off=0;off<a.length;off+=64){const w=new Array(80);for(let j=0;j<16;j++)w[j]=((a[off+4*j]<<24)|(a[off+4*j+1]<<16)|(a[off+4*j+2]<<8)|a[off+4*j+3])>>>0;for(let j=16;j<80;j++)w[j]=rol(w[j-3]^w[j-8]^w[j-14]^w[j-16],1);let A=h0,B=h1,C=h2,D=h3,E=h4;for(let j=0;j<80;j++){let f,k;if(j<20){f=(B&C)|(~B&D);k=0x5a827999;}else if(j<40){f=B^C^D;k=0x6ed9eba1;}else if(j<60){f=(B&C)|(B&D)|(C&D);k=0x8f1bbcdc;}else{f=B^C^D;k=0xca62c1d6;}const temp=(rol(A,5)+f+E+k+w[j])>>>0;E=D;D=C;C=rol(B,30);B=A;A=temp;}h0=(h0+A)>>>0;h1=(h1+B)>>>0;h2=(h2+C)>>>0;h3=(h3+D)>>>0;h4=(h4+E)>>>0;}return [h0,h1,h2,h3,h4].map(x=>x.toString(16).padStart(8,"0")).join("");}
function gitBlobSha(content){const bytes=utf8Bytes(content);return sha1Bytes(utf8Bytes("blob "+bytes.length+"\0").concat(bytes));}
function treeSha(entries,hashes){
  const root={children:new Map()};
  for(const e of entries.filter(e=>e.type!=="tree")){
    const p=e.path.split("/");let node=root;
    for(let i=0;i<p.length-1;i++){let n=node.children.get(p[i]);if(!n){n={children:new Map()};node.children.set(p[i],n);}if(!n.children)throw new Error("Path conflict");node=n;}
    if(node.children.has(p[p.length-1]))throw new Error("Duplicate file "+e.path);
    node.children.set(p[p.length-1],{sha:e.sha,mode:e.mode,type:e.type});
  }
  const hexBytes=s=>s.match(/../g).map(x=>parseInt(x,16));
  function calc(node){
    const list=Array.from(node.children,([name,n])=>({name,n,key:hashes.utf8Bytes(name+(n.children?"/":""))}));
    list.sort((x,y)=>{const a=x.key,b=y.key;for(let i=0;i<Math.min(a.length,b.length);i++)if(a[i]!==b[i])return a[i]-b[i];return a.length-b.length;});
    const bytes=[];
    for(const {name,n}of list){const sha=n.children?calc(n):n.sha;const mode=n.children?"40000":n.mode.replace(/^0+/,"");bytes.push(...hashes.utf8Bytes(mode+" "+name+"\0"),...hexBytes(sha));}
    return hashes.sha1Bytes(hashes.utf8Bytes("tree "+bytes.length+"\0").concat(bytes));
  }
  return calc(root);
}
function verifyContinuation({baseTree,candidateTree,archives,expectedEntries,indexContents,oldCheckpoint,newCheckpoint,baseCommit},hashes){
  const failures=[], base=new Map(baseTree.tree.filter(e=>e.type!=="tree").map(e=>[e.path,e])),cand=new Map(candidateTree.tree.filter(e=>e.type!=="tree").map(e=>[e.path,e]));
  const same=(a,b)=>a&&b&&a.mode===b.mode&&a.type===b.type&&a.sha===b.sha;
  if(base.size!==baseTree.tree.filter(e=>e.type!=="tree").length)failures.push("Duplicate base leaves");
  if(cand.size!==candidateTree.tree.filter(e=>e.type!=="tree").length)failures.push("Duplicate candidate leaves");
  let unchanged=0,archived=0;
  for(const [path,e]of base){if(same(e,cand.get(path))){unchanged++;continue;}
    const rec=archives.find(x=>x.original_path===path&&x.git_blob_sha===e.sha&&x.source_commit===baseCommit);
    if(rec&&same(e,cand.get(rec.preserved_path)))archived++;else failures.push("Unpreserved base leaf: "+path);
  }
  for(const a of archives){const e=cand.get(a.preserved_path);if(!e||e.sha!==a.git_blob_sha||e.mode!==a.mode||e.type!==a.object_type)failures.push("Archive mismatch: "+a.preserved_path);}
  for(const e of expectedEntries)if(!same(e,cand.get(e.path)))failures.push("Expected entry mismatch: "+e.path);
  let citations=0;
  for(const [name,content]of Object.entries(indexContents)){
    const re=/^FILE: (.+)\r?\nSOURCE_HASH: ([0-9a-f]{40})\s*$/gm;let m;
    while((m=re.exec(content))!==null){citations++;if(cand.get(m[1])?.sha!==m[2])failures.push("Index mismatch "+name+": "+m[1]);}
  }
  const target=/<TARGET_PROBLEM_BEGIN>[\s\S]*?<TARGET_PROBLEM_END>/g;
  const oldT=oldCheckpoint.match(target),newT=newCheckpoint.match(target);
  if(!oldT?.length||JSON.stringify(oldT)!==JSON.stringify(newT))failures.push("Authoritative checkpoint target changed");
  for(const path of ["docs/research/TARGET.md","launch_message.txt"])if(!same(base.get(path),cand.get(path)))failures.push("Authoritative source changed: "+path);
  const actualBase=treeSha(baseTree.tree,hashes),actualCandidate=treeSha(candidateTree.tree,hashes);
  if(actualBase!==baseTree.sha)failures.push("Base tree SHA mismatch");
  if(candidateTree.sha&&actualCandidate!==candidateTree.sha)failures.push("Candidate tree SHA mismatch");
  return {scope:"Exact complete Git tree identity, old-leaf preservation, archive overlay, new blobs, current index identities and verbatim target; not mathematical proof verification",base_commit:baseCommit,base_tree:actualBase,candidate_tree:actualCandidate,base_files:base.size,candidate_files:cand.size,unchanged_base_files:unchanged,archived_changed_base_files:archived,archive_records:archives.length,source_index_citations:citations,expected_entries:expectedEntries.length,failures,complete_delta_verification:failures.length===0};
}

// This module's pure functions were executed in the connector continuation
// runtime against the actual GitHub recursive trees. It requires no network,
// credentials, or shell. A future local caller can pass parsed snapshot JSON.
// The pre-outage Python gates are separate evidence; this module does not
// pretend to re-execute them.
export { utf8Bytes, sha1Bytes, gitBlobSha, treeSha, verifyContinuation };
