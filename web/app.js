'use strict';
let course=[],progress,token,selected,busy=false,notice=null;
const names=['Foundation','Machine Learning','Model Evaluation','Advanced ML','Deep Learning & AI','MLOps & Expert'];
const $=id=>document.getElementById(id);
const el=(tag,txt,cls)=>{const n=document.createElement(tag);if(txt!==undefined)n.textContent=txt;if(cls)n.className=cls;return n;};
const step=id=>progress.lessons[id].step;
const locked=id=>course.slice(0,course.findIndex(l=>l.id===id)).some(l=>step(l.id)!==4);
const first=()=>course.find(l=>step(l.id)!==4)?.id||course.at(-1).id;
function button(txt,fn,cls='primary'){const b=el('button',txt,cls);b.disabled=busy;b.onclick=fn;return b;}
function render(){
 const done=course.filter(l=>step(l.id)===4).length, pct=Math.round(done/course.length*100);
 $('percent').textContent=pct+'%';$('bar').style.width=pct+'%';$('count').textContent=`${done} / ${course.length} บทเรียนผ่าน`; $('total').textContent=course.length+' บท';
 const nav=$('nav');nav.replaceChildren();
 names.forEach((name,i)=>{nav.append(el('div',`LEVEL ${i+1} · ${name}`,'level'));course.filter(l=>l.level===i+1).forEach(l=>{const b=el('button',undefined,'lesson'+(selected===l.id?' active':''));b.disabled=busy||locked(l.id);b.append(el('span',step(l.id)===4?'✓':locked(l.id)?'🔒':'○','mark'),el('span',`${l.id} · ${l.title}`));b.onclick=()=>{selected=l.id;notice=null;render();};nav.append(b);});});
 $('resume').disabled=busy;$('resume').onclick=()=>{selected=first();notice=null;render();};
 const l=course.find(l=>l.id===selected),s=step(l.id),m=$('main');m.replaceChildren();
 m.append(el('div',`LEVEL ${l.level} / LESSON ${l.id}`,'eyebrow'),el('h1',l.title),el('p','เครื่องมือ: '+l.tools,'muted'));
 const steps=el('div',undefined,'steps');['1. Learn','2. Quiz 1','3. Quiz 2','4. Hands-on Lab'].forEach((v,i)=>steps.append(el('div',v,i<s?'step done':i===s?'step current':'step')));m.append(steps);
 const lesson=el('section',undefined,'panel');lesson.append(el('h2','แนวคิดและทฤษฎี'),el('p',l.theory),el('h3','ตัวอย่าง'),el('div',l.example,'example'));const a=el('a','อ่านเอกสารเพิ่มเติม ↗');a.href=l.ref;a.target='_blank';a.rel='noopener noreferrer';lesson.append(a);m.append(lesson);
 const p=el('section',undefined,'panel');
 if(notice)p.append(el('div',notice.text,'feedback '+(notice.ok?'success':'error')));
 if(s===0)p.append(el('h2','เริ่มบทเรียน'),el('p','อ่านเนื้อหาและตัวอย่างด้านบน จากนั้นไปตอบคำถาม'),button('เริ่ม Quiz 1',()=>act('read')));
 if(s===1||s===2){const q=l.questions[s-1];p.append(el('h2',`Quiz ${s} / 2`),el('p',q.prompt));q.options.forEach((o,i)=>{const label=el('label',undefined,'choice'),r=el('input');r.type='radio';r.name='answer';r.value=i;r.disabled=busy;label.append(r,document.createTextNode(o));p.append(label);});p.append(button('ตรวจคำตอบ',()=>{const r=document.querySelector('input[name=answer]:checked');if(!r){notice={ok:false,text:'เลือกคำตอบก่อน'};render();return;}act('quiz',Number(r.value));}));}
 if(s===3){p.append(el('h2','Hands-on Lab'),el('p',l.task),el('h3','ขั้นตอน'),el('p','1. เปิดไฟล์ exercise.py ใน VS Code หรือ editor ของคุณ\n2. แก้ TODO ให้ตรงกับโจทย์\n3. บันทึกไฟล์ แล้วกด Run Tests ด้านล่าง'),el('pre',`labs/${l.id}/exercise.py\n\n# ตรวจใน terminal ได้ด้วย\npython check.py ${l.id}`));const d=el('details');d.append(el('summary','Hint'),el('p',l.hint));p.append(d,button(busy?'กำลังรัน tests…':'Run Tests',()=>act('lab')));}
 if(s===4){p.append(el('h2','ผ่านบทเรียนแล้ว ✓','success'),el('p',`Quiz attempts: ${progress.lessons[l.id].attempts.join(' / ')} · Lab attempts: ${progress.lessons[l.id].lab_attempts}`),el('h3','โจทย์ที่ทำ'),el('p',l.task),button('ดูเฉลยตัวอย่าง',async()=>{try{const r=await fetch('/api/solution/'+l.id);const j=await r.json();if(!r.ok)throw Error(j.error);p.append(el('pre',j.code));}catch(e){p.append(el('div',e.message,'feedback error'));}},'secondary'));const next=course[course.findIndex(x=>x.id===l.id)+1];if(next)p.append(document.createTextNode(' '),button('บทเรียนถัดไป →',()=>{selected=next.id;notice=null;render();}));else p.append(el('p','จบหลักสูตร! ทำ portfolio และทดลองกับข้อมูลใหม่เพื่อพัฒนาทักษะต่อ'));}
 m.append(p);
}
async function act(action,choice){if(busy)return;busy=true;notice=null;render();try{const r=await fetch('/api/action',{method:'POST',headers:{'Content-Type':'application/json','X-Course-Token':token},body:JSON.stringify({id:selected,action,choice})});const j=await r.json();if(!r.ok)throw Error(j.error);progress=j.progress;if(j.feedback)notice={ok:j.ok,text:j.feedback};}catch(e){notice={ok:false,text:e.message};}finally{busy=false;render();}}
async function start(){try{const r=await fetch('/api/state');const j=await r.json();if(!r.ok)throw Error(j.error);({course,progress,token}=j);selected=first();render();}catch(e){$('main').textContent='โหลดหลักสูตรไม่สำเร็จ: '+e.message;}}
start();
