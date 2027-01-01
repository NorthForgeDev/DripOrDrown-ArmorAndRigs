"""Stich Profi Stich Defense mod.2 plate carrier (Cleanup Crew: A-TACS FG, MultiCam groin flap, black and tan pouches). Coordinates as if each texture were 1024 px, numbers from parts.py stich_mod2b. Same carrier as stich_mod2.py with other panel numbers. Magazines, cord, tape, tools, patch stay."""
LV=dict(fabric=dict(level=.95),web=dict(level=.95))
C=dict(angle=205,
 textures={
  'item_equipment_rig_stich_defence_mod2_od_blk_d':dict(soft=True,base="web",shade=LV,
   old_camo=dict(soft=24,dark=.25,on=("fabric","web")),
   ids=dict(fabric=[3,4,5,6,7,9,11,12,14,15,18,19,30,35,39],plain=[2],pad=[0,1,8,10,20,21,22,29],hard=[25,26,33,34,43,55,63,66,71,72,74,78,87,89,93,97,98,99,100,104,113,114,120,191],keep=[31,42,57,75,81,82]),
   draw=[("web",[(430,620,702,711)],[3]),
    ("web",[(20,620,54,740),(20,735,372,795),(62,880,329,971),(54,969,119,1024),(283,969,342,1024)],[5]),
    ("pad",[[(790,284),(820,290),(850,350),(872,420),(868,520),(850,600),(820,660),(790,696),(765,690),(745,620),(745,440),(755,350)]],[9])]),
  'item_equipment_rig_stich_defence_mod2_od_pouch_blk_d':dict(soft=True,shade=LV,base="keep",
   by_panel=[("web",(71,54,38)),("web",(110,90,60)),("keep",(41,44,47)),("keep",(40,40,39)),("keep",(64,26,19)),("keep",(120,60,30)),("keep",(10,11,11)),("keep",(10,34,51)),("keep",(0,0,0))],
   old_camo=dict(soft=24,dark=.2,on=("fabric",),only=[21]),
   ids=dict(fabric=[0,1,2,4,5,6,7,8,9,12,13,14,20,21,23,27,33,36,39,43,45,53,55],
    web=[3,11,15,18,19,22,28,31,32,34,37,38,41,44,47,56,57,58,59,66,67,68,69,70,71,73,74,79,81,82,83,90,95,98,102,104,111,112,115,116,117,125,128,135],hard=[107,108,160],
    keep=[10,16,17,24,25,26,29,30,35,40,42,46,48,49,52,54,60,61,62,63,64,65,72,75,76,78,80,84,85,86,88,91,92,100,103,105,109,120,123,124,131,132,133,134,144,149,156,164,165,167,178,179,192]),
   draw=[("web",[(54,232,86,392)],[9]),("keep",[(80,336,129,386)],[9]),("web",[(106,458,162,520),(208,458,272,520)],[5])]),
 })
