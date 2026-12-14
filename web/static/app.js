'use strict';
const $ = id => document.getElementById(id);
let file = null, objectURL = null, version = 0;
const factor = () => Number($('brightness').value);
const text = (tag, content, className) => { const el = document.createElement(tag); el.textContent = content; if(className) el.className = className; return el; };
async function init(){
  try { const [h,c] = await Promise.all([fetch('/api/health'),fetch('/api/classes')]); if(!h.ok||!c.ok) throw Error(); const classes=await c.json(); classes.forEach((name,i)=>{const o=text('option',name);o.value=i;$('truth').append(o)}); $('health').textContent='Models ready';$('health').classList.add('ready'); }
  catch { $('health').textContent='Server unavailable'; }
}
function clearResult(){ $('results').hidden=true;$('empty').hidden=false; $('message').textContent=''; }
function selectFile(f){
  version++; clearResult(); if(objectURL) URL.revokeObjectURL(objectURL); objectURL=null; file=null;
  if(!f || !['image/jpeg','image/png','image/webp'].includes(f.type) || f.size>10*1024*1024){ $('original').hidden=true;$('drop-text').hidden=false;$('filename').textContent='No image selected';$('run').disabled=true;if(f)$('message').textContent='Choose a JPG, PNG or WebP under 10 MB.';return; }
  file=f; objectURL=URL.createObjectURL(f);$('original').src=objectURL;$('original').hidden=false;$('drop-text').hidden=true;$('filename').textContent=f.name;$('run').disabled=false;
}
$('file').addEventListener('change',e=>selectFile(e.target.files[0]));
for(const event of ['dragover','dragenter'])$('drop').addEventListener(event,e=>{e.preventDefault();$('drop').classList.add('drag')});
$('drop').addEventListener('dragleave',()=> $('drop').classList.remove('drag'));
$('drop').addEventListener('drop',e=>{e.preventDefault();$('drop').classList.remove('drag');selectFile(e.dataTransfer.files[0])});
$('brightness').addEventListener('input',()=>{$('factor').value=factor().toFixed(2)+'×';if(!$('results').hidden)$('message').textContent='Brightness changed. Compare again to update results.'});
$('truth').addEventListener('change',()=>{if(!$('results').hidden)$('message').textContent='Reference label changed. Compare again to update results.'});
$('reset').addEventListener('click',()=>{$('file').value='';$('brightness').value=1;$('factor').value='1.00×';$('truth').value=-1;selectFile(null)});
function render(data){ $('preview').src=data.preview;$('used-factor').textContent=Number(data.brightness).toFixed(2)+'× brightness';$('comparisons').replaceChildren();for(const arm of ['E1','E2']){const info=data.models[arm], top=info.top[0], card=text('article','', 'prediction '+(arm==='E2'?'improved':'baseline'));card.append(text('div',arm+(arm==='E1'?' / Baseline':' / Brightness-trained'),'model-title'),text('div',top.label,'disease'),text('div',(100*top.score).toFixed(2)+'%','score'),text('div',info.correct===null?'Softmax score · no reference label':info.correct?'Matches reference label':'Does not match reference label','verdict'));for(const row of info.top){const wrap=text('div','','prob-row'),label=text('div','','prob-label'),track=text('div','','track'),fill=text('div','','fill');label.append(text('span',row.label),text('span',(100*row.score).toFixed(1)+'%'));fill.style.width=(100*row.score)+'%';track.append(fill);wrap.append(label,track);card.append(wrap)}$('comparisons').append(card)}$('empty').hidden=true;$('results').hidden=false; }
$('run').addEventListener('click',async()=>{if(!file)return;const seq=++version, body=new FormData();body.append('image',file);body.append('brightness',String(factor()));body.append('truth',$('truth').value);$('run').disabled=true;$('message').textContent='Running both saved checkpoints…';try{const res=await fetch('/api/predict',{method:'POST',body});const data=await res.json();if(seq!==version)return;if(!res.ok)throw Error(typeof data.detail==='string'?data.detail:'Prediction failed.');render(data);$('message').textContent='Comparison complete.';}catch(e){if(seq===version)$('message').textContent=e.message||'Unable to run inference.';}finally{if(seq===version)$('run').disabled=!file}});
init();
