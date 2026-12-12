import json,re
Z=lambda s: s.replace('​','').strip() if isinstance(s,str) else s
G=json.load(open('raw/games.json'))
C=json.load(open('raw/c2a.json')); S=C['S']; TM={Z(k):v for k,v in C['TM'].items()}
LG={Z(k):v for k,v in json.load(open('raw/logos.json')).items()}
J=lambda x: json.loads(x) if x else None
HM='Hill-Murray'
games=[]
for g in G:
    ld=json.loads(g['ld'][0]); a=Z(ld['awayTeam']['name']); h=Z(ld['homeTeam']['name'])
    loc=ld['location']['name']
    if loc.startswith('3700 Monterey'): loc='St. Louis Park Rec Center'
    games.append(dict(id=g['id'],t=ld['startDate'],a=a,h=h,loc=loc,raw=g))
T=[HM]+[]
for x in games:
    for n in (x['a'],x['h']):
        if n not in T: T.append(n)
L=[]
for x in games:
    if x['loc'] not in L: L.append(x['loc'])
def tcode(iso):
    y=iso[:4]; return ('6' if y=='2026' else '7')+iso[5:10]+' '+iso[11:16]
R=[[x['id'],tcode(x['t']),T.index(x['a']),T.index(x['h']),L.index(x['loc']),0] for x in games]
def strength(d):
    d=d.lower()
    return 'PP' if 'power play' in d else 'SH' if 'short' in d else 'EV'
def secs(s): return f"{s//60}:{s%60:02d}"
RESULTS={};DETAIL={};LINES={}
for x in games:
    g=x['raw']; hA=J(g['hdrA']); hH=J(g['hdrH'])
    if not isinstance(hA.get('score'),int): continue
    ai,hi=T.index(x['a']),T.index(x['h'])
    ss=J(g['ss']) or {}
    goals=[]; per={1:[0,0],2:[0,0],3:[0,0]}; ot=None
    evs=[]
    for pk,lst in ss.items():
        for e in lst: evs.append(e)
    evs.sort(key=lambda e:(e['position'], int(e['clock'].split(':')[0])*60+int(e['clock'].split(':')[1])))
    pa,ph=0,0
    for e in evs:
        sa=e['scoreAfter']; side=0 if sa['away']>pa else 1; pa,ph=sa['away'],sa['home']
        p=e['position']
        if p in per: per[p][side]+=1
        else: ot=ot or [0,0]; ot[side]+=1
        d=e['description']; m=re.match(r'(#\d+ [^(]+?)\s*\(([^)]*)\)\s*(?:\((.*)\))?$',d)
        scorer=m.group(1).strip() if m else d; ast=[s.strip() for s in (m.group(3) or '').split(',') if s.strip()] if m else []
        clk=e['clock']  # Strib clock = elapsed? keep as listed
        goals.append([p,clk,[ai,hi][side],scorer,strength(d),ast])
    sh=[J(g['ags'])['skater']['shotsOnGoal'], J(g['hgs'])['skater']['shotsOnGoal']]
    info={'p':[per[1],per[2],per[3]],'sh':sh}
    if ot: info['ot']=ot
    RESULTS[str(x['id'])]=[hA['score'],hH['score'],info]
    gk=[]
    for side,key in ((0,'aas'),(1,'has')):
        for q in (J(g[key]) or {}).get('goalie',[]):
            st=q['stats']
            if not st.get('minutesPlayed'): continue
            gk.append([[ai,hi][side], f"{q['name']} #{q['jerseyNumber']}", secs(st['minutesPlayed']), st['shotsOnGoal'], st['goalsAgainst'], st['saves']])
    DETAIL[str(x['id'])]={'goals':goals,'gk':gk}
    us='has' if x['h']==HM else 'aas'
    ln=[]
    for q in J(g[us])['skater']:
        st=q['stats']
        if st['goals'] or st['assists'] or st['penaltyMinutes']:
            ln.append([q['name'],int(q['jerseyNumber']),st['goals'],st['assists'],st['penaltyMinutes']])
    ln.sort(key=lambda r:(-(r[2]+r[3]),-r[2]))
    LINES[str(x['id'])]=ln
SCHED={'T':T,'L':L,'R':R}
# roster
ROS={1:('Zoey Tessier','G',11),13:('Charlotte Sampair','F',9),4:('Addy McLay','D',12),5:('Gwynn Skoogman','F',11),7:('Hannah Rychley','F',10),8:('Taylin Engelhardt','D',11),9:('Lucy Pohl','D',9),11:('Stella Rankin','F',10),14:('Olivia Braunshausen','D',11),15:('Jahnica Holtzleicer','D',11),17:('Taylor Miller','F',11),18:('Zoe Neurer','F',9),19:('Reese Unklesbay','F',11),21:('Anna Pohl','F',10),22:('Jaycee Chatleain','F',12),25:('Taylee Manion','D',11),26:('Elliana Engelhardt','F',12),27:('Emily Pohl','F',12),28:('Ingrid Newman','F',10),40:('Piper Tam','G',10)}
# season totals summed from the per-game Strib box scores (Strib's season page lags a game behind)
PL={}; GK={}
for x in games:
    g=x['raw']; hA=J(g['hdrA']); hH=J(g['hdrH'])
    if not isinstance(hA.get('score'),int): continue
    home=x['h']==HM; us,them=(hH['score'],hA['score']) if home else (hA['score'],hH['score'])
    box=J(g['has' if home else 'aas'])
    for q in box['skater']:
        st=q['stats']; n=int(q['jerseyNumber'])
        if n not in ROS: continue
        nm,pos,gr=ROS[n]; r=PL.setdefault(n,[n,nm,pos,gr]+[0]*10)
        r[4]+=1; r[5]+=st['goals']; r[6]+=st['assists']; r[7]+=st['goals']+st['assists']
        r[8]+=st['powerPlayGoals']; r[9]+=st['powerPlayAssists']; r[10]+=st['shortHandedGoals']; r[11]+=st['shortHandedAssists']
        r[12]+=st['penaltyMinutes']; r[13]+=st['gameWinningGoals']
    for q in box.get('goalie',[]):
        st=q['stats']
        if not st.get('minutesPlayed'): continue
        n=int(q['jerseyNumber']); r=GK.setdefault(n,dict(gp=0,sec=0,w=0,l=0,t=0,sog=0,ga=0,sv=0,so=0))
        r['gp']+=1; r['sec']+=st['minutesPlayed']; r['sog']+=st['shotsOnGoal']; r['ga']+=st['goalsAgainst']; r['sv']+=st['saves']
        r['w' if us>them else 'l' if us<them else 't']+=1; r['so']+= st['goalsAgainst']==0
PLAYERS=[PL[k] for k in sorted(PL)]
GOALIES=[]
for n,r in sorted(GK.items(), key=lambda kv:-kv[1]['sec']):
    nm,pos,gr=ROS[n]; m=r['sec']/60
    GOALIES.append([n,nm,gr,r['gp'],f"{r['sec']//60}:{r['sec']%60:02d}",r['w'],r['l'],r['t'],r['sog'],r['ga'],r['sv'],f"{r['ga']*51/m:.2f}",(f"{r['sv']/r['sog']:.3f}").lstrip('0'),r['so']])
# ABBR
AB={HM:'HM','Orono':'ORO','Alexandria Area':'ALX','Moorhead':'MHD','Rosemount':'ROS','River Cities':'RC','Eden Prairie':'EP','Maple Grove':'MG','Hastings':'HAS','St. Paul/Two Rivers':'SPTR','Holy Family':'HF','Cretin-Derham Hall':'CDH','Bemidji':'BEM','Centennial/Spring Lake Park':'CSLP','Edina':'EDI','Simley':'SIM','Dodge County':'DC','South St. Paul':'SSP','Andover':'AND','Proctor/Hermantown':'P/H','Breck':'BRK',"Benilde-St. Margaret's":'BSM'}
ABBR={str(i):AB[n] for i,n in enumerate(T)}
CONF=[T.index(n) for n in ['Hill-Murray','Hastings','St. Paul/Two Rivers','Simley','South St. Paul']]
LOGOS={str(i):LG.get(n,'') for i,n in enumerate(T) if i>0}
# class 2A ribbon
teams=[];tix={}
def tid(name):
    if name not in tix:
        tm=TM.get(name,{}); cls=(tm.get('cls') or '').replace('Class ',''); sec=(tm.get('sec') or '').replace('Section ','')
        tix[name]=len(teams); teams.append([name,cls,sec,tm.get('uri') or ''])
    return tix[name]
gl=[]
for k,v in sorted(((k,v) for k,v in S.items() if not k.startswith('err')), key=lambda kv: kv[1][0]):
    st=v[3]
    if st=='Postponed': continue
    fin=st.startswith('FINAL')
    a=Z(v[4][0]); h=Z(v[5][0])
    if a=='TBD' or h=='TBD': continue
    t=v[0].replace('$D','')[:16]
    gl.append([k,t,tid(a),tid(h),1 if fin else 0, v[4][1] if fin else 0, v[5][1] if fin else 0, 1 if st=='FINAL/OT' else 0, v[2], v[1]])
order=sorted(range(len(teams)),key=lambda i:teams[i][0])
remap={o:i for i,o in enumerate(order)}
teams2=[teams[o] for o in order]
for g in gl: g[2]=remap[g[2]]; g[3]=remap[g[3]]
logos2={str(i):LG[t[0]] for i,t in enumerate(teams2) if LG.get(t[0])}
import datetime, zoneinfo
C2A={'snap':datetime.datetime.now(zoneinfo.ZoneInfo('America/Chicago')).date().isoformat(),'teams':teams2,'games':gl,'logos':logos2}
REC=json.load(open('raw/rec.json'));OVR={k:REC[k] for k in ['Hastings','St. Paul/Two Rivers','Simley','South St. Paul']}
