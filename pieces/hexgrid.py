"""5.11 Tactical Hexgrid plate carrier. Coordinates as if each texture were 1024 px, numbers from parts.py hexgrid; P turns pixels of the 1900 px map into them.
Front and back: the laser cut cloth and the layer behind the hexagons are both printed; the hexagons stay visible by their shadows."""
k=1024/1900; B=lambda *v:tuple(q*k for q in v); P=lambda *p:[(x*k,y*k) for x,y in p]
C=dict(angle=205,
 untouched=[],
 textures={
  'armor_custom_hexgrid_d':dict(fabric_width=5,
   shade=dict(fabric=dict(even=.15)),
   ids=dict(fabric=[0,1,4,8,10,11,13,15,16],web=[6,7,9,12,14,17,19,21,22,23,24,31,32,35,36,37,38,39,48,50,51,58],pad=[2,3,5,27],hard=[18,20,25,26,28,29,30,33,34,40,41,42,43,44,45,46,47,49,52,53,54,55,56,57]),
   draw=[("web",[P((75,1440),(135,1395),(440,1690),(375,1750)),P((325,1395),(385,1440),(100,1740),(40,1690)),B(30,1485,455,1532)],[2]),
    ("web",[P((500,1520),(550,1470),(855,1770),(795,1812)),P((835,1470),(895,1530),(605,1822),(545,1780)),B(480,1692,895,1740)],[3])]),
 })
