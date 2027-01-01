"""Hexatac HPC Plate Carrier (MultiCam Black). Coordinates as if each texture were 1024 px, numbers from parts.py hexatac; B, P turn pixels of the 1900 px map into them."""
k=1024/1900; B=lambda *v:tuple(q*k for q in v); P=lambda *p:[(x*k,y*k) for x,y in p]
C=dict(angle=205,
 untouched=[],
 textures={
  'Armor_HEXATAC_HPC_PlateCarrier_d':dict(fabric_width=5,
   old_camo=dict(soft=24,on=("fabric","web"),but=[6,7,20,23,27,32,33]),
   ids=dict(fabric=[2,3,4,5,8,9,10,11,12,13,14,15,16,17,18,19,21,22,24,25,30,31,35,37,38,40,44,46,47,48,49,52,55,56],pad=[0,1,6,7,20],web=[23,27,32,33],hard=[34,36,50,53,66]),
   draw=[]),
 })
