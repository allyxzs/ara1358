"""Trilingual page (EN default, PT, ES) served locally."""

PAGINA = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Craft Explorer</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',sans-serif;background:radial-gradient(1000px 600px at 85% -10%,#4d1630,transparent),linear-gradient(160deg,#200d16,#120810 60%,#1d0f18);color:#f7f2ea;min-height:100vh}
.wrap{max-width:1180px;margin:0 auto;padding:28px 20px 48px}

.top{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between}
.brand{display:flex;gap:14px;align-items:center;flex-wrap:wrap}
.badge{background:linear-gradient(135deg,#d94f8e,#f08a4b);color:#1c1008;font-weight:800;border-radius:999px;padding:8px 16px;letter-spacing:.06em}
h1{font-size:clamp(28px,5vw,52px);margin:0;line-height:1.05}
.sub{color:#e8dccb;opacity:.85;max-width:720px;font-size:17px;line-height:1.5}
.langs{display:flex;gap:8px;flex-wrap:wrap}
.langs button,.pill{border:1px solid rgba(255,255,255,.35);background:rgba(255,255,255,.08);color:#fff;border-radius:999px;padding:9px 18px;font-weight:700;cursor:pointer;backdrop-filter:blur(8px)}
.langs button.on{background:#d94f8e;color:#1c1008;border-color:#d94f8e}
.hero{margin:26px 0;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16);border-radius:28px;padding:26px;backdrop-filter:blur(14px);box-shadow:0 24px 60px rgba(0,0,0,.35);position:relative;overflow:hidden}
.hero h2{margin:0 0 18px;font-size:20px;letter-spacing:.04em;text-transform:uppercase;color:#d94f8e}
.metrics{display:flex;flex-wrap:wrap;gap:16px}
.metric{flex:1 1 180px;background:rgba(0,0,0,.28);border:1px solid rgba(255,255,255,.14);border-radius:20px;padding:18px}
.metric b{display:block;font-size:clamp(34px,6vw,56px);line-height:1;color:#fff}
.metric span{color:#e8dccb;opacity:.85;font-size:14px}
.panel{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.15);border-radius:24px;padding:22px;backdrop-filter:blur(12px)}
textarea{width:100%;min-height:150px;border-radius:16px;border:1px solid rgba(255,255,255,.25);background:rgba(0,0,0,.35);color:#fff;padding:14px;font-family:ui-monospace,monospace;font-size:13px}
.actions{display:flex;flex-wrap:wrap;gap:12px;margin:14px 0}
.actions button{border:0;border-radius:999px;padding:12px 26px;font-weight:800;cursor:pointer;font-size:15px}
#btnDemo{background:linear-gradient(135deg,#d94f8e,#f08a4b);color:#1c1008}
#btnRun{background:rgba(255,255,255,.12);color:#fff;border:1px solid rgba(255,255,255,.35)}
h2.results{margin:30px 0 6px}
.note{color:#e8dccb;opacity:.8;line-height:1.5}
.items{margin-top:16px}
.card{background:linear-gradient(160deg,rgba(255,255,255,.11),rgba(255,255,255,.04));border:1px solid rgba(255,255,255,.17);border-radius:20px;padding:18px;backdrop-filter:blur(10px)}
.card h3{margin:0 0 6px;font-size:19px;overflow-wrap:anywhere}
.card .meta{color:#e8dccb;opacity:.85;font-size:14px;overflow-wrap:anywhere}
.card .val{font-size:40px;font-weight:800;color:#d94f8e;margin:10px 0 2px}
.card .vlab{font-size:13px;text-transform:uppercase;letter-spacing:.08em;opacity:.75}
.card .cnote{margin-top:10px;color:#fff;opacity:.92}
footer{margin-top:36px;opacity:.7;font-size:14px;line-height:1.6}
.nodemap{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px}
.nodemap .card{position:relative;overflow:hidden}
.nodemap .card::after{content:'';position:absolute;right:-26px;top:-26px;width:92px;height:92px;border-radius:50%;background:radial-gradient(circle,rgba(217,79,142,.55),transparent 70%)}
.nodemap .val{text-shadow:0 0 24px rgba(217,79,142,.65)}
@media(max-width:640px){.wrap{padding:18px 14px 36px}.hero,.panel{padding:18px}}
</style>
</head>
<body>

<div class="wrap">
<header class="top">
<div class="brand"><span class="badge">ARA 1358</span><h1 data-i18n="title"></h1></div>
<nav class="langs" aria-label="Language">
<button type="button" data-lang="en">EN</button>
<button type="button" data-lang="pt">PT</button>
<button type="button" data-lang="es">ES</button>
</nav>
</header>
<p class="sub" data-i18n="subtitle"></p>
<section class="hero">
<h2 data-i18n="hero"></h2>
<div class="constel"><i style="left:6%;top:62%"></i><i style="left:26%;top:22%"></i><i style="left:48%;top:58%"></i><i style="left:68%;top:18%"></i><i style="left:88%;top:52%"></i></div><style>.constel{position:relative;height:110px;margin-bottom:16px;border-radius:18px;background:radial-gradient(420px 140px at 50% 50%,rgba(217,79,142,.22),transparent)}.constel::before{content:"";position:absolute;inset:0;background:linear-gradient(24deg,transparent 49.6%,rgba(240,138,75,.5) 50%,transparent 50.4%),linear-gradient(-18deg,transparent 49.6%,rgba(217,79,142,.5) 50%,transparent 50.4%)}.constel i{position:absolute;width:18px;height:18px;border-radius:50%;background:#d94f8e;box-shadow:0 0 18px rgba(217,79,142,.9)}</style>
<div class="metrics">
<div class="metric"><b id="m1">–</b><span data-i18n="metric1"></span></div>
<div class="metric"><b id="m2">–</b><span data-i18n="metric2"></span></div>
<div class="metric"><b id="m3">–</b><span data-i18n="metric3"></span></div>
</div>
</section>
<section class="panel">
<label for="input" data-i18n="input"></label>
<textarea id="input" spellcheck="false"></textarea>
<div class="actions">
<button type="button" id="btnDemo" data-i18n="demo"></button>
<button type="button" id="btnRun" data-i18n="run"></button>
</div>
<p class="note" data-i18n="note"></p>
</section>
<h2 class="results" data-i18n="results"></h2>
<p class="note" id="status" data-i18n="empty"></p>
<div class="items nodemap" id="items"></div>
<footer data-i18n="footer"></footer>
</div>
<script>
var I18N={en:{"title":"Craft Explorer","subtitle":"Discovers connections and curiosities across craft pieces — techniques, materials, regions and tags become a map where hubs, bridges and rare links surface.","demo":"Load demo pieces","run":"Explore connections","input":"Pieces JSON (name, technique, material, region, tags)","results":"Technique map, strongest hubs first","empty":"Load the demo or paste pieces to explore.","metric1":"nodes on the map","metric2":"connections found","metric3":"average degree","value":"connections (degree)","note":"Two nodes connect when they share a piece. Curiosities highlight the strongest pair and the rarest node. Everything runs locally; nothing leaves this machine.","footer":"ARA 1358 · Local and private · 127.0.0.1:13580 · A curiosity map over your data — co-occurrence is not proof of historical influence.","loading":"Mapping connections…","error":"Could not explore those pieces","hero":"Map of techniques","note_a":"Hub of the map — many crafts pass through here.","note_b":"A well-connected crossing between crafts.","note_c":"A quieter node — a curiosity worth asking about."},pt:{"title":"Explorador de Artesanato","subtitle":"Descobre conexões e curiosidades entre peças de artesanato — técnicas, materiais, regiões e etiquetas viram um mapa onde centros, pontes e elos raros aparecem.","demo":"Carregar peças de demonstração","run":"Explorar conexões","input":"JSON de peças (name, technique, material, region, tags)","results":"Mapa de técnicas, centros mais fortes primeiro","empty":"Carregue a demonstração ou cole peças para explorar.","metric1":"nós no mapa","metric2":"conexões encontradas","metric3":"grau médio","value":"conexões (grau)","note":"Dois nós se conectam quando compartilham uma peça. As curiosidades destacam o par mais forte e o nó mais raro. Tudo roda localmente; nada sai desta máquina.","footer":"ARA 1358 · Local e privado · 127.0.0.1:13580 · Mapa de curiosidades sobre os seus dados — coocorrência não é prova de influência histórica.","loading":"Mapeando conexões…","error":"Não foi possível explorar essas peças","hero":"Mapa de técnicas","note_a":"Centro do mapa — muitos ofícios passam por aqui.","note_b":"Um cruzamento bem conectado entre ofícios.","note_c":"Nó mais quieto — uma curiosidade para perguntar."},es:{"title":"Explorador de Artesanía","subtitle":"Descubre conexiones y curiosidades entre piezas de artesanía — técnicas, materiales, regiones y etiquetas se vuelven un mapa donde aparecen centros, puentes y enlaces raros.","demo":"Cargar piezas de demostración","run":"Explorar conexiones","input":"JSON de piezas (name, technique, material, region, tags)","results":"Mapa de técnicas, centros más fuertes primero","empty":"Carga la demostración o pega piezas para explorar.","metric1":"nodos en el mapa","metric2":"conexiones halladas","metric3":"grado medio","value":"conexiones (grado)","note":"Dos nodos se conectan cuando comparten una pieza. Las curiosidades destacan el par más fuerte y el nodo más raro. Todo corre localmente; nada sale de esta máquina.","footer":"ARA 1358 · Local y privado · 127.0.0.1:13580 · Mapa de curiosidades sobre tus datos — la coocurrencia no es prueba de influencia histórica.","loading":"Mapeando conexiones…","error":"No se pudieron explorar esas piezas","hero":"Mapa de técnicas","note_a":"Centro del mapa — muchos oficios pasan por aquí.","note_b":"Un cruce bien conectado entre oficios.","note_c":"Nodo más tranquilo — una curiosidad para preguntar."}};
var LANG='en';
function t(k){return I18N[LANG][k]||k;}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
function applyLang(lang){
  LANG=I18N[lang]?lang:'en';
  document.documentElement.lang=LANG==='pt'?'pt-BR':LANG;
  document.title=t('title');
  var nodes=document.querySelectorAll('[data-i18n]');
  for(var i=0;i<nodes.length;i++){nodes[i].textContent=t(nodes[i].getAttribute('data-i18n'));}
  var btns=document.querySelectorAll('[data-lang]');
  for(var j=0;j<btns.length;j++){btns[j].className=btns[j].getAttribute('data-lang')===LANG?'on':'';}
  try{localStorage.setItem('ara1358-lang',LANG);}catch(e){}
  if(window.__last)render(window.__last);
}
function render(data){
  window.__last=data;
  document.getElementById('m1').textContent=data.metrics[0];
  document.getElementById('m2').textContent=data.metrics[1];
  document.getElementById('m3').textContent=data.metrics[2];
  document.getElementById('status').textContent='';
  var html='';
  for(var i=0;i<data.items.length;i++){
    var it=data.items[i];
    html+='<article class="card"><h3>'+esc(it.title)+'</h3><div class="meta">'+esc(it.meta)+'</div>'
      +'<div class="val">'+esc(it.value)+'</div><div class="vlab">'+esc(t('value'))+'</div>'
      +'<p class="cnote">'+esc(t(it.note))+'</p></article>';
  }
  document.getElementById('items').innerHTML=html;
}
function loadDemo(){
  document.getElementById('status').textContent=t('loading');
  fetch('/api/demo').then(function(r){return r.json();}).then(function(d){
    render(d);
    document.getElementById('input').value=JSON.stringify(d.input,null,2);
  }).catch(function(){document.getElementById('status').textContent=t('error');});
}
function run(){
  var payload;
  try{payload=JSON.parse(document.getElementById('input').value);}
  catch(e){document.getElementById('status').textContent=t('error');return;}
  document.getElementById('status').textContent=t('loading');
  fetch('/api/explore',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)})
    .then(function(r){return r.json();}).then(function(d){
      if(d.error){document.getElementById('status').textContent=t('error')+': '+d.error;return;}
      render(d);
    }).catch(function(){document.getElementById('status').textContent=t('error');});
}
var btns=document.querySelectorAll('[data-lang]');
for(var i=0;i<btns.length;i++){(function(b){b.addEventListener('click',function(){applyLang(b.getAttribute('data-lang'));});})(btns[i]);}
document.getElementById('btnDemo').addEventListener('click',loadDemo);
document.getElementById('btnRun').addEventListener('click',run);
var saved=null;
try{saved=localStorage.getItem('ara1358-lang');}catch(e){}
applyLang(saved||'en');
loadDemo();
</script>
</body>
</html>
"""
