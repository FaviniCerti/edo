'use strict';
const crypto = require('node:crypto');
const {Parser} = require('n3');
const MAX = 1024 * 1024;
function checkCandidate(bytes) {
  if (!Buffer.isBuffer(bytes) || !bytes.length || bytes.length > MAX) throw Error('invalid byte length');
  const text = new TextDecoder('utf-8', {fatal:true}).decode(bytes);
  // Turtle only; no fetching imports or arbitrary external resources.
  const triples = new Parser({format:'Turtle'}).parse(text);
  if (!triples.length) throw Error('empty RDF');
  return {sha256:crypto.createHash('sha256').update(bytes).digest('hex'),
    size:bytes.length, triples:triples.length, format:'text/turtle'};
}
module.exports = {checkCandidate};
