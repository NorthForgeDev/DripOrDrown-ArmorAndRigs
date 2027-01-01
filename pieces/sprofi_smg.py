"""Stich Profi Chest Rig MK2 (Recon, A-TACS FG). Same carrier, PRS3 and RDG pouch as sprofi_ak; shapes measured on the 1900 px maps, brought to 1024 by S / D / L."""
k=1024/1900; S=lambda *b:tuple(v*k for v in b); P=lambda *p:[(x*k,y*k) for x,y in p]; L=lambda w,*p:(w*k,P(*p)); D=lambda r,x,y:(r*k,(x*k,y*k))
AT=dict(soft=26,on=("fabric",)); A=lambda t:dict(like=("sprofi_ak",t))
C=dict(angle=205,
 untouched=['magazine_d'],
 textures={
  'HSGI_M3T_Multi-Mission_d':dict(like=("osprey_protection","HSGI_M3T_Multi-Mission_d"),old_camo=AT),
  'Pouch_MP5_bungee_cover_single_d':dict(like=("tt_sk","Pouch_MP5_bungee_cover_single_d"),old_camo=AT),
  'Pouch_PRG2_molle_d':dict(like=("strandhogg","Pouch_PRG2_molle_strandhogg_d"),by_color=[("fabric",(88,89,79))],old_camo=AT),
  'Pouch_PRS3_molle_d':dict(like=("osprey_assault","Pouch_PRS3_molle_d"),old_camo=AT),
  'Pouch_SPEED_RELOAD-PISTOL_d':dict(like=("mmac","Pouch SPEED RELOAD - PISTOL_mmac_d"),old_camo=AT),
  'Pouch_SPEED_RELOAD-SMG_d':dict(base="web",old_camo=AT,ids=dict(fabric=[0,1,2,3,4,10,11],pad=[6],hard=[5,9,12,13,16,17,18,19]),
   draw=[("hard",[L(34,(0,820),(100,800),(380,690),(420,705),(720,705),(760,690),(1040,790),(1100,815)),L(34,(0,958),(100,952),(390,972),(750,972),(1040,955),(1100,955)),L(34,(0,1260),(100,1255),(390,1222),(750,1222),(1040,1252),(1100,1262)),
     L(34,(40,1578),(330,1540),(410,1506),(720,1506),(790,1540),(1100,1568)),L(38,(67,740),(67,1360)),L(38,(1057,740),(1057,1375))],[0]),("hard",[S(1332,1085,1396,1240)],[4])]),
  'pouch_VTAC_d':dict(base="web",old_camo=AT,ids=dict(fabric=[0,12,13,14,22],hard=[25,26,27]),draw=[("keep",[D(52,1825,1815)],[1])]),
  'pouch_rdg_molle_d':dict(like=("osprey_protection","pouch_rdg_molle_d"),old_camo=AT),
  'sprofi_d':A('sprofi_d'),
 })
