"""Café Krijnen, Dubbelstraat 88 (hoek Klein Weike), Bergen op Zoom - FreeCAD-model van de buitenkant.
Draaien: scripts/bouw.sh. Document in mm. x = oost, y = noord, z = 0 = maaiveld (NAP +5,06 m). Elke gevel is getekend in eigen assen: u naar rechts, -y naar de straat, z omhoog.
Herkomst van de maten: [F] teruggerekend uit twee foto's (gezamenlijke camera-oplossing, ca. 5 cm), [L] laserhoogte, [B] BAG-omtrek, [O] luchtfoto, [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Cafe_Krijnen'
for f_ in('gereedschap','bekleding','vrij','hulp'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
sys.path.insert(0,ROOT+'/scripts/lokaal'); import lok
from scipy import ndimage
uu=shapely.union_all; sbox=shapely.box; pol=lambda l:Polygon([tuple(p) for p in l]).buffer(0)
G1,G2,G3,G4,G5,G8,G9='1 Straatgevel','2 Zijgevel Klein Weike','3 Dak','4 Achterbouw','5 Luifels','8 Terras','9 Straat'
TINT['bak']=TINT['bk2']=TINT['kop']=['cb0','cb1','cb2']; ZW,RO=['panz0','panz1','panz2'],['panr0','panr1','panr2']
# ================================================================ plaats [B]
aF,aS=math.radians(-25.72),math.radians(76.68-180); rm=lambda a,o:App.Matrix(math.cos(a),-math.sin(a),0,o[0]*1000, math.sin(a),math.cos(a),0,o[1]*1000, 0,0,1,0, 0,0,0,1)
C=np.array([-5.61,-3.96]); U=np.array([math.cos(aF),math.sin(aF)]); W=-np.array([math.cos(aS),math.sin(aS)]); nF,nS=np.array([U[1],-U[0]]),np.array([-W[1],W[0]])      # nF, nS wijzen naar buiten
LF,LH,LS=9.42,8.6,11.63; F_=C+U*LF; Hn=C+W*LH; Wn=C+W*LS; MF,MS=rm(aF,C),rm(aS,C)                                      # straatgevel, hoofdhuis en hele zijgevel
HH=pol([C,F_,(4.646,1.921),(5.119,1.795),(5.214,2.18),Hn]); AB=pol([Hn,(5.214,2.18),(5.743,4.321),(3.461,4.89),(3.53,5.68),(-1.03,6.863),Wn])
ZG,ZT,ZV,INS=3.72,6.5,6.42,1.39                                                                                         # dakvlak bij de gevel, dakrand, plat dak, terugligging van de knik [L,F]
def rand(A,B,z0,s):
    n=np.array([-(B-A)[1],(B-A)[0]])/np.linalg.norm(B-A); return (s*n[0],s*n[1],z0-s*float(n@A))
pl2=lambda P,a,b:comp([Part.Face([Part.makePolygon([V(x*1000,y*1000,a*1000) for x,y in q.coords]) for q in[g.exterior]+list(g.interiors)]).extrude(V(0,0,(b-a)*1000)) for g in getattr(P,'geoms',[P]) if g.geom_type=='Polygon' and g.area>.02])
class Vak:
    """verzamelt onderdelen in gevelassen per naam en zet ze als een object op hun plaats"""
    def __init__(s,M,g,pre=''): s.M,s.g,s.d,s.t,s.p=M,g,{},{},pre
    def __call__(s,nm,kl,*q): s.d.setdefault((nm,kl),[]).extend(x for l in q for x in(l if isinstance(l,(list,tuple)) else [l]))
    def m(s,nm,kl,T): s.t.setdefault((nm,kl),[]).append(np.asarray(T,float).reshape(-1,3,3))
    def rij(s,nm,kl,T,p): mesh(s.p+nm,T,s.g,kl,[s.M*schuif(*q) for q in p])       # zelfde onderdeel vaker geplaatst
    def uniek(s,n,k):
        if n in OB and n+' ('+k+')' in OB: raise ValueError('dubbele naam '+n)
    def klaar(s):
        for (n,k),l in s.d.items(): s.uniek(s.p+n,k); zet(s.p+n if s.p+n not in OB else s.p+n+' ('+k+')',_tr(comp(l),s.M),s.g,k)
        M=nm4(s.M)
        for (n,k),l in s.t.items(): s.uniek(s.p+n,k); mesh(s.p+n if s.p+n not in OB else s.p+n+' ('+k+')',zetm(np.concatenate(l),M),s.g,k)
def ringp(P,b): return P.difference(P.buffer(-b,join_style=2))
def gordijn(x0,x1,z0,z1,y,st=26,a=9):                                   # geplooide vitrage
    n=max(8,int((x1-x0)/st)); f=lambda i:y+a*math.sin(i*2.1)+a*.5*math.sin(i*.9+x0); xs=np.linspace(x0,x1,n+1); t=[]
    for i in range(n): a_,b_,c_,d_=(xs[i],f(i),z0),(xs[i+1],f(i+1),z0),(xs[i+1],f(i+1),z1),(xs[i],f(i),z1); t+=[(a_,b_,c_),(a_,c_,d_)]
    return t
def letters(t,x,z,h,fam='DejaVu Serif',breed=1.):
    P=Polygon()
    for p in TextPath((0,0),t,size=100,prop=FontProperties(family=fam,weight='bold')).to_polygons():
        if len(p)>3: P=P.symmetric_difference(Polygon(p).buffer(0))
    a=P.bounds; k=h/(a[3]-a[1]); P=shapely.affinity.scale(P,k*breed,k,origin=(0,0)); a=P.bounds; return shapely.affinity.translate(P,x-(a[0]+a[2])/2,z-(a[1]+a[3])/2).simplify(.4)
def ring(P,b): return P.difference(P.buffer(-b,join_style=2))
S1=Vak(MF,G1,'Straatgevel - '); Z1=Vak(MS,G2,'Zijgevel - ')
# ================================================================ 1. straatgevel [F]: bruine baksteen, zwarte plint, rode deur, twee winkelramen
ZB=3.62; DEUR=(380,1460,-120,2640); PUI=[(2060,4560),(5400,8400)]; ZR=(640,2560)                                           # deur en eerste raam uit de foto's; tweede raam volgens de luifel op de luchtfoto; bovenkant ramen (achter de luifel) [A]
P=sbox(0,-400,LF*1000,ZB*1000).difference(uu([sbox(DEUR[0],-120,DEUR[1],DEUR[3])]+[sbox(a,ZR[0],b,ZR[1]) for a,b in PUI]))
S1('muur','bakvoeg',pp(P,0,330)); PL=P.intersection(sbox(-1,-500,1e5,430)); S1('plint','plint',pp(PL,-26,0)); bekleed(assen(MF),P.difference(sbox(-1,-500,1e5,430)),RB('bak'),G1+'/Metselwerk')
S1('donkere ruimte achter de ramen','nacht',box(60,LF*1000-60,430,445,0,3500))
for q,(a,b) in enumerate(PUI):                                                                                            # rollaag boven de ramen, hardstenen dorpels
    S1('dorpels','hardsteen',profiel([(-95,ZR[0]-150),(-95,ZR[0]-22),(120,ZR[0]),(120,ZR[0]-150)],a-70,b+70))
    K=sbox(a,ZR[0],b,ZR[1]); fw=88; m=(a+b)/2; vak_=[(a+fw,m-fw/2),(m+fw/2,b-fw)]; zk=2010
    S1('kozijnen','kozijnwit',pp(K.difference(uu([sbox(x0,ZR[0]+fw,x1,z1) for x0,x1 in vak_ for z1 in(ZR[1]-fw,)])),62,150),*[box(x0,x1,62,150,zk-38,zk+38) for x0,x1 in vak_])
    S1('kozijnen - sponning','roomwit',pp(ring(K.buffer(-8),14),54,62))
    for x0,x1 in vak_:
        for z0,z1 in((ZR[0]+fw,zk-38),(zk+38,ZR[1]-fw)):
            R_=sbox(x0,z0,x1,z1); G_=R_.buffer(-58,join_style=2); S1('ramen','oker',pp(ring(R_,58),84,136),pp(ring(G_,12),92,128)); S1('glas','glas',pp(G_,108,112))
        S1.m('vitrage','vitrage',gordijn(x0+70,x1-70,ZR[0]+150,1560,101,st=22,a=5)); S1('gordijnroeden','messing',buis((x0+60,97,1566),(x1-60,97,1566),7)); S1.m('valletjes','vitrage',gordijn(x0+70,x1-70,2230,2410,101,st=18,a=4))
        S1('vensterbanken','oker',box(x0+20,x1-20,150,330,ZR[0]+40,ZR[0]+70))
# ---- deur: 6 ruitjes, brievenbus, twee panelen onder, messing kruk rechts [foto]
a,b,z0,z1=DEUR; fw=78; S1('deurkozijn','kozijnwit',pp(sbox(a,z0,b,z1).difference(uu([sbox(a+fw,z0,b-fw,2070),sbox(a+fw,2145,b-fw,z1-fw)])),30,150)); S1('stoep onder de deur','hardsteen',box(a-40,b+40,-240,330,-330,-120))
B_=sbox(a+fw,2145,b-fw,z1-fw); S1('bovenlicht','oker',pp(ring(B_,46),60,115)); S1('glas','glas',pp(B_.buffer(-46,join_style=2),85,89))
x0,x1,d0,d1=a+fw+4,b-fw-4,z0+8,2066; D=sbox(x0,d0,x1,d1); m=(x0+x1)/2; st=112; rx=[(x0+st,m-19),(m+19,x1-st)]; zz=[1010,1010+306,1010+612,1010+918]; ru=[sbox(p_,c+(19 if i else 0),q_,d_-19) for p_,q_ in rx for i,(c,d_) in enumerate(zip(zz,zz[1:]))]
pn=[sbox(p_,d0+190,q_,740) for p_,q_ in rx]; S1('deur','deurrood',pp(D.difference(uu(ru+pn)),58,100),*[pp(ring(r,14),66,92) for r in ru],*[pp(ring(p_,20),66,90) for p_ in pn],*[pp(p_,82,96) for p_ in pn],*[pp(p_.buffer(-52,join_style=2),70,82) for p_ in pn]); S1('deur - ruitjes','rookglas',*[pp(r,80,84) for r in ru])
S1('deur - weldorpel','deurrood',profiel([(58,d0+60),(18,d0+38),(18,d0+20),(58,d0+20)],x0+10,x1-10)); BR=sbox(m-150,860,m+150,935)
S1('deur - messing beslag','messing',pp(ring(BR,14),46,58),pp(BR.buffer(-16),52,58),box(x1-78,x1-38,50,58,850,1095),buis((x1-58,58,1010),(x1-58,8,1010),9),buis((x1-58,10,1010),(x1-178,10,1010),9),Part.makeSphere(11,V(x1-178,10,1010)),Part.makeCylinder(10,14,V(x1-58,58,905),V(0,-1,0)))
S1('huisnummer','gevelwit',box(168,300,-26,-9,1560,1690)); S1('huisnummer - cijfers','zwart',pp(letters('88',234,1625,84,'DejaVu Sans',.8),-29,-26),*[Part.makeCylinder(4,4,V(x,-26,1625),V(0,-1,0)) for x in(178,290)])
S1('bord tapvergunning','gevelwit',box(1610,1960,-24,-9,1690,1880)); S1('bord tapvergunning - tekst','zwart',pp(uu([letters('TAP',1785,1830,54,'DejaVu Sans Condensed'),letters('VERGUNNING',1785,1745,54,'DejaVu Sans Condensed',.72)]),-27,-24))
S1('mededelingenbord','gevelwit',box(150,320,-30,-9,1990,2270)); S1('mededelingenbord - pictogrammen','deurroodl',*[box(172+i*46,202+i*46,-33,-30,2030+k*55,2062+k*55) for i in range(3) for k in range(3)]); S1('mededelingenbord - kop','oker',box(160,310,-33,-30,2215,2260))
# ================================================================ 2. zijgevel Klein Weike [F]: wit pleisterwerk, donkere plint, twee ramen onder een luifel
sx=lambda v0,v1:(-v1*1000,-v0*1000); RZ=[(1.96,3.05),(4.02,5.10)]; zr=(660,2420)                                                # bovenkant achter de luifel [A]
P=sbox(-LH*1000,-400,0,ZB*1000).difference(uu([sbox(sx(*r)[0],zr[0],sx(*r)[1],zr[1]) for r in RZ])); Z1('muur','gevelwit',pp(P.difference(sbox(-1e5,-500,1e5,330)),0,330)); Z1('plint','plint',pp(P.intersection(sbox(-1e5,-500,1e5,330)),-18,330)); Z1('donkere ruimte achter de ramen','nacht',box(-LH*1000+300,-700,430,445,0,3500))
for r in RZ:
    a,b=sx(*r); K=sbox(a,zr[0],b,zr[1]); m=(a+b)/2; vk=[(a+62,m-34),(m+34,b-62)]; zk=1930; Z1('kozijnen','oker',pp(K.difference(uu([sbox(p_,zr[0]+62,q_,zr[1]-62) for p_,q_ in vk])),52,130),*[box(p_,q_,52,130,zk-32,zk+32) for p_,q_ in vk]); Z1('dorpels','plint',profiel([(-60,zr[0]-70),(-60,zr[0]-15),(110,zr[0]),(110,zr[0]-70)],a-45,b+45))
    for p_,q_ in vk:
        for c,d_ in((zr[0]+62,zk-32),(zk+32,zr[1]-62)): R_=sbox(p_,c,q_,d_); G_=R_.buffer(-44,join_style=2); Z1('ramen','oker',pp(ring(R_,44),66,112)); Z1('glas','glas',pp(G_,88,92))
        Z1.m('vitrage','vitrage',gordijn(p_+46,q_-46,zr[0]+110,1520,81,st=20,a=5)); Z1('gordijnroeden','messing',buis((p_+46,78,1526),(q_-46,78,1526),6))
Z1('straatnaambord','bordblauw',box(-1090,-460,-22,0,2780,2930)); Z1('straatnaambord - tekst','luifwit',pp(letters('KLEIN WEIKE',-775,2855,72,'DejaVu Sans',.86).union(ring(sbox(-1078,2792,-472,2918),5)),-24,-22))
# ---- schakelkast op grijze sokkel [F] en plantenbak erop
Z1('schakelkast - sokkel','plint',box(-1590,-370,-450,-30,-350,150)); Z1('schakelkast','gevelwit',box(-1570,-390,-430,-30,150,850),box(-1610,-350,-470,-20,850,900)); Z1('schakelkast - deuren','voeg',box(-983,-977,-433,-430,170,835),box(-1550,-410,-433,-430,168,173)); Z1('schakelkast - slot','zwart',box(-1010,-992,-438,-430,430,520))
# ---- groene lantaarn met cremekleurig glas op een gekrulde arm [F]
lx,ly,lz=-870,-330,2060; H4=lambda r0,r1,z0,z1:veelvlak([[(lx+s*r0,ly+t*r0,z0) for s,t in((-1,-1),(-1,1),(1,1),(1,-1))],[(lx+s*r1,ly+t*r1,z1) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))]]+[[(lx+a_[0]*r0,ly+a_[1]*r0,z0),(lx+b_[0]*r0,ly+b_[1]*r0,z0),(lx+b_[0]*r1,ly+b_[1]*r1,z1),(lx+a_[0]*r1,ly+a_[1]*r1,z1)] for a_,b_ in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1)))])
Z1('lantaarn - glas','lampglas',H4(82,138,lz,lz+270)); hk4=[(-1,-1),(1,-1),(1,1),(-1,1)]
Z1('lantaarn','lantgroen',H4(96,96,lz-26,lz),H4(156,156,lz+270,lz+292),H4(150,62,lz+292,lz+390),H4(74,74,lz+390,lz+402),H4(58,34,lz+402,lz+450),Part.makeSphere(26,V(lx,ly,lz+470)),buis((lx,ly,lz-26),(lx,ly,lz-120),15),Part.makeSphere(24,V(lx,ly,lz-60)),*[buis((lx+s*84,ly+t*84,lz),(lx+s*140,ly+t*140,lz+270),9) for s,t in hk4],*[buis((lx+hk4[i][0]*111,ly+hk4[i][1]*111,lz+140),(lx+hk4[(i+1)%4][0]*111,ly+hk4[(i+1)%4][1]*111,lz+140),5) for i in range(4)],box(lx-45,lx+45,-16,0,lz-330,lz-20))
q=np.array([(0,y,z) for y,z in bez((-10,lz-300),(-60,lz-330),(-170,lz-330),(ly,lz-110),n=20)]+[]); Z1.m('lantaarn - arm','lantgroen',veeg(q+np.array([lx,0,0]),[(13*math.cos(t),13*math.sin(t)) for t in np.linspace(0,2*math.pi,10,endpoint=False)],dicht=False)); t_=np.linspace(0,1,34); q=np.c_[np.full(34,lx),-120-62*(1-.8*t_)*np.cos(t_*9),lz-175+62*(1-.8*t_)*np.sin(t_*9)]; Z1.m('lantaarn - arm','lantgroen',veeg(q,[(7*math.cos(t),7*math.sin(t)) for t in np.linspace(0,2*math.pi,8,endpoint=False)],dicht=False))
# ================================================================ 3. dak: gebogen mansarde aan twee zijden, plat dak, dakkapellen
sl=(ZT-ZG)/INS; pF,pS=rand(C,F_,ZG,sl),rand(Hn,C,ZG,sl); pp_=(0.,0.,ZT); OV=.13
buitenrand=HH.union(pol([C+(nF+nS)/(1+nF@nS)*OV,F_+nF*OV,F_,C])).union(pol([C+(nF+nS)/(1+nF@nS)*OV,C,Hn,Hn+nS*OV]))
KAP=[('Straatzijde',MF,5450,1650,-1),('Zijkant',MS,-3540,1690,1)]                                                              # dakkapellen: midden en halve breedte [F,O]
Zk=(4330,5640); inst=300
def helling(nm,p,q,kap,P0,tint,groep,zt=ZT,zg=None):
    """een pannenvlak met uitsparing voor de dakkapel"""
    r=P0.intersection(hv(p,(0.,0.,zt)))
    for q_ in q: r=r.intersection(hv(p,q_))
    c=[tuple(k) for k in list(shapely.geometry.polygon.orient(r).exterior.coords)[:-1]]; n=V(-p[0],-p[1],1); n.normalize(); u=V(0,0,1).cross(n); u.normalize(); w=n.cross(u); Q=[V(x*1000,y*1000,zv(p,(x,y))*1000) for x,y in c]; o=min(Q,key=lambda k:k.z); Pv=Polygon([((k-o).dot(u),(k-o).dot(w)) for k in Q]).buffer(0)
    if kap:
        M,xc,hb=kap; e=M*V(xc,0,0); m=(e-o).dot(u); Pv=Pv.difference(sbox(m-hb+15,(Zk[0]+10-o.z)/w.z,m+hb-15,(Zk[1]+80-o.z)/w.z))
    TINT['pan']=tint; golf((o,u,w,n),Pv,groep); return c
def lichaam(P0,pl_,z0):                                                                                                  # dakvolume onder de pannen
    S=[]
    for i,p in enumerate(pl_):
        r=P0
        for j,q in enumerate(pl_):
            if j!=i: r=r.intersection(hv(p,q))
        for g in getattr(r,'geoms',[r]):
            if g.geom_type!='Polygon' or g.area<.01: continue
            c=list(shapely.geometry.polygon.orient(g).exterior.coords)[:-1]; b_=[(x*1000,y*1000,z0*1000) for x,y in c]; t_=[(x*1000,y*1000,max(z0+.01,zv(p,(x,y)))*1000) for x,y in c]; n=len(c); S.append(veelvlak([b_[::-1],t_]+[[b_[i_],b_[(i_+1)%n],t_[(i_+1)%n],t_[i_]] for i_ in range(n)]))
    return S
snij=comp([_tr(box(xc-hb+20,xc+hb-20,-500,inst+620,Zk[0]+10,Zk[1]+90),M) for _,M,xc,hb,_s in KAP])
zet('Dak - volume',comp([s.cut(snij) for s in lichaam(HH,[pF,pS,(0.,0.,ZV)],3.5)]),G3,'leidonker')
helling('straat',pF,[pS],KAP[0][1:4],buitenrand,ZW,G3+'/Dakpannen'); helling('zij',pS,[pF],KAP[1][1:4],buitenrand,ZW,G3+'/Dakpannen')
hp=lambda d,z:tuple(C-(nF+nS)/(1+nF@nS)*d)+(z,); keper=vorst(hp(-.10,ZG-.10*sl+.07),hp(INS,ZT+.07)); zet('Dak - hoekkepervorsten',comp(keper),G3,'panz'); q=hp(-.12,ZG-.12*sl+.07); zet('Dak - bol op de hoekkeper',Part.makeSphere(105,V(*[v*1000 for v in q])),G3,'panz')
D3=Vak(MF,G3,'Plat dak - '); D4=Vak(MS,G3,'Plat dak - ')
PD=HH.intersection(hv(pF,(0,0,ZT))).intersection(hv(pS,(0,0,ZT))) if False else HH.intersection(Polygon([tuple(C-(nF+nS)/(1+nF@nS)*INS),tuple(F_-nF*INS+U*3),tuple(F_-nF*20+U*3),tuple(Hn-nS*9+W*9),tuple(Hn-nS*INS+W*9)]))
zet('Plat dak - dakleer',pl2(PD,ZV-.02,ZV+.02),G3,'dakleer'); zet('Plat dak - dakrand',pl2(PD.difference(PD.buffer(-.13,join_style=2)),ZV,ZT+.05),G3,'loodwit'); zet('Plat dak - daktrim',pl2(PD.buffer(.03,join_style=2).difference(PD.buffer(-.05,join_style=2)),ZT+.02,ZT+.075),G3,'zink')
# ---- witte opstand langs de rechterbuur [O] en gevelafwerking achter
hb_=lambda y:1000*(ZG+sl*y); D3('opstand rechts','gevelwit',_tr(profiel([(-130,ZG*1000-420),(-130,ZG*1000-130),(INS*1000,ZT*1000+190),(INS*1000+300,ZT*1000+190),(INS*1000+300,ZV*1000-300)],LF*1000-190,LF*1000+20),App.Matrix())); D3('opstand rechts - loodafdekking','loodwit',staaf((LF*1000-85,-140,ZG*1000-120),(LF*1000-85,INS*1000,ZT*1000+205),230,26) if False else profiel([(-140,ZG*1000-145),(-140,ZG*1000-115),(INS*1000-8,ZT*1000+215),(INS*1000+300,ZT*1000+215),(INS*1000+300,ZT*1000+190),(INS*1000,ZT*1000+190)],LF*1000-215,LF*1000+30))
Z1('windveer aan de achterbouw','roomwit',profiel([(-150,ZG*1000-330),(-150,ZG*1000-120),(INS*1000-6,ZT*1000+80),(INS*1000+140,ZT*1000+80),(INS*1000+140,ZT*1000-120)],-LH*1000-25,-LH*1000+45))
# ---- kroonlijst met bakgoot, in verstek om de hoek [F]
gl=[tuple(Hn),tuple(C),tuple(F_)]; zet('Goot - kroonlijst',omloop([(0,3.27),(.05,3.27),(.06,3.33),(.12,3.36),(.14,3.42),(.29,3.44),(.30,3.47),(.33,3.50),(.35,3.66),(.33,3.67),(.31,3.52),(.02,3.50),(0,3.50)],gl),G3,'roomwit'); zet('Goot - zinken bak',omloop([(.012,3.505),(.312,3.525),(.332,3.672),(.352,3.672),(.352,3.684),(.322,3.684),(.30,3.54),(.024,3.52),(.024,3.66),(.012,3.66)],gl),G3,'zink')
ZP=Vak(MS,G2,'Regenpijp - ')
def pijp(x,top,u=70):
    ZP('zink','zink',buis((x,-u,-150),(x,-u,top-260),40),buis((x,-u,top-260),(x,-u-130,top-90),40),buis((x,-u-130,top-90),(x,-u-130,top),40),Part.makeSphere(41,V(x,-u,top-260)),Part.makeSphere(41,V(x,-u-130,top-90)),*[Part.makeCylinder(46,60,V(x,-u,z)) for z in(500,1900,top-330)]); ZP('beugels','zinkdonker',*[box(x-52,x+52,-u-6,0,z,z+26) for z in(420,1600,2600)]); ZP('voetstuk','ijzer',Part.makeCylinder(50,650,V(x,-u,-250)))
pijp(-130,3460); pijp(-LH*1000+90,3460)
# ---- dakkapellen [F]: creme rabatdelen, okergele dakrand, twee paar openslaande ramen
def kapel(nm,M,xc,hb,kant):
    F=Vak(M*schuif(xc,inst,0),G3+'/Dakkapellen','Dakkapel %s - '%nm); z0,z1=Zk; dp=INS*1000-inst+60; rm_=[(-hb+150,-hb+150+1180),(hb-150-1180,hb-150)]; O=[sbox(a,z0+130,b,z1-90) for a,b in rm_]; V_=sbox(-hb,z0,hb,z1).difference(uu(O))
    F('romp','roomwit',pp(V_,0,60),box(-hb,-hb+60,0,dp,z0,z1),box(hb-60,hb,0,dp,z0,z1)); F('binnen','nacht',box(-hb+60,hb-60,420,440,z0,z1)); n=int((z1-z0)/118)
    for i in range(n+1):                                                                                                  # rabat: elk deel onder iets naar voren
        a=z0+i*118; b=min(z1,a+118)
        if b-a<20: continue
        for g in(lambda s:getattr(s,'geoms',[s]))(V_.intersection(sbox(-hb,a,hb,b))):
            if g.geom_type=='Polygon' and g.area>200: x0,_,x1,_=g.bounds; F('rabatdelen','roomwit',profiel([(0,a),(-24,a),(-10,b),(0,b)],x0,x1))
        for s in(-1,1): F('rabatdelen','roomwit',veelvlak((lambda q:[[p for p in q[:4]][::1],q[4:][::-1]]+[[q[i_],q[4+i_],q[4+(i_+1)%4],q[(i_+1)%4]] for i_ in range(4)])([(s*hb,y,z) if not o else (s*(hb+o),y,z) for y in(0,dp) for o,z in((0,a),(24,a),(10,b),(0,b))])))
    F('hoeklatten','roomwit',*[box(s*hb-(0 if s>0 else 32),s*hb+(32 if s>0 else 0),-34,6,z0,z1) for s in(-1,1)])
    for a,b in rm_:
        K=sbox(a,z0+130,b,z1-90); m=(a+b)/2; vk=[(a+48,m-24),(m+24,b-48)]; F('kozijnen','oker',pp(K.buffer(14,join_style=2).difference(uu([sbox(p_,z0+178,q_,z1-138) for p_,q_ in vk])),-30,78)); F('waterslag','zink',profiel([(-60,z0+92),(-60,z0+98),(0,z0+122),(0,z0+92)],a-30,b+30))
        for p_,q_ in vk: R_=sbox(p_,z0+178,q_,z1-138); F('ramen','roomwit',pp(ring(R_,46),6,54)); F('glas','glas',pp(R_.buffer(-46,join_style=2),28,32)); F.m('gordijnen','vitrage',gordijn(p_+47,p_+190,z0+226,z1-186,22,st=24,a=4)); F.m('gordijnen','vitrage',gordijn(q_-190,q_-47,z0+226,z1-186,22,st=24,a=4))
    F('boeiboord','oker',pp(sbox(-hb-190,z1-10,hb+190,z1+200),-250,-215),box(-hb-190,-hb-160,-215,dp+40,z1-10,z1+200),box(hb+160,hb+190,-215,dp+40,z1-10,z1+200)); F('overstek','roomwit',box(-hb-160,hb+160,-215,dp,z1-10,z1+12)); F('dakvulling','leidonker',box(-hb-160,hb+160,-215,dp+30,z1+12,z1+165)); F('dakleer','dakleer',box(-hb-160,hb+160,-215,dp+30,z1+165,z1+175)); T=sbox(-hb-198,-258,hb+198,dp+40); F('daktrim','zink',*[box(-hb-200,hb+200,-260,-205,z1+200,z1+214),box(-hb-200,-hb-150,-205,dp+40,z1+200,z1+214),box(hb+150,hb+200,-205,dp+40,z1+200,z1+214)])
    F('loodslab','loodwit',profiel([(-196,z0-200),(-212,z0-192),(-40,z0+14),(0,z0+14),(0,z0+2)],-hb-40,hb+40)); F.klaar()
for nm,M,xc,hb,k in KAP: kapel(nm.lower(),M,xc,hb,k)
# ---- op het platte dak: zonnepanelen, lichtkoepel, toestellen en pijpen [O]
def opdak(px,py): H0=C-(nF+nS)/(1+nF@nS)*INS; return H0+np.array([(px-480)/58.,-(py-505)/58.])
def paneel(nm,p,a,til=10,b=1000,l=1650):
    F=Vak(rm(a,p)*App.Placement(V(0,0,ZV*1000+130),App.Rotation(V(1,0,0),til)).toMatrix(),G3+'/Zonnepanelen','Zonnepanelen - '); T=sbox(0,0,b,l); F('lijst '+nm,'staal',*[Part.Face(Part.makePolygon([V(x,y,0) for x,y in ring(T,22).exterior.coords])).cut(Part.Face(Part.makePolygon([V(x,y,0) for x,y in T.buffer(-22,join_style=2).exterior.coords]))).extrude(V(0,0,35))]); F('cellen '+nm,'zonnecel',box(22,b-22,22,l-22,6,28)); F('celnaden '+nm,'staaldonker',*[box(22+(b-44)*i/6-1.5,22+(b-44)*i/6+1.5,22,l-22,28,29) for i in range(1,6)],*[box(22,b-22,22+(l-44)*i/10-1.5,22+(l-44)*i/10+1.5,28,29) for i in range(1,10)]); F.klaar()
    F=Vak(rm(a,p),G3+'/Zonnepanelen','Zonnepanelen - '); F('steunen '+nm,'staaldonker',*[box(x,x+40,60,l*.97,ZV*1000+20,ZV*1000+60) for x in(120,b-160)],*[box(x,x+40,y,y+40,ZV*1000+20,ZV*1000+130+y*.17) for x in(120,b-160) for y in(80,l-140)]); F.klaar()
H0=C-(nF+nS)/(1+nF@nS)*INS; k=0
for i in range(3):
    for j in range(2): k+=1; paneel(str(k),H0+U*(.32+i*2.42+j*1.02)-nF*.30,aF)
hoekZ=math.radians(76.68-90)
for i in range(2):
    for j in range(2): k+=1; paneel(str(k),H0+W*(2.35+i*1.85)-nS*(.34+j*1.02),hoekZ)
for j in range(2): k+=1; paneel(str(k),H0+W*4.05-nS*(2.72+j*1.02),hoekZ)
def opzet(p,a,b,d,h,kl,nm,koepel=False):
    F=Vak(rm(a,p),G3+'/Op het platte dak','Plat dak - '); z=ZV*1000
    if koepel: F(nm+' - opstand','loodwit',box(-b/2,b/2,-d/2,d/2,z,z+230)); n=12; g=[(x,y) for x in np.linspace(-1,1,n+1) for y in np.linspace(-1,1,n+1)]; q=np.array([(x*b*.48,y*d*.48,z+230+230*(1-abs(x)**2.6)**.6*(1-abs(y)**2.6)**.6) for x,y in g]).reshape(n+1,n+1,3); a_,b_,c_,d_=q[:-1,:-1],q[1:,:-1],q[1:,1:],q[:-1,1:]; F.m(nm+' - koepel','gwit',np.concatenate([np.stack([a_,b_,c_],2).reshape(-1,3,3),np.stack([a_,c_,d_],2).reshape(-1,3,3)]))
    else: F(nm,kl,box(-b/2,b/2,-d/2,d/2,z+110,z+110+h)); F(nm+' - rooster','ijzer',*[box(-b/2+60,b/2-60,-d/2-6,-d/2,z+160+i*46,z+184+i*46) for i in range(int((h-90)/46))]); F(nm+' - voeten','ijzer',*[box(x-40,x+40,-d/2+20,d/2-20,z,z+110) for x in(-b/2+90,b/2-90)])
    F.klaar()
opzet(opdak(716,372),aF,950,950,0,'','lichtkoepel',True); opzet(opdak(676,442),aF,860,340,560,'gwit','buitenunit 1'); opzet(opdak(782,420),aF+math.radians(80),860,340,560,'gwit','buitenunit 2')
F=Vak(App.Matrix(),G3+'/Op het platte dak','Plat dak - ')
for i,(px,py,r,h) in enumerate(((568,405,60,420),(632,412,75,520),(833,292,75,620),(822,342,55,380),(838,382,55,380),(812,470,45,900))):
    x,y=opdak(px,py)*1000; z=ZV*1000; F('pijpen','zink' if i!=2 else 'panr',Part.makeCylinder(r,h,V(x,y,z)),Part.makeCone(r*2.2,r,90,V(x,y,z))); F('pijpkappen','zinkdonker',Part.makeCone(r*1.7,r*.3,70,V(x,y,z+h+45)),*[box(x+s*r*.8-4,x+s*r*.8+4,y-4,y+4,z+h-10,z+h+60) for s in(-1,1)])
F.klaar()
# ================================================================ 4. achterbouw [F,L,O]: lager, oranje pannen, rode deur, twee panelen
A4=Vak(MS,G4,'Achterbouw - '); zd=(8.82,9.80); P=sbox(-LS*1000,-400,-LH*1000,3480).difference(sbox(-zd[1]*1000,-160,-zd[0]*1000,2050)); A4('muur','gevelwit',pp(P.difference(sbox(-1e5,-500,1e5,200)),12,330)); A4('plint','plint',pp(P.intersection(sbox(-1e5,-500,1e5,200)),0,330))
a,b=-zd[1]*1000,-zd[0]*1000; A4('deurkozijn','kozijnwit',pp(sbox(a,-160,b,2050).difference(sbox(a+60,-160,b-60,1990)),50,150)); A4('dorpel','hardsteen',box(a-20,b+20,-60,330,-320,-150)); D=sbox(a+63,-140,b-63,1986); A4('deur','deurroodl',pp(D,80,122),*[box(a+63+(b-a-126)*i/6+3,a+63+(b-a-126)*(i+1)/6-3,72,80,-130,1980) for i in range(6)]); KJ=sbox(a+330,1340,b-330,1680); A4('deur - raampje','rookglas',pp(KJ,66,72)); A4('deur - raamlijst','kozijnwit',pp(ring(KJ.buffer(30,join_style=2),30),60,72)); A4('deur - beslag','messing',box(b-120,b-85,64,72,820,1010),buis((b-102,64,940),(b-102,20,940),8),buis((b-102,22,940),(b-215,22,940),8))
for i,(z0,z1) in enumerate(((1150,1850),(2000,2700))): A4('wandpanelen','paneelcreme',box(-11520,-10640,-26,12,z0,z1)); A4('wandpanelen - lijst','gevelwit',pp(ring(sbox(-11545,z0-25,-10615,z1+25),25),-34,12)); A4('wandpanelen - tekst','voeg',*[box(-11380,-11380+[560,640,480,600][k_],-28,-26,z1-190-k_*120,z1-160-k_*120) for k_ in range(4)])
A4('muurlamp','lantgroen',box(-10180-60,-10180+60,-130,0,2380,2420),Part.makeCone(110,40,120,V(-10180,-150,2400))); A4('muurlamp - glas','lampglas',Part.makeCylinder(60,150,V(-10180,-150,2255)))
pA=rand(Wn,Hn,3.62,1.08); ZA=5.88; zet('Achterbouw - dakvolume',comp(lichaam(AB,[pA,(0.,0.,ZA)],3.4)),G4,'leidonker'); AR=AB.union(pol([Hn,Wn,Wn+nS*.12,Hn+nS*.12])); helling('achterbouw',pA,[],None,AR.buffer(0),RO,G4+'/Dakpannen',zt=ZA+.02)
r=(ZA-3.62)/1.08; PA=AB.intersection(Polygon([tuple(Hn-nS*r-W*3),tuple(Wn-nS*r+W*3),tuple(Wn-nS*15+W*3),tuple(Hn-nS*15-W*3)])); zet('Achterbouw - plat dak',pl2(PA,ZA-.02,ZA+.03),G4,'dakleer'); zet('Achterbouw - dakrand',pl2(PA.difference(PA.buffer(-.12,join_style=2)),ZA,ZA+.12),G4,'loodwit')
gl=[tuple(Wn),tuple(Hn)]; zet('Achterbouw - goot',omloop([(0,3.24),(.05,3.25),(.10,3.32),(.13,3.34),(.15,3.52),(.13,3.52),(.115,3.36),(0,3.36)],gl),G4,'gevelwit'); zet('Achterbouw - zinken goot',omloop([(.005,3.365),(.112,3.38),(.135,3.532),(.16,3.532),(.16,3.542),(.125,3.542),(.10,3.39),(.005,3.375)],gl),G4,'zink')
KM=HH.difference(uu([pol([C-W*1,F_+U*1-W*1,F_+U*1-nF*.45,C-nF*.45-U*2]),pol([C+nS*1-W*2,C-nS*.45-W*2,Hn-nS*.45,Hn+nS*1])])); zet('Hoofdhuis - kern en achtergevels',pl2(KM,-.4,3.5),G4,'gevelwit'); KM=AB.difference(pol([Hn+nS*1,Hn-nS*.33,Wn-nS*.33+W*1,Wn+nS*1+W*1])); zet('Achterbouw - kern en achtergevels',pl2(KM,-.4,3.4),G4,'gevelwit')
# ================================================================ 5. luifels: ronde korfluifels, groen-creme gestreept [F,O]; de merknaam op het doek is weggelaten
def luifel(nm,M,x0,x1,zt=2860,zo=1900,d=900,tekst_=None,kast=(0,0)):
    F=Vak(M,G5,'Luifel %s - '%nm); hh=zt-zo; n=max(5,round((x1-x0)/88)); n+=1-n%2; b=(x1-x0)/n; K=36; T={'luifgroen':[],'luifwit':[]}; kl=lambda i:'luifgroen' if i%2==0 else 'luifwit'; an=np.linspace(math.pi/2,0,K+1)
    bol=lambda t:1+.010*(1-np.cos(((np.pi/2-t)*4/(np.pi/2))*2*math.pi))*-1                                                     # doek zakt licht door tussen de vier baleinen
    pr=np.c_[-d*np.cos(an)*bol(an),zo+hh*np.sin(an)*bol(an)]; dik=5
    Lz=letters(tekst_,(x0+x1)/2,zo-112,150 if x1-x0>1200 else 128) if tekst_ else Polygon(); Rz=Lz.buffer(6); T['gevelwit']=[]      # drukwerk: letters met dunne groene rand
    def bedruk(dr,k_):                                                                                                    # letters liggen in het doek zelf, zonder dikte
        q=np.array(dr,float); t_=Polygon(q[:,[0,2]])
        if not t_.intersects(Rz): T[k_].append(dr); return
        A_=np.linalg.solve(np.c_[q[:,0],q[:,2],np.ones(3)],q[:,1]); s=np.sign(np.cross(q[1]-q[0],q[2]-q[0])[1])
        for g_,k in((t_.difference(Rz),k_),(t_.intersection(Rz.difference(Lz)),'luifgroen'),(t_.intersection(Lz),'gevelwit')):
            for h in getattr(g_,'geoms',[g_]):
                if h.geom_type!='Polygon' or h.area<.05: continue
                for e in shapely.constrained_delaunay_triangles(h).geoms:
                    c=np.array(e.exterior.coords)[:3]; w=np.c_[c[:,0],c@A_[:2]+A_[2],c[:,1]]; T[k].append(tuple(map(tuple,w if np.sign(np.cross(w[1]-w[0],w[2]-w[0])[1])==s else w[::-1])))
    for i in range(n):
        a_,b_=x0+i*b,x0+(i+1)*b
        for (y0,z0),(y1,z1) in zip(pr,pr[1:]): q=[(a_,y0,z0),(a_,y1,z1),(b_,y1,z1),(b_,y0,z0)]; T[kl(i)]+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])]
        m=8                                                                                                               # volant met geschulpte onderrand
        for k_ in range(m):
            u0,u1=a_+b*k_/m,a_+b*(k_+1)/m; f=lambda u:zo-205-46*abs(math.sin(math.pi*(u-x0)/(2*b))); g=lambda u:-d-6-7*math.sin((u-x0)/47.); 
            for dr in(((u0,-d,zo),(u0,g(u0),f(u0)),(u1,g(u1),f(u1))),((u0,-d,zo),(u1,g(u1),f(u1)),(u1,-d,zo))): bedruk(dr,kl(i))
    for x in(x0,x1):                                                                                                      # zijkanten: stroken evenwijdig aan de rand
        m=round(d/88); rr=np.linspace(1,0,m+1)
        for i,(r0,r1) in enumerate(zip(rr,rr[1:])):
            for t0,t1 in zip(an[::3],an[3::3]): q=[(x,-d*r*math.cos(t),zo+hh*r*math.sin(t)) for r,t in((r0,t0),(r0,t1),(r1,t1),(r1,t0))]; T[kl(i)]+=[(q[0],q[1],q[2])]+([(q[0],q[2],q[3])] if r1>0 else [])
        y=np.linspace(-d,0,11)
        for i,(y0,y1) in enumerate(zip(y,y[1:])): f=lambda y_:zo-205-46*abs(math.sin(math.pi*(y_+d)/(2*d/10))); q=[(x,y0,zo),(x,y0,f(y0)),(x,y1,f(y1)),(x,y1,zo)]; mid=(x,(y0+y1)/2,zo-251); T[kl(i)]+=[(q[0],q[1],mid),(q[0],mid,q[3]),(q[3],mid,q[2])]
    for k_,t in T.items():
        if t: F.m({'luifgroen':'doek groen','luifwit':'doek creme','gevelwit':'doek - opdruk'}[k_],k_,t)
    for t in np.linspace(0,math.pi/2,5)[:-1]:
        r=1.004; p,q=(-d*r*math.cos(t),zo+hh*r*math.sin(t)),None; F('baleinen','luifgroen',buis((x0-6,p[0],p[1]),(x1+6,p[0],p[1]),9),*[buis((x+s*5,p[0],p[1]),(x+s*5,-5,zo),6) for x,s in((x0,-1),(x1,1))])
    F('kast','zwart',box(x0-60-kast[0],x1+60+kast[1],-150,0,zt+10,zt+150),box(x0-60-kast[0],x1+60+kast[1],-175,0,zt+150,zt+172)); F('zijlatten','zwart',box(x0-42,x0-8,-60,0,zo-120,zt+10),box(x1+8,x1+42,-60,0,zo-120,zt+10))
    F.klaar()
luifel('deur',MF,330,1560,tekst_='Café Krijnen'); luifel('raam links',MF,2010,4610,tekst_='Café Krijnen'); luifel('raam rechts',MF,5350,8450,tekst_='Café Krijnen'); luifel('zijgevel',MS,-5330,-1820,tekst_='Café Krijnen',d=950)
# ---- rond uithangbord haaks op de gevel [F: midden u 1,41, 0,72 m voor de gevel, z 3,26, straal 0,33]; neutraal groen, zonder het biermerk
B=Vak(MF*App.Matrix(0,-1,0,1480, 1,0,0,-750, 0,0,1,3230, 0,0,0,1),G1,'Uithangbord - '); ci=lambda r:shapely.Point(0,0).buffer(r,quad_segs=32)
B('kast','zwart',pp(ci(330).difference(ci(296)),-85,85)); B('ring','luifwit',pp(ci(296).difference(ci(268)),-74,74)); B('vlak','luifgroen',pp(ci(268),-72,72)); Lt=uu([letters('Café',0,62,120),letters('Krijnen',0,-72,112,breed=.86)]); B('naam','luifwit',pp(Lt,-73,-72),_tr(pp(Lt,-73,-72),App.Matrix(-1,0,0,0, 0,-1,0,0, 0,0,1,0, 0,0,0,1))); B('arm','ijzer',box(300,750,-14,14,-20,20),box(728,748,-60,60,-160,160),buis((330,0,60),(740,0,150),9)); B.klaar()
S1.klaar(); Z1.klaar(); ZP.klaar(); A4.klaar(); D3.klaar()
# ================================================================ 8. terras en straatmeubilair [foto's, plaats ongeveer]; vat, krijtbord, bloembakken, tafels en stoelen
def erfz():
    g=ndimage.gaussian_filter(lok.vol(lok.T)-lok.N,3.); return lambda X,Y:ndimage.map_coordinates(g,[(lok.h-lok.O[1]-np.asarray(Y))*2-.5,(np.asarray(X)+lok.O[0]-lok.a)*2-.5],order=1,mode='nearest')
GZ=erfz(); T8=Vak(App.Matrix(),G8,''); pt=lambda u,v,uit:(C+(U*u if u else 0)+(W*v if v else 0)+(nS if v else nF)*uit); gz=lambda p:float(GZ([p[0]],[p[1]])[0])*1000-30
def rev(p,pr,n=40): a=np.linspace(0,2*math.pi,n+1); q=np.array([[(p[0]+r*math.cos(t),p[1]+r*math.sin(t),p[2]+z) for t in a] for r,z in pr]); a_,b_,c_,d_=q[:-1,:-1],q[:-1,1:],q[1:,1:],q[1:,:-1]; return np.concatenate([np.stack([a_,b_,c_],2).reshape(-1,3,3),np.stack([a_,c_,d_],2).reshape(-1,3,3)])
def vat(p,h=950,r0=288,r1=350,zaad=1,draai=0.):
    """eiken wijnvat van 225 liter: ongelijke duigen met afgeschuinde kop, verdiept deksel van planken, dunne hoepels met klinknagels, spongat"""
    x,y=p*1000; z=gz(p); R=np.random.default_rng(zaad); f=lambda t:r0+(r1-r0)*(1-abs(2*t-1)**2.15); O_=np.array([x,y,z]); br=R.uniform(.62,1.3,27); hk=np.r_[0,np.cumsum(br/br.sum()*2*math.pi)]+draai; tt=np.r_[0,.012,np.linspace(.05,.95,17),.988,1]
    vl=lambda q:(lambda a_,b_,c_,d_:np.concatenate([np.stack([a_,b_,c_],2).reshape(-1,3,3),np.stack([a_,c_,d_],2).reshape(-1,3,3)]))(q[:-1,:-1],q[:-1,1:],q[1:,1:],q[1:,:-1])
    for a0,a1 in zip(hk,hk[1:]):
        dr=R.normal(0,1.1); s=np.array([0,.03,.12,.5,.88,.97,1.]); zak=np.array([-5,-1.6,0,.5,0,-1.6,-5]); kop=R.uniform(-3,3); g=.6/r1; hoek=a0+g+(a1-a0-2*g)*s
        q=np.array([[((f(t)+dr+k-(7 if t in(0,1) else 0))*math.cos(a),(f(t)+dr+k-(7 if t in(0,1) else 0))*math.sin(a),h*t+(kop if t>.5 else 0)*(t>.97)) for a,k in zip(hoek,zak)] for t in tt])
        bin_=lambda t,r:np.array([[(rr*math.cos(a),rr*math.sin(a),t_*h) for a in hoek] for rr,t_ in((f(t)-7,t),(f(t)-27,t),(r,.93 if t else .07))]); k='vat%d'%R.integers(0,4)
        T8.m('Wijnvat - duigen '+k[-1],k,np.concatenate([vl(q),vl(bin_(1,f(1)-24)),vl(bin_(0,f(0)-24))[:,::-1]])+O_)
    rd=f(.95)-20; zd=h-46; gr=np.r_[-rd,np.sort(R.uniform(-.05,.05,6)*rd+np.linspace(-.68,.68,6)*rd),rd]; ci=shapely.Point(0,0).buffer(rd,quad_segs=24)                    # deksel: zeven planken
    for n_,(u0,u1) in enumerate(zip(gr,gr[1:])):
        P=ci.intersection(sbox(u0+.7,-rd,u1-.7,rd)); s=Part.Face(Part.makePolygon([V(a,b,0) for a,b in P.exterior.coords])).extrude(V(0,0,22+R.uniform(-.8,.8))); T8('Wijnvat - deksel %d'%(n_%4),'vat%d'%(n_%4),_tr(s,rm(draai+.4,p)*schuif(0,0,z+zd-22)))
    for n_,(t,b) in enumerate(((.004,38),(.118,34),(.292,34),(.672,34),(.846,34),(.956,38))):                                    # hoepels volgen de buik, 2 mm dik
        t1=t+b/h; T8.m('Wijnvat - hoepels','vatband',rev((x,y,z),[(f(t)-3,h*t),(f(t)+2.6,h*t),(f((t+t1)/2)+3,h*(t+t1)/2),(f(t1)+2.6,h*t1),(f(t1)-3,h*t1)],72)); an_=draai+n_*1.9+.3
        a_=np.linspace(an_,an_+.2,7); q=np.array([[((f(t_)+4.6)*math.cos(a),(f(t_)+4.6)*math.sin(a),h*t_) for a in a_] for t_ in(t,t1)]); T8.m('Wijnvat - hoepels','vatband',vl(q)+O_)                                     # overlap met twee klinknagels
        for d_ in(.055,.145): r=f((t+t1)/2)+4.6; T8('Wijnvat - klinknagels','vatband',Part.makeSphere(5,V(x+(r-1.5)*math.cos(an_+d_),y+(r-1.5)*math.sin(an_+d_),z+h*(t+t1)/2)))
    a=draai+2.2; c_=V(math.cos(a),math.sin(a),0); T8('Wijnvat - spon','vat3',Part.makeCylinder(25,16,V(x,y,z+h*.5)+c_*(r1-7),c_)); T8('Wijnvat - sponrand','nacht',Part.makeCylinder(30,8,V(x,y,z+h*.5)+c_*(r1-6),c_))
vat(pt(1.75,0,1.55),zaad=3,draai=2.6); vat(pt(0,1.95,.62),zaad=8,draai=.7)
q=pt(.35,0,1.15); K8=Vak(rm(aF+.5,q)*schuif(0,0,gz(q)),G8,'Krijtbord - ')
for s in(-1,1): K8('bord' ,'groenhout',_tr(pp(ring(sbox(-300,60,300,1080),42).union(ci(250).intersection(sbox(-250,0,250,400)).buffer(0).difference(ci(210)) if False else ring(sbox(-300,60,300,1080),42)),-14,14),App.Placement(V(0,s*150,0),App.Rotation(V(1,0,0),s*8)).toMatrix())); K8('schrijfvlak','zwart',_tr(pp(sbox(-262,98,262,1042),-6,6),App.Placement(V(0,s*150,0),App.Rotation(V(1,0,0),s*8)).toMatrix()))
K8('krijttekst','luifwit',_tr(pp(uu([letters('Café Krijnen',0,930,70,breed=.8),letters('Terras open',0,780,60,'DejaVu Sans',.8)]+[sbox(-190,600-i*90,-190+[330,260,380,300][i],606-i*90) for i in range(4)]),-7,-6),App.Placement(V(0,-150,0),App.Rotation(V(1,0,0),-8)).toMatrix())); K8.klaar()
NR={}
def nr(k): NR[k]=NR.get(k,0)+1; return '%s %d - '%(k,NR[k])
def stoel(p,a):
    F=Vak(rm(a,p)*schuif(0,0,gz(p)),G8,nr('Terrasstoel')); F('frame','ijzer',*[buis((x,y,0),(x*.94,y*.94,440 if y<0 else 830),13) for x in(-215,215) for y in(-205,205)],buis((-205,-190,640),(-205,195,650),13),buis((205,-190,640),(205,195,650),13),*[buis((x,-198,430),(x,-190,640),12) for x in(-208,208)]); F('zitting','riet',box(-215,215,-210,205,425,455)); n=9
    F('rug','riet',*[box(-205,205,192+4*(i%2),206+4*(i%2),500+i*36,530+i*36) for i in range(n)],buis((-205,199,835),(205,199,835),17)); F.klaar()
def tafel(p,a):
    F=Vak(rm(a,p)*schuif(0,0,gz(p)),G8,nr('Terrastafel')); F('blad','hout',box(-350,350,-350,350,715,745)); F('rand','ijzer',pp(sbox(0,0,1,1),0,1) if False else box(-355,355,-355,-350,705,748),box(-355,355,350,355,705,748),box(-355,-350,-350,350,705,748),box(350,355,-350,350,705,748)); F('voet','ijzer',Part.makeCylinder(28,700,V(0,0,15)),box(-250,250,-30,30,0,28),box(-30,30,-250,250,0,28),Part.makeCylinder(10,14,V(0,0,745))); F.klaar()
for v,uit,a in((2.9,1.75,.1),(5.0,1.8,-.12),(3.6,3.7,.25),(6.0,3.75,-.1)):
    c_=pt(0,v,uit); tafel(c_,aS+a)
    for k_ in range(4 if uit>3 else 3): h_=aS+a+k_*math.pi/2+[.08,-.12,.1,-.05][k_]+math.pi; stoel(c_+np.array([-math.sin(h_),math.cos(h_)])*.72,h_)
def bak(p,a,b=900,zaad=1):
    z=gz(p); F=Vak(rm(a,p)*schuif(0,0,z),G8,nr('Bloembak')); F('bak','riet',box(-b/2,b/2,-170,170,430,720),*[box(-b/2-8,b/2+8,-178,178,440+i*46,462+i*46) for i in range(6)]); F('poten','ijzer',*[box(x-16,x+16,y-16,y+16,0,440) for x in(-b/2+20,b/2-20) for y in(-150,150)],*[box(-b/2,b/2,y-10,y+10,120,140) for y in(-150,150)]); F('aarde','aarde',box(-b/2+20,b/2-20,-150,150,700,725)); R=np.random.default_rng(zaad); t=[]
    for i in range(620):
        o=np.array([R.uniform(-b/2,b/2),R.normal(0,95),720+abs(R.normal(0,85))]); d=R.normal(size=3)*[1,1,.6]; d/=np.linalg.norm(d); e=np.cross(d,R.normal(size=3)); e/=np.linalg.norm(e); L=R.uniform(45,95); t+=[(o,o+d*L*.5+e*L*.28,o+d*L),(o,o+d*L,o+d*L*.5-e*L*.28)]
    F.m('blad','blad',np.array(t)); t=[]
    for i in range(46):
        o=np.array([R.uniform(-b/2,b/2),R.normal(0,120),800+abs(R.normal(0,70))]); 
        for k_ in range(5): u=2*math.pi*k_/5; p1=o+[26*math.cos(u),26*math.sin(u),14]; p2=o+[26*math.cos(u+.9),26*math.sin(u+.9),14]; t.append((o,p1,p2))
    F.m('bloemen','deurroodl',np.array(t)); F.klaar()
bak(pt(0,1.25,3.1),aS,1100,1); bak(pt(0,7.2,2.6),aS+1.5,1000,2); bak(pt(0,4.8,5.3),aS,1200,3)
def parasol(p):
    x,y=p*1000; z=gz(p); T8('Parasol - mast','kozijnwit',Part.makeCylinder(24,2650,V(x,y,z))); T8('Parasol - voet','hardsteen',box(x-300,x+300,y-300,y+300,z,z+70)); T8.m('Parasol - doek','paal',rev((x,y,z),[(30,2560),(95,2380),(120,2000),(110,1600),(135,1250),(90,1170)],16)); T8('Parasol - band','band',Part.makeCylinder(122,30,V(x,y,z+1650)))
parasol(pt(0,4.35,2.85))
for p in(pt(-.55,0,1.45),pt(0,1.2,2.2)):
    x,y=p*1000; z=gz(p); T8('Paaltjes','gevelwit',Part.makeCylinder(62,780,V(x,y,z-50)),Part.makeCone(62,40,70,V(x,y,z+800))); T8('Paaltjes - ring','ijzer',Part.makeCylinder(56,30,V(x,y,z+735)),Part.makeCylinder(64,14,V(x,y,z+690)))
T8.klaar()
# ================================================================ 9. straat: maaiveld uit de laserhoogte [L]; stoep langs de Dubbelstraat, klinkers op het terras
def grond(r,st):
    """net evenwijdig aan de straatgevel, zodat de grens tussen rijweg en terras recht loopt"""
    xs=np.arange(-r,r+.001,st); u,v=np.meshgrid(xs,xs); X,Y=C[0]+U[0]*u-nF[0]*v,C[1]+U[1]*u-nF[1]*v; Z=GZ(X,Y)-.03; w=np.clip((r-np.maximum(abs(u),abs(v)))/5,0,1); Z=Z*w-.65*(1-w); q=np.stack([X,Y,Z],-1)*1000; a,b,c,d=q[:-1,:-1],q[:-1,1:],q[1:,1:],q[1:,:-1]; return np.stack([np.stack([a,b,c],2),np.stack([a,c,d],2)],2),-(v[:-1,:-1]+v[1:,1:])/2
t,dF=grond(34.,.25); weg=dF>1.75; mesh('Bestrating - rijweg Dubbelstraat',t[weg].reshape(-1,3,3),G9,'keien'); mesh('Bestrating - terras en Klein Weike',t[~weg].reshape(-1,3,3),G9,'klinker')
S9=Vak(MF,G9,'Stoep - '); zs=lambda u,d:gz(C+U*u+nF*d)+30
for i in range(0,19):
    for k_ in range(6): u0,d0=i*.5-.0,k_*.3+.02; z=zs(u0+.25,d0+.15); S9('tegels','trottoir',box(u0*1000+3,u0*1000+497,-d0*1000-297,-d0*1000-3,z-60,z+14))
for i in range(-1,10): z=zs(i+.5,1.9); S9('band','hardsteen',box(i*1000+3,i*1000+997,-1980,-1830,z-150,z+16))
S9.klaar()
# ================================================================ bekleding wegschrijven
for (g,kl),l in sorted(BUF.items()): t=np.concatenate([x for x in l if len(x)] or [np.zeros((0,3,3))]); mesh('%s - %s'%(g.split(' ',1)[1].replace('/',' '),kl),t,g,kl)
print('driehoeken',sum(len(t) for t in MES.values())); opslaan()
