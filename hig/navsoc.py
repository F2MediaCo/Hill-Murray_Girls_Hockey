# Nav: "Photos" -> "Socials" (links to the Instagram section)
P='v2.html'; s=open(P).read()
n=s.count('<a href="#gallery">Photos</a>'); assert n>=1
s=s.replace('<a href="#gallery">Photos</a>','<a href="#gallery">Socials</a>')
open(P,'w').write(s); print(n)
