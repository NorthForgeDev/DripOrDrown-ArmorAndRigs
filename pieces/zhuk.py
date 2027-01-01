"""BNTI Zhuk body armor (EMR). Coordinates as if each texture were 1024 px, numbers from parts.py zhuk; B turns pixels of the 1900 px map into them."""
k=1024/1900; B=lambda *v:tuple(q*k for q in v)
C=dict(angle=205,
 untouched=[],
 textures={
  'item_equipment_armor_zhuk6a_diff':dict(fabric_width=5,
   old_camo=dict(colors=[(96,121,44),(56,66,46),(70,65,42),(40,42,50)],on=("fabric",)),
   ids=dict(fabric=[1,3,4,5,6,7,10,14,15,16,17],pad=[0,2,8,9],web=[11,12,13,18,19,20,21,22,23]),
   draw=[("web",[B(0,473,597,572),B(133,423,182,603),B(545,423,597,603)],[4]),("web",[B(0,785,592,870),B(133,738,187,895),B(545,738,592,895)],[5]),
    ("web",[B(0,1722,915,1820),B(438,1673,500,1850)],[1]),("web",[B(375,252,435,282),B(675,245,748,282)],[6]),("web",[B(1255,1712,1297,1757),B(1518,1715,1562,1757)],[3]),
    ("hard",[B(840,690,1060,818)],[11]),("web",[B(865,703,900,806),B(1019,700,1066,808)],[11]),("hard",[B(845,622,1060,649)],[21]),("hard",[B(785,842,995,876)],[20])]),
 })
