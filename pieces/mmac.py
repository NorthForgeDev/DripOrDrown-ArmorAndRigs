# TAKEN BY SESSION F since 04:10. Sessions A and B: skip this piece, it is no longer yours.
"""Eagle Industries MMAC plate carrier (Ranger Green). Panel numbers from parts.py mmac; shapes measured on the 1900 px map, brought to 1024 by S / P / L. MOLLE rows are printed (plain webbing would cover most of it), loop fields are webbing; polymer pouches and light buckles get the plastic color; cords on the pistol pouch too."""
S=lambda *b:tuple(round(v*1024/1900) for v in b)
P=lambda *p:[S(*q) for q in p]
L=lambda w,*p:(w,P(*p))
LV=dict(fabric=dict(level=.95),web=dict(level=.95))
C=dict(angle=205,untouched=['tourniquet_d','magazine_d','Patch_d'],
 textures={
  'rig_mmac_d':dict(base="web",shade=LV,
   ids=dict(fabric=[2,3,5,6,7,9,10,20,23],pad=[0,1,4,8,12],hard=[53,56,57,59,65,66,76,85,88,89,99,111,114,125,134,135,143,156,161],keep=[13,17,30,35,47,51]),
   draw=[("web",[S(305,938,922,1007)],[10]),("web",[S(1497,1670,1790,1826)],[9])]),
  'Pouch_POLYMER_TACO_d':dict(base="hard"),
  'SVD_molle_open_d':dict(base="web",shade=LV,ids=dict(fabric=[0,1,5]),
   draw=[("web",[P((325,120),(1390,122),(1390,391),(315,384)),P((315,615),(850,596),(1397,624),(1383,889),(850,855),(322,879))],[0]),("keep",[(30,S(831,1160))],[0]),("web",[(19,S(831,1160))],[0])]),
  'Pouch SPEED RELOAD - PISTOL_mmac_d':dict(base="web",shade=LV,ids=dict(fabric=[0,2],hard=[9,14,15,16,17,18,19],keep=[7]),
   draw=[("hard",[L(21,(15,1015),(100,990),(250,945),(380,935),(460,968)),L(13,(455,966),(795,966)),L(21,(790,962),(880,940),(1000,955),(1160,990),(1240,1015)),
     L(21,(15,1110),(100,1150),(250,1225),(380,1276),(450,1265)),L(13,(445,1263),(805,1263)),L(21,(800,1275),(900,1278),(1000,1225),(1160,1150),(1240,1105)),
     L(21,(15,1430),(100,1450),(250,1505),(380,1548),(455,1565)),L(13,(445,1567),(805,1567)),L(21,(800,1570),(840,1550),(930,1485),(1030,1450),(1160,1440),(1240,1433)),
     L(21,(15,1712),(200,1738),(380,1750),(455,1718)),L(13,(445,1725),(805,1725)),L(21,(800,1718),(850,1745),(950,1747),(1100,1725),(1240,1710)),L(21,(72,915),(72,1560)),L(21,(1188,910),(1188,1560))],[0])]),
 })
