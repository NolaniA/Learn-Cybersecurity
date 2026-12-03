(function(root){
'use strict';
const fresh=()=>({version:1,done:{},notes:{},attempts:{}});
const key=(lesson,i)=>`${lesson.id}:${i}`;
const flat=course=>course.lessons.flatMap(lesson=>lesson.steps.map((step,i)=>({lesson,step,i,key:key(lesson,i)})));
function normalize(course,raw){
 if(!raw||raw.version!==1||typeof raw.done!=='object'||!raw.done||Array.isArray(raw.done))throw Error('Invalid progress schema/version');
 const out=fresh();let prefix=true;
 for(const item of flat(course)){
  const k=item.key;const note=raw.notes?.[k];if(item.step.kind==='lab'&&typeof note==='string')out.notes[k]=note.slice(0,20000);
  const a=raw.attempts?.[k];if(Number.isSafeInteger(a)&&a>=0)out.attempts[k]=a;
  if(prefix&&raw.done[k]===true&&(item.step.kind!=='lab'||(out.notes[k]||'').trim().length>=10))out.done[k]=true;else prefix=false;
 }
 return out;
}
function canOpen(course,p,lesson,i){const all=flat(course);const n=all.findIndex(x=>x.key===key(lesson,i));return n>=0&&all.slice(0,n).every(x=>p.done[x.key]===true);}
function submit(course,p,lesson,i,choice,note=''){
 if(!canOpen(course,p,lesson,i))return {ok:false,message:'ต้องผ่าน Step ก่อนหน้า'};
 const s=lesson.steps[i],k=key(lesson,i);
 if(!Number.isInteger(choice)||choice<0||choice>=s.options.length)return {ok:false,message:'กรุณาเลือกคำตอบ'};
 if(s.kind==='lab'&&note.trim().length<10)return {ok:false,message:'บันทึกผล Lab อย่างน้อย 10 ตัวอักษร'};
 if(s.kind==='lab')p.notes[k]=note.slice(0,20000);
 p.attempts[k]=(p.attempts[k]||0)+1;
 if(choice!==s.answer)return {ok:false,message:'ยังไม่ถูก ลองทบทวนเนื้อหาและตอบอีกครั้ง'};
 p.done[k]=true;return {ok:true,message:s.explanation};
}
function stats(course,p){const all=flat(course);const n=all.filter(x=>p.done[x.key]===true).length;return {n,total:all.length,percent:Math.round(100*n/all.length),lessons:course.lessons.filter(l=>l.steps.every((_,i)=>p.done[key(l,i)]===true)).length};}
function resume(course,p){const all=flat(course);return all.find(x=>!p.done[x.key])||all[all.length-1];}
const model={fresh,key,flat,normalize,canOpen,submit,stats,resume};if(typeof module!=='undefined')module.exports=model;else root.CourseModel=model;
})(typeof globalThis!=='undefined'?globalThis:this);
