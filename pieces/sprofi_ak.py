"""Stich Profi Chest Rig MK2 (Assault, A-TACS FG, straps and molle rows printed too). Shapes measured on the 1900 px maps, brought to 1024 by S / D / L. PRS3, shotgun and RDG pouch take their stencil from the Ospreys."""
k=1024/1900; S=lambda *b:tuple(v*k for v in b); P=lambda *p:[(x*k,y*k) for x,y in p]; L=lambda w,*p:(w*k,P(*p)); D=lambda r,x,y:(r*k,(x*k,y*k))
AT=dict(soft=26,on=("fabric",))
C=dict(angle=205,
 untouched=['magazine_d'],
 textures={
  'BFG_Trauma_Kit_d':dict(base="web",old_camo=AT,ids=dict(fabric=[0,1]),
   draw=[("web",[P((98,620),(465,600),(465,780),(105,798)),P((1455,600),(1800,640),(1795,812),(1450,785))],[0]),("hard",[S(1708,1305,1818,1538)],[0]),
    ("keep",[S(910,393,1005,517),S(815,495,938,592),S(982,490,1104,592),S(913,568,1010,688)],[1])]),
  'Pouch_HSGI_Pistol_TACO_Single_d':dict(base="hard",ids=dict(fabric=[0,1,2,3,7,11,13,18,20,22,23,40],web=[10,12,15,17,19,21,24,25,31]),
   draw=[("keep",[D(54,890,420)],[2]),("keep",[D(57,291,1890)],[3])]),
  'Pouch_PRS3_molle_d':dict(like=("osprey_assault","Pouch_PRS3_molle_d"),old_camo=AT),
  'Pouch_Wartech_d':dict(base="web",old_camo=AT,ids=dict(fabric=[0,1,20,21],pad=[3,6,7,15,23],hard=[40,41,43,24,25,48,49]),
   draw=[("keep",[D(37,1735,1833)],[5])]),
  'VTAC_Shotgun_Ammo_Pouch_d':dict(like=("osprey_protection","VTAC_Shotgun_Ammo_Pouch_d"),old_camo=AT),
  'pouch_5_shells_molle_stick_D':dict(base="web",ids=dict(fabric=[0,1,4])),
  'pouch_AK_3_platform_d':dict(base="web",old_camo=AT,ids=dict(fabric=[0,1,2,7,8,15,16,17,27,28,29,30,31],pad=[3,4,5],hard=[6,9,14,47,50,51,57,58,73,75]),
   draw=[("web",[S(78,550,318,1095)],[2]),("web",[S(428,75,690,568)],[1]),("web",[S(797,588,1043,1112)],[0]),("hard",[S(0,1318,118,1860)],[7]),("hard",[S(440,1318,560,1860)],[8]),
    ("web",[S(118,1718,272,1870)],[7]),("web",[S(298,1730,440,1870)],[8])]),
  'pouch_rdg_molle_d':dict(like=("osprey_protection","pouch_rdg_molle_d"),old_camo=AT),
  'sprofi_d':dict(base="web",old_camo=AT,
   ids=dict(fabric=[0,2,3,6,7,9,10,11,13,17,18,19,20,22,23,25,26,28,32,37,38,40,41,42,45,46,47,48,49,50,54,55,56,57,58,60,61,64,65,70],pad=[1,4,5,8,12],
    hard=[16,21,27,29,39,43,44,72,73,74,75,81,85,96,97,103,106,107,108,112,116,119,122,128,130,137,138,142,144,170,175,177,208,223,231,232]),
   draw=[("web",[S(475,1190,680,1758)],[2]),("web",[P((1478,1062),(1612,1130),(1612,1400),(1478,1455))],[7]),("web",[S(915,815,985,1330),S(985,875,1055,1275)],[9]),("web",[S(325,1035,432,1102)],[28])]),
 })
