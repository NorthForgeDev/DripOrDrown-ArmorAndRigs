"""Tasmanian Tiger SK plate carrier (MultiCam Black). Coordinates as if each texture were 1024 px, numbers from parts.py tt_sk. The laser-cut laminate (plain gray in the game) is printed like the cloth under it, but the split shoulder straps are one plain color; loop fields, webbing rows and side straps are printed like in the original; the small loop squares stay plain."""
K=1024/950
def M(c,*p): a=[(x*K,y*K) for x,y in p]; return [a,[(2*c*K-x,y) for x,y in a]]          # a shape and its mirror image, numbers from the 950 px map
LV=dict(fabric=dict(level=.95),web=dict(level=.95))
OLD=dict(soft=40,dark=.25,on=("fabric","web"))
C=dict(angle=205,untouched=['magazine_d'],
 textures={
  'item_equipment_rig_TT_plate_carrier_d':dict(base="web",shade=LV,old_camo=dict(soft=24,dark=.25,on=("fabric","web")),
   ids=dict(fabric=[0,1,4,5,6,8,10,11],web=[7,9,12,13,14],pad=[2,3]),
   draw=[("web",M(237,(-5,284),(12,282),(40,338),(104,303),(150,392),(152,428),(172,452),(186,462),(60,492),(30,470)),[1]),("fabric",M(237,(80,352),(90,346),(108,384),(131,456),(124,467),(108,463)),[1]),
    ("web",M(710,(480,296),(497,295),(508,337),(568,322),(624,435),(632,456),(645,466),(520,492),(505,470)),[0]),("fabric",M(710,(543,344),(552,340),(581,424),(577,434),(562,433)),[0])]),
  'Pouch_MP5_bungee_cover_single_d':dict(base="web",shade=LV,old_camo=OLD,ids=dict(fabric=[0,2,3,4,5,12,13],keep=[16]),
   draw=[("web",[(168,690,324,812)],[0]),("web",[(64,10,114,52)],[2]),("keep",[(23,(570,936))],[1]),("keep",[(512,0,620,25),(512,164,620,190)],[15]),("keep",[(620,0,640,190),(620,0,720,22),(620,166,720,190)],[14])]),
  'Pouch_MP5_bungee_cover_double_d':dict(base="web",shade=LV,old_camo=OLD,ids=dict(fabric=[0,2,3,4,5,6,7,8,9],keep=[28,29,31,32]),
   draw=[("web",[(128,758,256,862)],[0]),("web",[(66,172,140,213)],[2]),("web",[(262,20,338,73)],[5]),("web",[(675,150,846,280)],[6]),("keep",[(16,(188,943)),(16,(540,943))],[0]),("keep",[(18,(785,957))],[1])]),
 })
