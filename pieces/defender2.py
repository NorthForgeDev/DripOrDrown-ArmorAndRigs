"""FORT Defender-2 body armor. Coordinates as if each texture were 1024 px, numbers from parts.py defender2; B, P, L turn pixels of the 1900 px map into them. The two small blue maker's labels stay the game's own."""
k=1024/1900; B=lambda *v:tuple(q*k for q in v); P=lambda *p:[(x*k,y*k) for x,y in p]; L=lambda w,*p:(w*k,P(*p))
C=dict(angle=205,
 untouched=[],
 textures={
  'item_equipment_armor_def2_d':dict(fabric_width=5,
   ids=dict(fabric=[2,3,4,5,7,8,9,13],pad=[0,1,6,11,12,14,15,17,18],web=[10,16,19]),
   draw=[("web",[L(46,(385,897),(262,990),(190,1110),(150,1200)),L(46,(505,897),(640,1000),(705,1110),(765,1200))],[7]),
    ("web",[L(50,(1552,722),(1830,445)),L(50,(1552,888),(1810,1150))],[8]),
    ("web",[B(943,750,1043,850)],[3]),("keep",[B(1044,492,1089,544),B(1184,777,1228,831),L(15,(1625,425),(1642,522)),L(15,(1642,1080),(1625,1187))],[3])]),
 })
