"""NFM THOR Integrated Carrier body armor. Coordinates as if each texture were 1024 px, numbers from parts.py thor; B, P turn pixels of the 1900 px map into them."""
k=1024/1900; B=lambda *v:tuple(q*k for q in v); P=lambda *p:[(x*k,y*k) for x,y in p]
C=dict(angle=205,
 untouched=[],
 textures={
  'Armor_THOR_INTEGRATED_CARRIER_d':dict(fabric_width=5,
   ids=dict(fabric=[1,2,5,6,8,10,13,19,20,21,22,24,26],plain=[9,11],pad=[0,3,4,7,14,15,16,23],web=[12,17,18,25,27,32,33,39,40,41],hard=[28,29,30,31,35,42,48,49,59,60,71,72,79,80]),
   draw=[("web",[P((147,1198),(688,1198),(714,1336),(113,1336))],[2]),("web",[P((524,490),(657,468),(657,1074),(524,1040))],[1]),
    ("web",[B(1187,818,1293,990),B(1343,1028,1524,1163)],[8]),("web",[B(866,1188,992,1255)],[9])]),
 })
