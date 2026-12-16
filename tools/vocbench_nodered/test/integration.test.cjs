'use strict';
const {test,before,after} = require('node:test');
const assert = require('node:assert/strict');
const http = require('node:http');
const {once} = require('node:events');
const fs = require('node:fs/promises');
const os = require('node:os');
const path = require('node:path');
const crypto = require('node:crypto');
const express = require('express');
const RED = require('node-red');
const {checkCandidate} = require('../candidate.cjs');
const fixture = Buffer.from('@prefix ex: <urn:synthetic:> .\nex:asset a ex:Class ; ex:label "test" .\n');
let mode='valid', mock, server, dir, base, requests=0, running=false;
const listen = server => new Promise((resolve,reject)=>{
  server.once('error',reject);server.listen(0,'127.0.0.1',()=>resolve(server.address().port));
});
before(async()=>{
  mock=http.createServer((req,res)=>{
    requests++;
    assert.equal(req.method,'GET');assert.equal(req.url,'/fixture/export');
    if(mode==='error'){res.writeHead(503);return res.end('unavailable');}
    if(mode==='redirect'){res.writeHead(302,{Location:'/forbidden'});return res.end();}
    if(mode==='disconnect'){return req.socket.destroy();}
    res.setHeader('Content-Type',mode==='wrong-mime'?'text/html':'text/turtle');
    res.end(mode==='invalid'?'not valid Turtle !':mode==='empty'?'':mode==='large'?Buffer.alloc(1024*1024+1,65):fixture);
  });
  process.env.EDO_MOCK_PORT=String(await listen(mock));
  dir=await fs.mkdtemp(path.join(os.tmpdir(),'edo-nr-test-'));
  await fs.copyFile(path.join(__dirname,'../flows.json'),path.join(dir,'flows.json'));
  const app=express();server=http.createServer(app);
  RED.init(server,{userDir:dir,flowFile:'flows.json',httpAdminRoot:false,httpNodeRoot:'/api',
    functionGlobalContext:{checkCandidate}, httpRequestTimeout:3000,
    logging:{console:{level:'warn',metrics:false,audit:false}},disableEditor:true});
  app.use('/api',RED.httpNode);
  base='http://127.0.0.1:'+await listen(server)+'/api/candidate';
  const started=once(RED.events,'flows:started',{signal:AbortSignal.timeout(10000)});
  await RED.start();running=true;await started;
});
after(async()=>{
  if(running) await RED.stop();
  if(server) await new Promise(r=>{server.closeAllConnections();server.close(r);});
  if(mock) await new Promise(r=>{mock.closeAllConnections();mock.close(r);});
  if(dir) await fs.rm(dir,{recursive:true,force:true});
  delete process.env.EDO_MOCK_PORT;
});
async function run(next){
  mode=next;
  const response=await fetch(base,{method:'POST',headers:{'Content-Type':'application/json'},body:'{}',signal:AbortSignal.timeout(10000)});
  return {http:response.status, body:await response.json()};
}
test('real Node-RED HTTP flow returns draft RDF integrity',async()=>{
  const {http,body}=await run('valid');
  assert.equal(http,200);assert.equal(body.status,'candidate-only');
  assert.equal(body.sha256,crypto.createHash('sha256').update(fixture).digest('hex'));
  assert.equal(body.size,fixture.length);assert.equal(body.triples,2);
  assert.equal(body.approved,false);assert.equal(body.published,false);
});
test('repeated export produces equal digest',async()=>{
  const a=await run('valid'),b=await run('valid');assert.deepEqual(a.body,b.body);
});
for(const type of ['error','wrong-mime','invalid','empty','large','disconnect','redirect']){
  test('reject '+type,async()=>{
    const before=requests;
    const {http,body}=await run(type);
    assert.equal(http,502);assert.equal(body.status,'rejected');
    assert.equal(requests,before+1,'no retry or redirect');
  });
}
