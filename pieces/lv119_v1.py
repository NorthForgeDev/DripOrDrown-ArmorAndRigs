"""Spiritus Systems LV-119 plate carrier (Black Division V1, gray carrier, black pouches). Coordinates as if each texture were 1024 px, numbers from parts.py lv119_v1. Not named: radio, laser, magazines, tools, antennas, cords stay the game's own."""
C=dict(angle=205,
 textures={
  'item_equipment_armor_BD1_spiritus_pouches_d':dict(base="keep",old_camo=dict(soft=24,on=("fabric",),only=[2,4]),
   ids=dict(fabric=[1,2,3,4,6,8,14,15,24,33,36,50],
    web=[5,10,11,16,21,22,28,30,31,32,35,37,38,40,41,42,43,44,59,61,63,64,65,67,68,70,72,74,83,79,80,84,85,86,88,90,91,92,94,96,97,99,100,101,102,103,104,106,107,109,113,114,118,131,132]),
   draw=[("keep",[(187,842,226,900),(534,328,556,372),(22,462,84,492)])]),
  'item_equipment_armor_BD1_spiritus_d':dict(base="keep",
   ids=dict(fabric=[0,4,5,6,7,8,10,11,18,24,29],web=[3,12,13,14,15,16,17,20,22,23,25,26,27,28,35,39,40,41,42,43,44,45,48,49,50,67,34,37,46,51,53,54,55,56,59,62,63,68,74,75,84,87,88,89,102],pad=[1,2,9]),
   draw=[("web",[(0,268,92,303),(308,268,400,303)],[6]),("keep",[(308,303,318,360)],[6]),("web",[(362,640,402,730),(362,930,402,1024)],[0])]),
 })
