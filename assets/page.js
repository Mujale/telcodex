/* Shared page engine for telcodex.io topic pages.
   Each page sets window.PAGE = { md: "<file>.md", key: "<topicKey>" } before this loads.
   Renders markdown into #doc, builds the TOC, injects Related topics, wires consent. */

/* ---------- Topic registry (for nav active-state + related links) ---------- */
const TOPICS = [
  { key:"standardization", url:"standardization.html", nav:"Standardization & Timeline", title:"Standardization & Timeline", blurb:"Release 20 vs 21 and the approved 6G freeze dates." },
  { key:"features",        url:"features.html",        nav:"Features",                   title:"6G Features",            blurb:"Sub-THz, AI-native radio, ISAC, ambient IoT and more." },
  { key:"architecture",    url:"architecture.html",    nav:"Network Architecture",       title:"Network Architecture",   blurb:"How the RAN and core evolve for 6G, with diagrams." },
  { key:"ran",             url:"ran.html",             nav:"RAN",                        title:"6G RAN",                 blurb:"The radio access network: spectrum, air interface, MIMO." },
  { key:"core",            url:"core.html",            nav:"Core",                       title:"6G Core",                blurb:"The next-generation core and service-based architecture." },
  { key:"management",      url:"management.html",      nav:"Network Management",         title:"Network Management",     blurb:"Intent-driven, AI-assisted, closed-loop operation." },
  { key:"isac",            url:"isac.html",            nav:null,                         title:"ISAC",                   blurb:"Integrated Sensing and Communication — sensing over the network." }
];

/* ---------- Markdown renderer ---------- */
function esc(s){return s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");}
function attrEsc(s){return esc(s).replace(/"/g,"&quot;");}
function slugId(t){return t.toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/^-+|-+$/g,"");}
let usedGlossIds=new Set();
function inline(s){
  s=esc(s);
  s=s.replace(/!\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g,'<img alt="$1" src="$2" loading="lazy" decoding="async" />');
  s=s.replace(/\[([^\]]+)\]\(([^)]+)\)/g,'<a href="$2">$1</a>');
  s=s.replace(/`([^`]+)`/g,'<code>$1</code>');
  s=s.replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>');
  s=s.replace(/\*([^*]+)\*/g,'<em>$1</em>');
  return s;
}
function renderTable(rows){
  const cells=r=>r.trim().replace(/^\||\|$/g,"").split("|").map(c=>c.trim());
  const head=cells(rows[0]);
  let html='<div class="table-wrap"><table><thead><tr>';
  head.forEach(h=>html+="<th>"+inline(h)+"</th>");
  html+="</tr></thead><tbody>";
  for(let i=2;i<rows.length;i++){
    if(!rows[i].trim())continue;
    html+="<tr>";cells(rows[i]).forEach(c=>html+="<td>"+inline(c)+"</td>");html+="</tr>";
  }
  return html+"</tbody></table></div>";
}
function mdToHtml(md){
  const lines=md.replace(/\r\n/g,"\n").split("\n");
  let out=[],i=0;
  const isSep=s=>/^\s*\|?[\s:|-]+\|[\s:|-]*$/.test(s)&&s.includes("-");
  while(i<lines.length){
    let line=lines[i];
    if(/^\s*$/.test(line)){i++;continue;}
    if(/^\s*---\s*$/.test(line)){out.push("<hr/>");i++;continue;}
    const h=line.match(/^(#{1,6})\s+(.*)$/);
    if(h){out.push(`<h${h[1].length}>${inline(h[2])}</h${h[1].length}>`);i++;continue;}
    if(/^\s*>\s?/.test(line)){
      let buf=[];
      while(i<lines.length&&/^\s*>\s?/.test(lines[i])){buf.push(lines[i].replace(/^\s*>\s?/,""));i++;}
      out.push("<blockquote>"+mdToHtml(buf.join("\n"))+"</blockquote>");continue;
    }
    if(line.includes("|")&&i+1<lines.length&&isSep(lines[i+1])){
      let buf=[line];i++;buf.push(lines[i]);i++;
      while(i<lines.length&&lines[i].includes("|")&&lines[i].trim()){buf.push(lines[i]);i++;}
      out.push(renderTable(buf));continue;
    }
    if(/^\s*[-*]\s+/.test(line)){
      let buf=[];
      while(i<lines.length&&/^\s*[-*]\s+/.test(lines[i])){
        let item=lines[i].replace(/^\s*[-*]\s+/,"");i++;
        while(i<lines.length&&lines[i].trim()&&/^\s+/.test(lines[i])&&!/^\s*[-*]\s+/.test(lines[i])&&!/^\s*\d+\.\s+/.test(lines[i])){item+=" "+lines[i].trim();i++;}
        let idAttr="";const gm=item.match(/^\*\*([^*]+)\*\*/);
        if(gm){const gid="g-"+slugId(gm[1]);if(gid!=="g-"&&!usedGlossIds.has(gid)){usedGlossIds.add(gid);idAttr=' id="'+gid+'"';}}
        buf.push("<li"+idAttr+">"+inline(item)+"</li>");
      }
      out.push("<ul>"+buf.join("")+"</ul>");continue;
    }
    if(/^\s*\d+\.\s+/.test(line)){
      let buf=[];
      while(i<lines.length&&/^\s*\d+\.\s+/.test(lines[i])){
        let item=lines[i].replace(/^\s*\d+\.\s+/,"");i++;
        while(i<lines.length&&lines[i].trim()&&/^\s+/.test(lines[i])&&!/^\s*[-*]\s+/.test(lines[i])&&!/^\s*\d+\.\s+/.test(lines[i])){item+=" "+lines[i].trim();i++;}
        buf.push("<li>"+inline(item)+"</li>");
      }
      out.push("<ol>"+buf.join("")+"</ol>");continue;
    }
    const fg=line.match(/^\s*!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)\s*$/);
    if(fg){
      out.push('<figure class="fig"><img alt="'+attrEsc(fg[1])+'" src="'+esc(fg[2])+'" loading="lazy" decoding="async" />'+(fg[3]?"<figcaption>"+esc(fg[3])+"</figcaption>":"")+"</figure>");
      i++;continue;
    }
    let buf=[line];i++;
    while(i<lines.length&&!/^\s*$/.test(lines[i])&&!/^(#{1,6})\s/.test(lines[i])&&!/^\s*[-*]\s+/.test(lines[i])&&!/^\s*\d+\.\s+/.test(lines[i])&&!/^\s*>/.test(lines[i])&&!/^\s*---\s*$/.test(lines[i])&&!lines[i].includes("|")){buf.push(lines[i]);i++;}
    out.push("<p>"+inline(buf.join(" "))+"</p>");
  }
  return out.join("\n");
}

function buildTOC(docEl,tocEl){
  const tocs=[tocEl,document.getElementById("toc-m")].filter(Boolean);
  tocs.forEach(t=>{t.innerHTML="";});
  const heads=docEl.querySelectorAll("h2");
  if(!heads.length){tocs.forEach(t=>{t.innerHTML='<span style="font-size:13px;color:var(--ink-faint)">—</span>';});return;}
  heads.forEach((hh,idx)=>{const id="sec-"+idx;hh.id=id;tocs.forEach(t=>{const a=document.createElement("a");a.href="#"+id;a.textContent=hh.textContent;t.appendChild(a);});});
}

function injectRelated(key){
  const others=TOPICS.filter(t=>t.key!==key&&t.nav);  // exclude self and isac (no nav)
  const picks=others.slice(0,3);
  const wrap=document.createElement("div");
  wrap.className="related";
  wrap.innerHTML='<h4>Related topics</h4><div class="cards">'+
    picks.map(t=>`<a href="${t.url}"><strong>${t.title}</strong><span>${t.blurb}</span></a>`).join("")+
    '</div>';
  const main=document.querySelector("main");
  const bottomAd=main.querySelector(".ad-inline");
  if(bottomAd) main.insertBefore(wrap,bottomAd); else main.appendChild(wrap);
}

async function renderDoc(){
  const docEl=document.getElementById("doc");
  const tocEl=document.getElementById("toc");
  if(!window.PAGE||!window.PAGE.md){return;}
  // If the build step already injected the content, don't fetch again.
  if(docEl && docEl.innerHTML.indexOf("<!-- prerendered -->")!==-1){return;}
  try{
    const res=await fetch(window.PAGE.md,{cache:"no-store"});
    if(!res.ok)throw new Error(res.status);
    usedGlossIds=new Set();
    docEl.innerHTML=mdToHtml(await res.text());
    if(tocEl)buildTOC(docEl,tocEl);
    if(window.PAGE.key)injectRelated(window.PAGE.key);
  }catch(err){
    docEl.innerHTML='<p class="loading">Couldn\'t load this page. If you opened the file directly, run a local server (e.g. <code>python -m http.server 8000</code>) and reload.</p>';
  }
}

/* ================= CONSENT / CMP (shared) ================= */
const USE_GOOGLE_CMP = false;      // flip true after pasting Funding Choices snippet + setting ADS_CLIENT
const ENABLE_AUTO_ADS = true;      // use AdSense Auto Ads (one tag) instead of manual slots
const CONSENT_KEY = "cc_consent_v2";
const CONSENT_VERSION = 2;
const ADS_CLIENT = "ca-pub-1740697015974190";   // AdSense Publisher ID
const ANALYTICS_ID = "";           // e.g. "G-XXXXXXXXXX"

const $ = id => document.getElementById(id);
function readConsent(){try{const c=JSON.parse(localStorage.getItem(CONSENT_KEY));if(!c||c.version!==CONSENT_VERSION)return null;return c;}catch{return null;}}
function saveConsent(a,ads){const r={version:CONSENT_VERSION,necessary:true,analytics:!!a,ads:!!ads,timestamp:new Date().toISOString()};localStorage.setItem(CONSENT_KEY,JSON.stringify(r));applyConsent(r);return r;}

let adsLoaded=false,analyticsLoaded=false;
function loadAds(){
  if(adsLoaded||!ADS_CLIENT)return;adsLoaded=true;
  const s=document.createElement("script");s.async=true;
  s.src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client="+ADS_CLIENT;
  s.crossOrigin="anonymous";document.head.appendChild(s);
  if(ENABLE_AUTO_ADS){
    try{(window.adsbygoogle=window.adsbygoogle||[]).push({google_ad_client:ADS_CLIENT,enable_page_level_ads:true});}catch(e){}
  }else{
    document.querySelectorAll(".ad").forEach(slot=>{
      const l=slot.querySelector(".ad-label");if(l)l.remove();
      const ins=document.createElement("ins");ins.className="adsbygoogle";ins.style.display="block";
      ins.setAttribute("data-ad-client",ADS_CLIENT);ins.setAttribute("data-ad-format","auto");
      ins.setAttribute("data-full-width-responsive","true");slot.appendChild(ins);
      try{(window.adsbygoogle=window.adsbygoogle||[]).push({});}catch(e){}
    });
  }
}
function loadAnalytics(){
  if(analyticsLoaded||!ANALYTICS_ID)return;analyticsLoaded=true;
  const s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id="+ANALYTICS_ID;document.head.appendChild(s);
  window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}window.gtag=gtag;gtag("js",new Date());gtag("config",ANALYTICS_ID,{anonymize_ip:true});
}
function applyConsent(c){if(c.ads)loadAds();if(c.analytics)loadAnalytics();}

function wireConsent(){
  const banner=$("ccBanner"),overlay=$("ccOverlay");
  if(!banner)return;
  const show=()=>banner.classList.remove("hidden"),hide=()=>banner.classList.add("hidden");
  const openPrefs=()=>{const c=readConsent();$("catAnalytics").checked=c?c.analytics:false;$("catAds").checked=c?c.ads:false;overlay.classList.remove("hidden");};
  const closePrefs=()=>overlay.classList.add("hidden");
  $("ccAccept").onclick=()=>{saveConsent(true,true);hide();};
  $("ccReject").onclick=()=>{saveConsent(false,false);hide();};
  $("ccCustomize").onclick=openPrefs;
  $("ccModalSave").onclick=()=>{saveConsent($("catAnalytics").checked,$("catAds").checked);closePrefs();hide();};
  $("ccModalReject").onclick=()=>{saveConsent(false,false);closePrefs();hide();};
  if($("ccSettings"))$("ccSettings").onclick=openPrefs;
  if($("ccDoNotSell"))$("ccDoNotSell").onclick=()=>{const c=readConsent()||{};saveConsent(c.analytics||false,false);alert("Advertising/sharing has been turned off for this browser.");};
  overlay.onclick=e=>{if(e.target===overlay)closePrefs();};
  const yr=$("yr");if(yr)yr.textContent=new Date().getFullYear();

  if(USE_GOOGLE_CMP){hide();closePrefs();banner.remove();overlay.remove();
    const g=()=>{if(window.googlefc&&googlefc.showRevocationMessage)googlefc.showRevocationMessage();};
    if($("ccSettings"))$("ccSettings").onclick=g;if($("ccDoNotSell"))$("ccDoNotSell").onclick=g;return;}

  const gpc=navigator.globalPrivacyControl===true;
  const existing=readConsent();
  if(existing){if(gpc&&existing.ads)saveConsent(existing.analytics,false);else applyConsent(existing);return;}
  show();
}

/* ================= NAVIGATION, SEARCH, TOOLS ================= */
function wireNav(){
  const grp=(window.PAGE&&window.PAGE.group)||"";
  if(grp)document.body.dataset.group=grp;
  // active state is also rendered statically; this keeps it right if markup was stamped by hand
  if(grp)document.querySelectorAll("nav.topics a[data-group='"+grp+"']").forEach(a=>a.classList.add("active"));
  const dds=[...document.querySelectorAll("details.dd")];
  const closeAll=except=>dds.forEach(d=>{if(d!==except)d.removeAttribute("open");});
  dds.forEach(d=>d.addEventListener("toggle",()=>{if(d.open)closeAll(d);}));
  document.addEventListener("click",e=>{if(!e.target.closest("details.dd"))closeAll(null);});
  document.addEventListener("keydown",e=>{if(e.key==="Escape"){closeAll(null);const m=document.querySelector("details.nav-m");if(m)m.removeAttribute("open");}});
}

function wireBackToTop(){
  const b=document.createElement("button");
  b.type="button";b.className="backtop";b.setAttribute("aria-label","Back to top");b.hidden=true;b.innerHTML="&#8593;";
  b.onclick=()=>{const rm=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;window.scrollTo({top:0,behavior:rm?"auto":"smooth"});const s=document.querySelector(".skip-link");if(s)s.focus({preventScroll:true});};
  document.body.appendChild(b);
  const upd=()=>{b.hidden=window.scrollY<600;};
  window.addEventListener("scroll",upd,{passive:true});upd();
}

/* ---- client-side search over assets/search-index.json (no external services) ---- */
let SEARCH_IDX=null,SEARCH_LOAD=null;
function loadIndex(){
  if(SEARCH_IDX)return Promise.resolve(SEARCH_IDX);
  if(!SEARCH_LOAD){
    SEARCH_LOAD=fetch(searchBase()+"assets/search-index.json").then(r=>{if(!r.ok)throw new Error(r.status);return r.json();})
      .then(j=>{SEARCH_IDX=j.map(x=>({...x,_t:x.t.toLowerCase(),_k:(x.k||"").toLowerCase(),_h:(x.h||[]).join(" | ").toLowerCase(),_d:(x.d||"").toLowerCase(),_g:(x.g||"").toLowerCase()}));return SEARCH_IDX;})
      .catch(()=>{SEARCH_IDX=[];return SEARCH_IDX;});
  }
  return SEARCH_LOAD;
}
function searchBase(){const s=document.querySelector('script[src$="assets/page.js"]');const v=s?s.getAttribute("src"):"assets/page.js";return v.replace(/assets\/page\.js$/,"");}
function runSearch(idx,q){
  const toks=q.toLowerCase().split(/[\s,]+/).filter(Boolean);
  if(!toks.length)return[];
  const res=[];
  idx.forEach(e=>{
    let score=0;
    for(const t of toks){
      let s=0;
      if(e._t.includes(t)){s+=5;if(e._t.startsWith(t)||e._t.includes(" "+t))s+=2;}
      if(e._k.includes(t)){s+=3;if(new RegExp("(^|[\\s,;])"+t.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+"($|[\\s,;])").test(e._k))s+=5;}
      if(e._h.includes(t))s+=2;
      if(e._d.includes(t))s+=1;
      if(e._g.includes(t))s+=1;
      if(!s){score=0;break;}
      score+=s;
    }
    if(score>0)res.push({e,score});
  });
  res.sort((a,b)=>b.score-a.score||a.e.t.localeCompare(b.e.t));
  return res.map(r=>r.e);
}
function wireSiteSearch(){
  const input=$("siteSearch"),box=$("siteSugg");
  if(!input||!box)return;
  const base=searchBase();
  let items=[],cur=-1;
  const close=()=>{box.hidden=true;input.setAttribute("aria-expanded","false");cur=-1;};
  const paint=()=>[...box.children].forEach((c,i)=>{c.classList.toggle("sel",i===cur);c.setAttribute("aria-selected",i===cur?"true":"false");});
  const show=async()=>{
    const q=input.value.trim();
    if(q.length<2){close();return;}
    const idx=await loadIndex();
    items=runSearch(idx,q).slice(0,8);
    box.innerHTML="";
    items.forEach((e,i)=>{const a=document.createElement("a");a.href=base+e.u;a.setAttribute("role","option");a.id="sg"+i;
      const s=document.createElement("strong");s.textContent=e.t;const g=document.createElement("span");g.textContent=e.g;a.appendChild(s);a.appendChild(g);box.appendChild(a);});
    if(!items.length){const p=document.createElement("div");p.className="sg-none";p.textContent="No match. Press Enter to search again.";box.appendChild(p);}
    box.hidden=false;input.setAttribute("aria-expanded","true");cur=-1;
  };
  input.addEventListener("focus",loadIndex);
  input.addEventListener("input",show);
  input.addEventListener("keydown",e=>{
    if(e.key==="ArrowDown"&&items.length){e.preventDefault();cur=Math.min(items.length-1,cur+1);paint();}
    else if(e.key==="ArrowUp"&&items.length){e.preventDefault();cur=Math.max(-1,cur-1);paint();}
    else if(e.key==="Enter"&&cur>=0&&items[cur]){e.preventDefault();location.href=base+items[cur].u;}
    else if(e.key==="Escape"){close();}
  });
  document.addEventListener("click",e=>{if(!e.target.closest(".tsearch"))close();});
}
function wireSearchPage(){
  const list=$("searchResults");
  if(!list)return;
  const q0=new URLSearchParams(location.search).get("q")||"";
  const inp=$("q"),st=$("searchStatus");
  if(inp)inp.value=q0;
  const go=async q=>{
    list.innerHTML="";
    if(!q.trim()){if(st)st.textContent="Type a topic, term or specification number.";return;}
    const idx=await loadIndex();
    const r=runSearch(idx,q);
    if(st)st.textContent=r.length?(r.length+" result"+(r.length===1?"":"s")+" for \""+q+"\""):"No pages match \""+q+"\". Try a shorter word, a spec number, or browse by topic.";
    r.slice(0,60).forEach(e=>{
      const li=document.createElement("li");
      const a=document.createElement("a");a.href=e.u;a.textContent=e.t;
      const g=document.createElement("span");g.className="sr-grp";g.textContent=e.g;
      const p=document.createElement("p");p.textContent=e.d;
      li.appendChild(a);li.appendChild(g);li.appendChild(p);list.appendChild(li);
    });
  };
  go(q0);
  const f=inp&&inp.form;
  if(f)f.addEventListener("submit",ev=>{ev.preventDefault();const q=inp.value;history.replaceState(null,"","?q="+encodeURIComponent(q));go(q);});
}
function wireSpecFilter(){
  const f=$("specFilter"),body=$("specBody");
  if(!f||!body)return;
  const rows=[...body.querySelectorAll("tr")],cnt=$("specCount");
  const apply=()=>{const q=f.value.toLowerCase().trim().split(/\s+/).filter(Boolean);let n=0;
    rows.forEach(r=>{const ok=q.every(t=>r.dataset.s.includes(t));r.hidden=!ok;if(ok)n++;});
    if(cnt)cnt.textContent=n+" of "+rows.length+" shown";};
  f.addEventListener("input",apply);
  const q0=new URLSearchParams(location.search).get("q");if(q0){f.value=q0;}
  apply();
}

/* ---------- init ---------- */
document.addEventListener("DOMContentLoaded",()=>{
  // legacy: pages that only declare a key still get their tab highlighted
  if(window.PAGE&&window.PAGE.key){
    document.querySelectorAll("nav.topics a").forEach(a=>{
      if(a.dataset.key===window.PAGE.key)a.classList.add("active");
    });
  }
  wireNav();
  wireSiteSearch();
  wireSearchPage();
  wireSpecFilter();
  wireBackToTop();
  renderDoc();
  wireConsent();
});

