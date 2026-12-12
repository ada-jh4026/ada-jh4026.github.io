const $ = s => document.querySelector(s);
const root = document.documentElement;
$('#theme').onclick = () => {
  root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
  try { localStorage.setItem('theme', root.dataset.theme); } catch {}
  surface();
};

// A mesh of the decaying wave u(x,t) over two periods.
function surface() {
  const canvas = $('#surface');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  ctx.clearRect(0,0,1080,600);
  ctx.lineWidth = 2;
  const project = (x,t) => [30 + x*190 + t*144, 353 - t*106 + x*19 - Math.sin(Math.PI*x)*Math.exp(-t)*176];
  for (let j=36; j>=0; j--) {
    const t = j/18;
    ctx.beginPath();
    for (let k=0; k<=240; k++) ctx.lineTo(...project(k/60,t));
    ctx.strokeStyle = j===0 ? '#f87f74' : 'hsl('+(247+j*1.25)+' 74% '+(root.dataset.theme==='dark'?74:59)+'%)';
    ctx.lineWidth = j===0 ? 6 : 2.3;
    ctx.stroke();
  }
  for (let k=0; k<=80; k++) {
    ctx.beginPath();
    for (let j=0; j<=36; j++) ctx.lineTo(...project(k/20,j/18));
    ctx.lineWidth=1.5; ctx.strokeStyle='rgba(145,124,223,.48)'; ctx.stroke();
  }
}
surface();

if ($('#search')) {
  const input = $('#search');
  let topic = 'all', index = {};
  function filter() {
    const term = input.value.trim().toLowerCase();
    let count = 0;
    for (const a of document.querySelectorAll('.row')) {
      const text = a.textContent.toLowerCase() + ' ' + (index[a.pathname] || '');
      a.hidden = (topic !== 'all' && a.dataset.topic !== topic) || !text.includes(term);
      if (!a.hidden) count++;
    }
    $('#empty').hidden = count > 0;
  }
  input.value = new URLSearchParams(location.search).get('keyword') || '';
  input.oninput = filter;
  for (const button of document.querySelectorAll('[data-filter]')) button.onclick=()=>{
    $('.chosen').classList.remove('chosen');
    button.classList.add('chosen');
    topic=button.dataset.filter;
    filter();
  };
  fetch('/search/index.json').then(r=>r.json()).then(data=>{index=data;filter();});
}

if ($('#round')) {
  fetch('/assets/load.json').then(r=>r.json()).then(data=>{
    const slider=$('#round');
    const max=Math.max(2,...data.counts.flatMap(row=>row.map((n,i)=>n/data.uniform_expected_counts[i])));
    function update() {
      const j=Number(slider.value);
      $('#step').textContent=(j+1)+' / '+data.steps.length+' · Step '+data.steps[j];
      $('#bars').innerHTML=data.counts[j].map((n,i)=>{
        const expected=data.uniform_expected_counts[i], ratio=n/expected;
        return '<div class="bar" title="'+n+' / '+expected.toFixed(2)+'"><span>D'+i+'</span><div class="track"><div style="width:'+100*ratio/max+'%"></div></div><strong>'+ratio.toFixed(2)+'×</strong></div>';
      }).join('');
      $('#bars').style.setProperty('--baseline',100/max+'%');
    }
    slider.oninput=update;
    update();
  });
}
const article = $('.article-content');
if (article) {
  const headings = article.querySelectorAll('h2[id]');
  if (headings.length > 1) {
    const toc = document.createElement('details');
    toc.innerHTML = '<summary>Contents</summary>';
    for (const heading of headings) {
      const a = document.createElement('a');
      a.href = '#' + heading.id;
      a.textContent = heading.textContent;
      toc.append(a);
    }
    const title = article.querySelector('h1');
    if (title) title.after(toc);
    else article.prepend(toc);
  }
}
if (window.renderMathInElement) renderMathInElement($('article'),{
  delimiters:[['$$','$$'],['$','$'],['\\(','\\)'],['\\[','\\]']].map(([left,right],i)=>({left,right,display:i===0||i===3}))
});
