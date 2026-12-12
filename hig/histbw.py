# B/W user-supplied photos behind early eras: Schafhauser ("Where it began"), Hannah & Marissa Brandt ("Building the program")
P='v2.html'; s=open(P).read()
css=''
for num,f,cls,pos in [('95','schaf','bw1','25% 30%'),('11','brandt','bw2','center 30%'),('16','sec16','bw4','45% 40%')]:
    a=f'<section class="he-sl "><span class="he-bg" aria-hidden="true">{num}</span>'
    assert a in s,num
    s=s.replace(a,f'<section class="he-sl bw {cls}"><span class="he-bw" aria-hidden="true"></span><span class="he-bg" aria-hidden="true">{num}</span>',1)
    css+='  .he-sl.%s .he-bw{background-image:url(%s);background-position:%s}\n'%(cls,open(f'photos/{f}.uri').read(),pos)
a='<section class="he-sl gold"><span class="he-bg" aria-hidden="true">14</span>'
assert a in s
s=s.replace(a,'<section class="he-sl gold bw bw3"><span class="he-bw" aria-hidden="true"></span><span class="he-bg" aria-hidden="true">14</span>',1)
css+='  .he-sl.bw3 .he-bw{background-image:url(%s);background-position:center 30%%}\n'%open('photos/t2014.uri').read()
css+='''  .he-sl.bw.bw3 .he-bw{filter:saturate(.75) contrast(1.05);opacity:.42}
  .he-sl.bw.bw4 .he-bw{filter:saturate(.85) brightness(.55) contrast(1.1);opacity:.5}
  .he-sl.bw .he-bw{position:absolute;top:0;bottom:0;right:0;left:38%;background-size:cover;background-repeat:no-repeat;opacity:.5;filter:grayscale(1) contrast(1.1);
    -webkit-mask-image:linear-gradient(90deg,transparent 0,#000 40%);mask-image:linear-gradient(90deg,transparent 0,#000 40%)}
  .he-sl.bw.in .he-bw{animation:heKb 20s ease-in-out infinite alternate}
  @media (max-width:700px){.he-sl.bw .he-bw{left:0;opacity:.28;-webkit-mask-image:linear-gradient(180deg,#000 0,transparent 90%);mask-image:linear-gradient(180deg,#000 0,transparent 90%)}}
  @media (prefers-reduced-motion:reduce){.he-sl.bw .he-bw{animation:none}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
