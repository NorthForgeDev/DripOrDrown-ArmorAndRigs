"""FORT Redut-T5 body armor (M81 original): the Redut-M with shoulder and thigh pads, same places in the texture, other panel numbers. Coordinates as if each texture were 1024 px, numbers from parts.py redut_t5."""
import redut_m
k=redut_m.k; B=redut_m.B; P=redut_m.P; NEW={0:0,1:1,3:5,6:9,8:12,15:20}
DRAW=[(c,s,[NEW[i] for i in on]) for c,s,on in redut_m.C["textures"]["armor_Redut_M_dif"]["draw"]]
C=dict(angle=205,
 untouched=[],
 textures={
  'armor_Redut_T5_dif':dict(soft=True,fabric_width=5,
   old_camo=dict(edges=True,colors=[(112,97,56),(73,85,57),(74,52,43),(35,36,42)],on=("fabric",)),
   ids=dict(fabric=[0,1,3,4,5,9,12,13,16,17,18,19,20,21,26,28],pad=[2,6,7,8,10,11,15,22,23,30,31],web=[14,24,25,27,29]+list(range(32,46))+[48],hard=[46,47]+list(range(49,76))),
   draw=DRAW+[("web",[P((365,1633),(470,1633),(530,1690),(530,1795),(365,1795))],[0]),
    ("fabric",[B(22,1763,75,1894),B(213,1763,265,1894),B(936,1763,987,1894),B(1127,1763,1180,1894)],[0]),("fabric",[B(1055,1209,1107,1341),B(1302,1209,1351,1341),B(1547,1207,1600,1339)],[1]),
    ("web",[B(1092,371,1188,431)],[3]),("web",[B(1340,337,1598,410)],[4])]),
 })
