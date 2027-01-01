"""Stich Profi Stich Defense mod.2 plate carrier (MultiCam). Coordinates as if each texture were 1024 px, numbers from parts.py stich_mod2. MOLLE rows are printed like in the original, zipper tapes and loop fields are webbing; tan buckles and cords get the plastic color."""
LV=dict(fabric=dict(level=.95),web=dict(level=.95))
C=dict(angle=205,untouched=['patch_d'],
 textures={
  'rig_stich_defence_mod_2_attachment_d':dict(fabric_width=5,shade=LV,
   by_panel=[("web",(88,77,50)),("web",(79,76,60)),("web",(60,50,30)),("keep",(33,32,32)),("keep",(5,5,5)),("keep",(82,44,65)),("keep",(41,63,110)),("hard",(135,118,90))],
   old_camo=dict(soft=24,dark=.25,on=("fabric","web")),
   ids=dict(fabric=[0,1,2,3,11,12,13,15,21,23,24,25,32,34,45,47,50,54,61,96,98],web=[4,7,14,16,26,27,28,35,37,42,43,44,55,56,62,67,69,70,72,79,80,83,85,86,89],
    hard=[6,17,33,38,58,64,65,68,71,74,75,81,84,87,88,91,95,103,106,107,108,122,135,136,150,152],
    keep=[5,8,9,10,18,19,20,22,29,30,31,36,39,40,41,46,48,49,51,52,53,57,59,60,63,73,76,77,78,92,93,99,102,104,113,119,127,128,133,134,146,148,155]),
   draw=[("web",[(122,722,201,938)],[0]),("web",[(326,774,422,833),(492,774,590,833)],[1])]),
  'rig_stich_defence_mod_2_d':dict(base="web",shade=LV,
   old_camo=dict(soft=24,dark=.25,on=("fabric","web")),
   ids=dict(fabric=[2,3,4,5,7,9,10,11,14,15,26,31,33,35,40,41,42,43,44,45,46,54,55,57,58,69],pad=[0,1,6,8,16,17,18,25],hard=[21,22,29,30,39,51,59,62,67,68,70,73,82,84,88,92,93,94,95,98,106,107,114,186],keep=[27,38,53,76,77]),
   draw=[("web",[(430,620,702,711),(702,816,756,896)],[2]),
    ("web",[(20,620,54,740),(20,735,372,795),(62,880,329,971)],[3]),
    ("pad",[[(790,284),(820,290),(850,350),(872,420),(868,520),(850,600),(820,660),(790,696),(765,690),(745,620),(745,440),(755,350)]],[7])]),
 })
