"""IOTV Gen4 body armor (Full Protection Kit, MultiCam). Coordinates as if each texture were 1024 px, numbers from parts.py iotv_full; B, P turn pixels of the 1900 px map into them.
The molle rows are printed like the original; velcro, handle, tabs, drag straps and the side bindings of the flaps are plain there too.
iotv_assault and iotv_mobility take this with "like": so no panel numbers in "draw" (they are not translated)."""
k=1024/1900; B=lambda *v:tuple(q*k for q in v); P=lambda *p:[(x*k,y*k) for x,y in p]
C=dict(angle=205,
 untouched=[],
 textures={
  'item_equipment_armor_iotv_d':dict(fabric_width=5,
   old_camo=dict(soft=24,on=("fabric","web")),
   ids=dict(fabric=[2,3,4,5,8,9,12,13,14,16,18,25,26,31],pad=[0,1,6,7,10,11,15,17,23],web=[19,20,21,22,24,27,29,32,33],hard=[28,30,34,35,36,37]),
   draw=[("web",[P((225,1028),(555,1028),(650,1120),(125,1120)),
      P((60,1480),(100,1480),(105,1600),(97,1760),(130,1872),(95,1872),(62,1750)),P((678,1480),(710,1480),(712,1760),(680,1872),(645,1872),(680,1750))]),
    ("web",[B(1068,953,1170,1062),B(1094,1094,1143,1137),B(838,1260,870,1640),B(1365,1260,1400,1640),B(1087,1642,1155,1760)]),
    ("web",[B(88,505,705,592),B(290,762,477,922)]),
    ("web",[P((820,385),(870,385),(870,455),(1330,455),(1330,385),(1380,385),(1380,470),(820,470))]),
    ("web",[B(1518,342,1590,508)]),
    ("web",[B(700,140,775,200),B(700,420,782,458),B(1105,195,1135,265),B(1355,185,1390,265)]),
    ("hard",[B(955,200,1060,300),B(1450,870,1528,980)]),
    ("fabric",[P((1345,530),(1423,515),(1423,638),(1312,640))])]),
 })
