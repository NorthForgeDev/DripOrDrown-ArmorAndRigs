"""Blue Force Gear PLATEminus V2 (Coyote Brown carrier, MultiCam pouches). Coordinates as if each texture were 1024 px, numbers from parts.py pm_extreme.
The carrier (texture 2) is cut the same on all three PLATEminus: pm_milspec and pm_advanced take this stencil."""
SQ=[(x0,y0,x1,y1) for y0,y1 in((219,264),(292,336),(364,409)) for x0,x1 in((486,526),(546,584),(601,639),(654,692),(708,747),(763,803))]     # windows with the backing behind them
C=dict(angle=205,
 untouched=[],
 textures={
  'item_equipment_armor_plateminus_extreme_d':dict(fabric_width=4.6,
   by_panel=[("fabric",(112,105,85)),("fabric",(102,87,63)),("fabric",(70,54,34)),("keep",(50,50,50)),("keep",(3,2,1)),("keep",(42,21,33)),("keep",(90,75,15))],
   old_camo=dict(soft=24,on=('fabric','web'),only=[1,9,10,11,13,19,20,22,26,29,31,32,41,42,45,47,52,57,58,63,64,76,77,82,84,89,98,101,105,107,113,144]),
   ids=dict(fabric=[0,1,9,10,11,13,14,18,19,20,26,34,60],web=[4,5,15,16,17,22,25,27,28,29,31,32,37,41,42,45,46,47,52,55,57,58,61,62,63,64,67,70,76,77,78,82,83,84,85,86,89,90,91,92,95,98,99,101,102,103,105,106,107,110,112,113,114,116,118,125,126,127,128,131,135,142,144,145,146,149,158,97,111,117,122,123,155,156,167,170,213,215,225,147,148,152,154,172,173,174,175,176],
    pad=[12,23,24],
    keep=[2,3,6,7,8,21,30,33,35,36,38,39,40,43,44,48,49,50,51,53,54,56,59,65,66,68,69,71,72,73,74,75,79,80,81,87,88,93,94,96,100,108,115,119,120,121,124,129,132,133,134,136,137,138,139,140,159,160,161,168,169,171,177,184,185,188,201,202,204,205,210],
    hard=[104,207]),
   draw=[]),
  'item_equipment_armor_plateminus_extreme_base_d':dict(fabric_width=4.2,
   ids=dict(fabric=[0,1,2,6,7,8,9,10,11,16,17],web=[12,13,14,15,18,19,20,21,22,27,28,29,30,31,32,33,34],pad=[3,4,5],keep=[23,24,25,26]),
   draw=[("web",SQ+[(549,550,739,577)],[0])]),
 })
