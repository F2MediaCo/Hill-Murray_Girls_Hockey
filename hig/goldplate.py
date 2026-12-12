# Leagues strip -> realistic brushed-gold plate with debossed (stamped) logos
import json,urllib.parse,re
P='v2.html'; s=open(P).read()
S=json.load(open('logos/stamp/stamp.json'))
K=[('ncaa','NCAA',1.18),('acha','ACHA',.92),('pwhl','PWHL',1),('usah','USA Hockey',1.05),('oly','Olympic Games',.98),('iihf','IIHF World Championship',1.2)]
noise="<svg xmlns='http://www.w3.org/2000/svg' width='900' height='240'><filter id='n' x='0' y='0'><feTurbulence type='fractalNoise' baseFrequency='0.0025 1.1' numOctaves='3' seed='7'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"
grain="<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='g'><feTurbulence type='fractalNoise' baseFrequency='1.4' numOctaves='2' seed='2'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(%23g)'/></svg>"
nz='data:image/svg+xml,'+noise.replace('#','%23').replace('<','%3C').replace('>','%3E').replace(' ','%20').replace("'",'%27')
gr='data:image/svg+xml,'+grain.replace('#','%23').replace('<','%3C').replace('>','%3E').replace(' ','%20').replace("'",'%27')
logos=''.join(f'<span class="gp-l" role="img" aria-label="{a}" title="{a}" style="--m:url({S[k]});--s:{sc}"><i></i><i></i><i></i></span>' for k,a,sc in K)
plate=f'<div class="gp" aria-label="Leagues and governing bodies"><span class="gp-sc l"></span><span class="gp-sc r"></span><span class="gp-spec" aria-hidden="true"></span><div class="gp-row">{logos}</div></div>'
s,n=re.subn(r'<div class="lw-org"[^>]*>.*?</div>',plate,s,count=1,flags=re.S); assert n==1
css='''
  /* brushed gold plate */
  .gp{--x:30%;position:relative;margin:4px 0 26px;border-radius:5px;padding:24px 70px;isolation:isolate;overflow:hidden;
    background:
      url("@NZ@") 0 0/900px 240px,
      linear-gradient(180deg,#f9e9b4 0%,#e7c766 7%,#cfa542 19%,#e2bf5e 31%,#f3dc92 38%,#d6ae4b 47%,#b98d2f 58%,#cba043 69%,#e4c36a 79%,#c39a3c 90%,#8d6620 100%);
    background-blend-mode:soft-light,normal;
    box-shadow:
      inset 0 1px 0 rgba(255,250,228,.95),inset 0 2px 1px rgba(255,240,190,.45),
      inset 0 -1px 0 rgba(70,46,6,.9),inset 0 -3px 2px rgba(120,82,18,.35),
      inset 1px 0 0 rgba(255,240,190,.6),inset -1px 0 0 rgba(90,60,10,.6),
      0 1px 0 #3b2905,0 2px 2px rgba(0,0,0,.55),0 10px 18px -4px rgba(0,0,0,.55),0 24px 40px -12px rgba(0,0,0,.5)}
  .gp::before{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;mix-blend-mode:overlay;opacity:.55;background:url("@GR@") 0 0/160px}
  .gp::after{content:"";position:absolute;inset:6px;border-radius:3px;pointer-events:none;
    box-shadow:inset 0 1px 0 rgba(110,76,14,.55),inset 0 -1px 0 rgba(255,244,205,.7),0 1px 0 rgba(255,244,205,.55),0 -1px 0 rgba(110,76,14,.35)}
  .gp-spec{position:absolute;inset:0;z-index:0;pointer-events:none;mix-blend-mode:screen;
    background:radial-gradient(60% 140% at var(--x) 30%,rgba(255,250,225,.55),rgba(255,236,170,.18) 35%,transparent 70%)}
  .gp-row{position:relative;z-index:1;display:flex;align-items:center;justify-content:space-around;gap:22px}
  .gp-l{position:relative;display:block;flex:1 1 0;max-width:150px;height:calc(46px*var(--s))}
  .gp-l i{position:absolute;inset:0;-webkit-mask:var(--m) center/contain no-repeat;mask:var(--m) center/contain no-repeat}
  .gp-l i:nth-child(1){transform:translateY(1px);background:rgba(255,246,214,.95)}
  .gp-l i:nth-child(2){transform:translateY(-1px);background:rgba(58,38,4,.85)}
  .gp-l i:nth-child(3){background:url("@GR@") 0 0/80px,linear-gradient(180deg,#6d4c10 0%,#8a6219 45%,#a47a28 100%);background-blend-mode:soft-light,normal;
    box-shadow:inset 0 2px 3px rgba(0,0,0,.6)}
  .gp-sc{position:absolute;top:50%;width:16px;height:16px;margin-top:-8px;border-radius:50%;z-index:2;
    background:radial-gradient(circle at 35% 30%,#fff8da 0,#e9cd7c 22%,#b48a32 55%,#6e4e12 100%);
    box-shadow:0 0 0 1px rgba(70,46,6,.7),0 1px 1px rgba(255,244,205,.8),inset 0 -1px 1px rgba(60,40,5,.6)}
  .gp-sc::before{content:"";position:absolute;left:3px;right:3px;top:50%;height:2px;margin-top:-1px;border-radius:1px;background:#4a3208;box-shadow:0 1px 0 rgba(255,240,190,.7)}
  .gp-sc.l{left:24px}.gp-sc.l::before{transform:rotate(28deg)}.gp-sc.r{right:24px}.gp-sc.r::before{transform:rotate(-52deg)}
  @media (max-width:700px){.gp{padding:20px 40px}.gp-row{flex-wrap:wrap;gap:16px 20px}.gp-l{flex:0 0 26%;height:calc(34px*var(--s))}.gp-sc{width:12px;height:12px;margin-top:-6px}.gp-sc.l{left:13px}.gp-sc.r{right:13px}}
'''.replace('@NZ@',nz).replace('@GR@',gr)
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* gold plate: specular highlight follows pointer / scroll */
(function(){const g=document.querySelector(".gp");if(!g||matchMedia("(prefers-reduced-motion: reduce)").matches)return;
 let raf=0;const set=x=>{cancelAnimationFrame(raf);raf=requestAnimationFrame(()=>g.style.setProperty("--x",x.toFixed(1)+"%"))};
 g.addEventListener("pointermove",e=>{const r=g.getBoundingClientRect();set((e.clientX-r.left)/r.width*100)});
 addEventListener("scroll",()=>{const r=g.getBoundingClientRect();const p=1-(r.top+r.height/2)/innerHeight;set(10+Math.max(0,Math.min(1,p))*80)},{passive:true});
})();
'''
k=s.rindex('</script>'); s=s[:k]+js+s[k:]
open(P,'w').write(s)
