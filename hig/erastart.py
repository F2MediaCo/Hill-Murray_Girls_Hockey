# Era story always starts at "Where it began": reset on load and whenever it leaves the screen
P='v2.html'; s=open(P).read()
js='''
/* era story: always start at the first era */
(function(){const he=document.getElementById("hxE");if(!he)return;
 const top=()=>{he.scrollTo({top:0,behavior:"auto"});he.scrollTop=0};
 top();addEventListener("load",top);addEventListener("pageshow",top);
 if("IntersectionObserver" in window){new IntersectionObserver(es=>{es.forEach(e=>{if(!e.isIntersecting)top()})}).observe(he)}
})();
'''
k=s.rindex('</script>'); s=s[:k]+js+s[k:]
open(P,'w').write(s)
