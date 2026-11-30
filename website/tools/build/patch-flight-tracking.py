import re, sys
src = open('website/tools/originals/flight-tracking.html', encoding='utf-8').read()
of = open('website/tools/build/openflights-active-airlines.txt', encoding='utf-8').read()
s = src
def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, n, old[:90])
    s = s.replace(old, new)

# 1. airline tables: curated cargo list stays first; add checked regional overrides + OpenFlights fallback, and display names by ICAO
rep("""  var byPrefix={},byIata={};
  C.forEach(function(c){ if(c[0]) byPrefix[c[0]]=c; if(!byIata[c[1]]) byIata[c[1]]=c; });""",
"""  var byPrefix={},byIata={};
  C.forEach(function(c){ if(c[0]) byPrefix[c[0]]=c; if(!byIata[c[1]]) byIata[c[1]]=c; });
  /* Flight-number lookup (fixed 30 Nov 2026): the list above is for air waybills, so its names are cargo brands
     ("United Cargo") and it covers ~75 airlines. Flights are now resolved through it first, then a checked list of
     regional carriers, then the OpenFlights airline table (active airlines), and labelled with the airline's own name. */
  var X=[["SM","MSC","Air Cairo"],["NP","NIA","Nile Air"],["E5","RBG","Air Arabia Egypt"],["UJ","LMU","AlMasria Universal Airlines"],["NE","NMA","Nesma Airlines"],["4D","ASD","Air Sinai"],["XY","KNE","flynas"],["F3","FAD","flyadeal"],["OV","OMS","SalamAir"],["J9","JZR","Jazeera Airways"],["FZ","FDB","flydubai"],["G9","ABY","Air Arabia"],["5W","WAZ","Wizz Air Abu Dhabi"],["W6","WZZ","Wizz Air"],["X3","TUI","TUIfly"],["BY","TOM","TUI Airways"],["XQ","SXS","SunExpress"],["FX","FDX","FedEx Express"],["5X","UPS","UPS Airlines"]];
  var OF='"""+of+"""';
  var NAME={},CAND={};
  function addC(i,c,n){ if(!i||!c) return; (CAND[i]=CAND[i]||[]); if(CAND[i].indexOf(c)<0) CAND[i].push(c); if(n&&!NAME[c]) NAME[c]=n; }
  C.forEach(function(c){ addC(c[1],c[2],null); });
  X.forEach(function(x){ addC(x[0],x[1],x[2]); });
  OF.split('|').forEach(function(e){ var p=e.split(':'); addC(p[0],p[1],p[2]); });
  C.forEach(function(c){ if(!NAME[c[2]]) NAME[c[2]]=c[3]; });
  function nameOf(cs){ return NAME[String(cs||'').slice(0,3)]||null; }""")

# 2. fetch with timeout; route lookup with timeout
rep("""  function getRoute(cs){ return fetch('https://vrs-standing-data.adsb.lol/routes/'+cs.slice(0,2)+'/'+cs+'.json')""",
"""  function tfetch(u,ms){ var ac=window.AbortController?new AbortController():null; var t=setTimeout(function(){ if(ac) ac.abort(); },ms); return Promise.race([fetch(u,ac?{signal:ac.signal}:{}),new Promise(function(_,rej){ setTimeout(function(){ rej(new Error('timeout')); },ms+50); })]).then(function(r){ clearTimeout(t); return r; },function(e){ clearTimeout(t); throw e; }); }
  function getRoute(cs){ return tfetch('https://vrs-standing-data.adsb.lol/routes/'+cs.slice(0,2)+'/'+cs+'.json',4000)""")

# 3. lookup: candidates in batches of 4 (the backend checks 4), draw at once, add the route when it arrives, restore nearby aircraft after a miss
old_lookup = s[s.index("  function lookup(f,first){"):s.index("  window.fly=function(){")]
new_lookup = """  function ask(list){ return tfetch(API+'/flight?cs='+encodeURIComponent(list.join(',')),12000).then(function(r){ if(!r.ok) throw 0; return r.json(); }); }
  function askAll(cs){ var b=[]; for(var i=0;i<cs.length;i+=4) b.push(cs.slice(i,i+4)); var k=0;
    function next(){ return ask(b[k]).then(function(j){ if(j&&j.found) return j; k++; return k<b.length?next():j; }); } return next(); }
  function render(f,a,first){ if(f!==current) return; var nm=nameOf(a.cs); if(nm) f.airline=nm;
    if(MAP){ draw(a,f.route); if(first) fit(a,f.route); else MAP.panInside([a.lat,a.lon],{padding:[40,40]}); }
    document.getElementById('fout').innerHTML=card(f,a,f.route); f.last=a; }
  function missed(f){ f.miss=true; if(MAP&&LAYER) LAYER.clearLayers(); loadArea(true); var cap=document.getElementById('mapcap'); if(cap) cap.hidden=false; }
  function lookup(f,first){ var out=document.getElementById('fout');
    return askAll(f.hit?[f.hit]:f.cs).then(function(j){
      if(f!==current) return;
      if(!j||!j.found){ stop(); if(first){ out.innerHTML='<div class="card"><div class="hd"><h4>'+esc(f.title)+(f.airline?' &middot; '+esc(f.airline):'')+'</h4><span class="pill off">Not airborne</span></div><p>'+esc(f.title)+' is not on the live feed right now.</p><p class="muted">It may not have departed yet, may have landed, or may be over an area without receiver coverage. Check the schedule and status below.</p>'+links(f,null)+'</div>'; missed(f); } else { var u=out.querySelector('.upd'); if(u) u.textContent='Signal lost. The last known position is shown.'; } return; }
      var a=j.ac; f.hit=a.cs; f.miss=false; if(AREA) AREA.clearLayers();
      render(f,a,first);
      if(f.route===undefined&&!f.routing){ f.routing=true; getRoute(a.cs).then(function(r){ f.route=r; if(r&&f.last) render(f,f.last,true); }); }
    }).catch(function(){ if(f!==current) return; if(first){ out.innerHTML='<div class="card"><p>The live feed is not answering right now. Try again in a minute, or use the links below.</p>'+links(f,null)+'</div>'; missed(f); } }); }
"""
s = s.replace(old_lookup, new_lookup)

# 4. loadArea can be forced (to bring nearby aircraft back after a miss); periodic refresh also runs after a miss
rep("""  function loadArea(){ fetch(API+'/area?lat=30.12&lon=31.41&r=200').then(function(r){return r.json();}).then(function(j){ if(current) return;""",
"""  function loadArea(force){ tfetch(API+'/area?lat=30.12&lon=31.41&r=200',12000).then(function(r){return r.json();}).then(function(j){ if(current&&!(force||current.miss)) return;""")
rep("""AREAPOLL=setInterval(function(){ if(!current&&!document.hidden) loadArea(); },30000); }""",
"""AREAPOLL=setInterval(function(){ if((!current||current.miss)&&!document.hidden) loadArea(); },30000); }""")

# 5. fly(): candidates from all tables, ordered, IATA form kept; no early exit when the map library is missing
old_fly_parse = s[s.index("    var m3=raw.match("):s.index("    var z=num.replace(")]
new_fly_parse = """    var m3=raw.match(/^([A-Z]{3})(\\d[A-Z0-9]{0,4})$/); var m=raw.match(/^([A-Z][A-Z0-9]|[0-9][A-Z])(\\d{1,4})([A-Z]{0,2})$/);
    var cs=[],airline=null,iata=null,icao=null,num=null,suf='';
    if(m3){ icao=m3[1]; num=m3[2]; airline=NAME[icao]||null; var f0=C.filter(function(c){return c[2]===icao;})[0]; if(f0) iata=f0[1]; else { for(var k in CAND){ if(CAND[k].indexOf(icao)>=0){ iata=k; break; } } } cs.push(icao+num); var dm=num.match(/^(\\d+)([A-Z]?)$/); if(iata&&dm) cs.push(iata+num); else if(!dm) iata=null; }
    else if(m){ iata=m[1]; num=m[2]; suf=m[3]; var cand=CAND[iata]||[]; if(cand.length){ icao=cand[0]; airline=NAME[icao]||null; cs.push(icao+num+suf); } cs.push(iata+num+suf); cand.slice(1).forEach(function(c){ cs.push(c+num+suf); }); if(!cand.length){ err.textContent='Airline code '+iata+' is not in the list, so the map is filtered to the code as typed. If the airline uses a different ICAO callsign, enter that instead (three letters + number).'; } num=num+suf; }
    else { err.textContent='Enter an airline code followed by the flight number, for example MS777.'; out.innerHTML=''; return; }
"""
s = s.replace(old_fly_parse, new_fly_parse)
rep("""    cs=cs.filter(function(x,i){return cs.indexOf(x)===i;}).slice(0,4);""",
"""    var pri=cs.slice(0,2); cs.slice(2).forEach(function(x){ if(x.indexOf(num)<0) pri.push(x); }); cs.forEach(function(x){ if(pri.indexOf(x)<0) pri.push(x); }); cs=pri.filter(function(x,i){return pri.indexOf(x)===i;}).slice(0,12);""")
rep("""    if(!MAP){ out.innerHTML='<div class="card">'+links(f,null)+'</div>'; return; }
""", "")

# 6. Leaflet: if the CDN file never arrives, try two other CDNs before giving up; keep waiting for it to init the map
rep("""  if(window.L) initMap(); else { var lw=setInterval(function(){ if(window.L){ clearInterval(lw); initMap(); } },200); setTimeout(function(){ clearInterval(lw); },15000); }""",
"""  function addLib(js,css){ var l=document.createElement('link'); l.rel='stylesheet'; l.href=css; document.head.appendChild(l); var sc=document.createElement('script'); sc.src=js; document.head.appendChild(sc); }
  if(window.L) initMap(); else { var lw=setInterval(function(){ if(window.L){ clearInterval(lw); initMap(); if(current&&current.last) render(current,current.last,true); } },200);
    setTimeout(function(){ if(!window.L) addLib('https://unpkg.com/leaflet@1.9.4/dist/leaflet.js','https://unpkg.com/leaflet@1.9.4/dist/leaflet.css'); },6000);
    setTimeout(function(){ if(!window.L) addLib('https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.js','https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.css'); },12000);
    setTimeout(function(){ clearInterval(lw); },30000); }""")

# draw()/fit() must not run without a map
rep("""  function draw(a,route){ var ll=""", """  function draw(a,route){ if(!MAP) return; var ll=""")
open('website/tools/flight-tracking.html','w',encoding='utf-8').write(s)
print('ok', len(src), '->', len(s))
