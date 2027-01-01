#!/usr/bin/env node
// Atlas consumer gate (schema 2.1). Run before publishing, with the candidate
// mirrored into latest/ and vX.Y.Z/. Do not modify the artifacts on failure.
import fs from 'node:fs'
import path from 'node:path'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
const root='https://raw.githubusercontent.com/maximatique/CharlyNE/main/releases/'
const canonical=x=>Array.isArray(x)?'['+x.map(canonical).join(',')+']':x!==null&&typeof x==='object'?'{'+Object.keys(x).sort().map(k=>JSON.stringify(k)+':'+canonical(x[k])).join(',')+'}':JSON.stringify(x)
const sha=x=>createHash('sha256').update(x).digest('hex')
const base=process.argv[2]||'releases'
const latest=path.join(base,'latest'), read=(dir,file)=>fs.readFileSync(path.join(dir,file))
const m=JSON.parse(read(latest,'manifest.json'))
assert.match(m.release,/^v\d+\.\d+\.\d+$/)
assert.equal(m.schema_version,'2.1')
assert.equal(m.pointeur_latest,true)
assert.equal(m.latest_release,m.release)
assert.equal(m.manifest_url,root+'latest/manifest.json')
assert.equal(m.kb_core_url,root+'latest/kb-core.json')
assert.equal(m.manifest_versionne_url,root+m.release+'/manifest.json')
assert.equal(m.kb_core_versionne_url,root+m.release+'/kb-core.json')
assert(Number.isFinite(Date.parse(m.published_at)))
const vdir=path.join(base,m.release)
for(const file of ['manifest.json','kb-core.json'])assert(read(latest,file).equals(read(vdir,file)),file+' latest/versionnée différents')
const {manifest,...data}=JSON.parse(read(latest,'kb-core.json'))
for(const key of ['sha256','schema_version','counts','kb_version','fiche_model_version'])assert.equal(canonical(m[key]),canonical(manifest[key]),key)
assert.equal(sha(canonical(data)),m.sha256,'empreinte canonique')
for(const key of ['concepts','knowledge','sources','extraits','fiches','competences','index','relations']){
 const n=key==='relations'?Object.values(data[key]).reduce((a,v)=>a+v.length,0):Object.keys(data[key]).length
 assert.equal(n,m.counts[({index:'index_terms',extraits:'extraits_index'})[key]||key],key)
}
assert(data.fiches.length&&new Set(data.fiches.map(f=>f.id)).size===data.fiches.length)
for(const f of data.fiches){
 assert.match(f.id,/^[\w-]+$/)
 assert.equal(typeof f.body,'string')
 assert(['vrai-faux','programme','coaching','faq','complement','chiffre','objection'].includes(f.format),'Format consommateur inconnu: '+f.id)
 if(f.format==='chiffre')assert.equal(f.type,'CHIFFRE')
 if(f.format==='objection'){
  assert.equal(f.type,'ARGUMENTAIRE','Type objection incorrect : '+f.id)
  assert([f.title,f.objection,f.reponse_courte,f.body].every(v=>typeof v==='string'&&v.trim().length>0),'Objection incomplète : '+f.id)
  assert(['knowledge','proofs','questions','related','limites'].every(k=>Array.isArray(f[k])),'Structure objection incorrecte : '+f.id)
 }
}
console.log('PASS Atlas → David Pocket: '+m.release+' / '+data.fiches.length+' fiches; latest et versionnée identiques; empreinte, compteurs, formats')
