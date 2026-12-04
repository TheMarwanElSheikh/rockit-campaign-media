(function(){
  if(window.__rms) return; window.__rms=1;
  /* Rockit header search placement (4 Dec 2026). Wix places the search icon a fixed 200px from the right edge, which
     lands it on the logo on phones, on the language pill at ~480px, on the nav text in FR/ES desktop, and at the far
     left edge in Arabic. This measures the real gap and places it just before the account area (Log In, or bell and
     avatar when signed in), clear of the logo and nav, mirrored in Arabic. Only the search element is moved; on desktop
     the nav slides aside only when there is otherwise no room. */
  var D=document, SVG=26, GAP_END=12, GAP_START=8, MIN_SIDE=4, raf=0;
  function q(h,s){ return h.querySelector('[id$=_r_'+s+']'); }
  function vis(e){ if(!e) return null; var cs=getComputedStyle(e); if(cs.display==='none'||cs.visibility==='hidden') return null; var b=e.getBoundingClientRect(); return b.width>0&&b.height>0?b:null; }
  function ink(wrap){ if(!wrap) return null; var L=1e9,R=-1e9,n=wrap.querySelectorAll('button,svg,img,canvas,[style*=background-image]'); for(var i=0;i<n.length;i++){ var e=n[i], b=vis(e); if(!b) continue; if(e.tagName==='BUTTON'){ var bg=getComputedStyle(e).backgroundImage; if(bg==='none'&&getComputedStyle(e).backgroundColor==='rgba(0, 0, 0, 0)') continue; } if(b.left<L) L=b.left; if(b.right>R) R=b.right; } return R>L?{left:L,right:R}:null; }
  function setv(h,k,v){ if(h.style.getPropertyValue(k)!==v) h.style.setProperty(k,v); }
  function seta(h,k,on){ if(on!==h.hasAttribute(k)){ if(on) h.setAttribute(k,''); else h.removeAttribute(k); } }
  function place(h){
    var sec=q(h,'comp-kbgajy18'), s=q(h,'comp-mx3dqxki'); if(!sec||!s) return;
    var rtl=getComputedStyle(sec).direction==='rtl', SB=sec.getBoundingClientRect();
    var navWrap=q(h,'comp-mb5540mw'), shift=parseFloat(getComputedStyle(h).getPropertyValue('--rms-nav'))||0;
    var labels=[].slice.call(h.querySelectorAll('nav li[data-item-depth="0"] [data-part=label]')).map(vis).filter(Boolean);
    var desk=labels.length>0;
    // start-side ink (logo or nav text), measured without our own nav shift
    var st=[], logo=vis(q(h,'comp-mts1d7cl')); if(logo) st.push(logo);
    var navBox=desk?vis(navWrap):null, NL=1e9, NR=-1e9;
    labels.forEach(function(b){ var l=b.left-shift, r=b.right-shift; if(navBox){ l=Math.max(l,navBox.left-shift); r=Math.min(r,navBox.right-shift); } if(r>l){ NL=Math.min(NL,l); NR=Math.max(NR,r); st.push({left:l,right:r}); } });
    // how far the nav may slide away from the account area without reaching the logo
    var room=0; if(desk&&logo&&NR>NL) room=Math.max(0,(rtl?(logo.left-NR):(NL-logo.right))-16);
    // account area and, beside it, the language pill
    var acct=ink(q(h,'comp-mwi3xftf')), pill=vis(D.querySelector('.rmc-lg'));
    var ends=[acct,pill].filter(Boolean); if(!ends.length) return;
    function f(x){ return rtl?-x:x; } // work in "inline" coordinates: start side small, end side large
    function lo(b){ return rtl?-b.right:b.left; } function hi(b){ return rtl?-b.left:b.right; }
    var startEdge=-1e9; st.forEach(function(b){ startEdge=Math.max(startEdge,hi(b)); });
    ends.sort(function(a,b){ return lo(a)-lo(b); });
    // candidate slots, closest to the account area first: [previous item's end, item's start]
    var slots=[], items=ends.slice().reverse();
    for(var i=0;i<items.length;i++){ var e=items[i], prev=items[i+1]; slots.push({a:prev?Math.max(hi(prev),startEdge):startEdge,b:lo(e),last:!prev}); }
    var pick=null, nav=0;
    for(var k=0;k<slots.length&&!pick;k++){ var sl=slots[k], w=sl.b-sl.a;
      if(w>=GAP_START+SVG+GAP_END) pick={c:sl.b-GAP_END-SVG/2,a:sl.a,b:sl.b};
      else if(w>=SVG+2*MIN_SIDE) pick={c:(sl.a+sl.b)/2,a:sl.a,b:sl.b};
      else if(sl.last&&desk&&GAP_START+SVG+GAP_END-w<=room){ nav=GAP_START+SVG+GAP_END-w; pick={c:sl.b-GAP_END-SVG/2,a:sl.a-nav,b:sl.b}; } }
    setv(h,'--rms-nav',(rtl?nav:-nav)+'px');
    if(!pick){ seta(h,'data-rms-hide',true); seta(h,'data-rms',true); return; }
    seta(h,'data-rms-hide',false);
    var half=Math.max(SVG/2,Math.min(21,pick.c-pick.a,pick.b-pick.c)), w2=2*half;
    var boxStart=pick.c-half; // inline coordinate of the box's start edge
    var secStart=rtl?-SB.right:SB.left;
    setv(h,'--rms-x',Math.round(boxStart-secStart)+'px');
    setv(h,'--rms-w',Math.round(w2)+'px');
    seta(h,'data-rms',true);
  }
  function run(){ raf=0; var hs=D.querySelectorAll('header'); for(var i=0;i<hs.length;i++){ try{ place(hs[i]); }catch(e){} } D.documentElement.classList.add('rms-ready'); }
  function soon(){ if(!raf) raf=requestAnimationFrame(run); }
  var mo=new MutationObserver(function(ms){ for(var i=0;i<ms.length;i++){ var t=ms[i].target; if(t.nodeType===1&&t.closest&&t.closest('[id$=_r_comp-mx3dqxki]')) continue; soon(); return; } });
  function start(){ mo.observe(D.body,{childList:true,subtree:true,attributes:true,attributeFilter:['class','style','hidden']}); if(window.ResizeObserver){ var ro=new ResizeObserver(soon); var hs=D.querySelectorAll('header'); for(var i=0;i<hs.length;i++) ro.observe(hs[i]); } soon(); }
  addEventListener('resize',soon); addEventListener('load',soon); if(D.fonts&&D.fonts.ready) D.fonts.ready.then(soon);
  if(D.readyState==='loading') D.addEventListener('DOMContentLoaded',start); else start();
})();
