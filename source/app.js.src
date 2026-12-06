const m=document.getElementById('menu');if(m)m.addEventListener('click',()=>document.body.classList.toggle('open'));
const q=document.getElementById('q');if(q){const cards=[...document.querySelectorAll('[data-s]')],chips=[...document.querySelectorAll('.chip')];let tag='all';
const run=()=>{const v=q.value.toLowerCase().trim();let n=0;cards.forEach(c=>{const ok=c.dataset.s.includes(v)&&(tag==='all'||c.dataset.t===tag);c.hidden=!ok;n+=ok});document.getElementById('empty').hidden=n>0;document.getElementById('count').textContent=n+' shown'};
q.addEventListener('input',run);chips.forEach(b=>b.onclick=()=>{chips.forEach(x=>x.classList.remove('on'));b.classList.add('on');tag=b.dataset.t;run()});run()}
