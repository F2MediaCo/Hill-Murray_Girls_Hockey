# Small bug fixes found in page review
P='v2.html'; s=open(P).read()
# conference games from the division feed use numeric ids; Strib games use string ids -> Hastings game was counted twice
a='const confExtra = expandC1A().filter(g => !all.some(x => x.id === g.id) &&'
assert a in s
s=s.replace(a,'const confExtra = expandC1A().filter(g => !all.some(x => String(x.id) === String(g.id)) &&',1)
# Prefer MSHSL naming "Class AA" in page copy (keep cited article headlines as published)
import re
KEEP=['upends Minnetonka for Class 2A championship','Hill-Murray 0, Class 2A final','wins Class 2A girls hockey state championship','successfully defends Class 2A title']
for i,k in enumerate(KEEP): s=s.replace(k,'@@K%d@@'%i)
s=s.replace('Class 2A','Class AA')
for i,k in enumerate(KEEP): s=s.replace('@@K%d@@'%i,k)
open(P,'w').write(s)
