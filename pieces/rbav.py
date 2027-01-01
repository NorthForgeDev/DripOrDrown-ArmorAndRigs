# TAKEN BY SESSION F since 04:10. Sessions A and B: skip this piece, it is no longer yours.
"""ECLiPSE RBAV-AF plate carrier (Ranger Green). Panel numbers from parts.py rbav; shapes measured on the 1900 px map, brought to 1024 by S / P / L / D.
MOLLE rows are printed: they cover more than half of front and back. Five pouches are the Strandhogg's, one is the MMAC's."""
S=lambda *b:tuple(round(v*1024/1900) for v in b)
P=lambda *p:[S(*q) for q in p]
L=lambda w,*p:(w,P(*p))
D=lambda r,x,y:(r,S(x,y))
C=dict(angle=25,untouched=['tourniquet_d','magazine_d'],
 textures={
  'item_equipment_rig_bae_rbav_af_d':dict(base="fabric",ids=dict(fabric=[0,1,7,8,10],pad=[2,3,4,5,6],web=[9,11,12]),
   draw=[("pad",[L(32,(728,325),(790,400),(828,460),(836,510),(828,570),(790,630),(728,705))],[1]),("pad",[L(26,(650,912),(740,945),(860,960),(980,945),(1080,912))],[0]),
    ("web",[S(1010,385,1072,628)],[1]),("web",[S(755,1005,967,1091)],[0])]),
  'Pouch_PRS3_molle_d':dict(like=("strandhogg","Pouch_PRS3_molle_strandhogg_d"),by_color=[("fabric",(88,89,79)),("web",(88,77,62))]),
  'pistol_taco_d':dict(like=("strandhogg","pistol_taco_d")),
  'Pouch_PRG2_molle_d':dict(like=("strandhogg","Pouch_PRG2_molle_strandhogg_d"),by_color=[("fabric",(87,88,79)),("web",(97,87,72))],by_color_median=21),
  'BFG_Trauma_Kit_d':dict(by_color_median=21,like=("strandhogg","BFG_Trauma_Kit_d"),by_color=[("fabric",(92,93,85)),("web",(111,103,90)),("keep",(132,60,49))]),
  'Pouch_The_Dangler_d':dict(like=("strandhogg","Pouch_The_Dangler_d"),by_color=[("fabric",(95,98,87)),("web",(90,80,62))]),
  'Pouch SPEED RELOAD - PISTOL_d':dict(like=("mmac","Pouch SPEED RELOAD - PISTOL_mmac_d")),
  'Pouch_5_shells_molle_stick_d':dict(base="web",ids=dict(fabric=[0,1,4,17],pad=[5,6,7,8,9])),
  'Esstac_M4_KYWI_Single_Mag_Pouch_d':dict(base="web",ids=dict(fabric=[0,4],pad=[2,5],hard=[3]),draw=[("hard",[S(122,15,430,266)],[2]),("hard",[S(978,95,1708,362)],[4])]),
  'Pouch_VSS_2_MOLLE_d':dict(base="web",ids=dict(fabric=[0,1,2],pad=[3,8,14],hard=[12,13,16,27,28,29]),
   draw=[("web",[P((420,5),(548,5),(445,585),(345,585)),P((1665,5),(1775,5),(1852,577),(1752,560)),P((740,935),(1000,965),(1008,1072),(740,1048)),P((1215,985),(1488,935),(1490,1048),(1208,1086)),S(1003,770,1060,1290),S(1003,765,1210,820)],[0]),
    ("web",[S(868,1640,1036,1746)],[1]),("keep",[D(30,353,834)],[2]),("keep",[D(13,1595,965)],[4])]),
 })
