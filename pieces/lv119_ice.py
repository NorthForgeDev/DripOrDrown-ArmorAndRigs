"""Spiritus Systems LV-119 plate carrier (MultiCam Black, with black and gray pouches). Coordinates as if each texture were 1024 px, numbers from parts.py lv119_ice. Not named: patch, radio, magazines, grenades, tools stay the game's own."""
C=dict(angle=205,
 textures={
  'item_equipment_armor_spiritus_icebreaker_1_d':dict(base="keep",
   old_camo=dict(soft=24,on=("fabric","web"),only=[3,5,6,7,8,9,10,11,12]),
   ids=dict(fabric=[0,3,5,6,7,8,9,10,11,12,15,16],web=[4,18,19,20,21,22,23,24,25,26,27,30],pad=[1,2]),
   draw=[("web",[(0,427,79,461),(288,427,366,461)],[5]),("keep",[(69,376,78,426)],[5])]),
  'item_equipment_armor_spiritus_icebreaker_2_d':dict(base="keep",
   ids=dict(fabric=[0,1,2,3,4,5,6,7,8,9,10,12,21],
    web=[11,15,16,17,18,19,20,24,26,28,32,40,41,42,43,44,45,46,47,48,49,50,51,53,57,59,60,61,65,82,88,89,91,98,100,101,104,109,112]),
   draw=[("keep",[(20,335,268,353)],[6]),("keep",[(0,638,414,655)],[9]),("web",[(836,518,874,584)],[34]),("web",[(844,643,884,712)],[33])]),
 })
