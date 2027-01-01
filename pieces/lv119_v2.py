"""Spiritus Systems LV-119 plate carrier (Black Division V2, black carrier, MultiCam, gray-green and black pouches). Coordinates as if each texture were 1024 px, numbers from parts.py lv119_v2. Not named: case, radio, charges, grenade, tools stay the game's own."""
C=dict(angle=205,
 textures={
  'item_equipment_armor_BD3_spiritus_items_d':dict(base="keep",
   old_camo=dict(soft=24,on=("fabric",),only=[2,7,9,20,22,24,36,43]),gray=dict(at=[(550,550,880,572)]),
   ids=dict(fabric=[2,4,6,7,9,10,19,20,22,24,27,30,36,43],
    web=[0,13,14,25,28,32,38,41,64,67,70,71,80,81,82,83,85,89,90,91,92,98,104,109,127,129,130,143,145,164,173,206,265]),
   draw=[("keep",[(187,842,226,900)],[38]),("keep",[(556,556,874,568)],[9]),("web",[(236,200,297,248)],[50]),("web",[(972,966,1012,1024)],[52])]),
  'item_equipment_armor_BD3_spiritus_d':dict(base="keep",
   old_camo=dict(soft=24,on=("fabric",),only=[6,10,11,14]),gray=dict(at=[(604,170,630,368),(818,90,846,480)]),
   ids=dict(fabric=[0,3,5,6,7,8,9,10,11,12,13,14,15,18,19,24,25,29,36,37],
    web=[4,16,17,20,21,22,23,28,30,35,39,40,41,42,43,44,46,47,48,49,50,52,53,55,57,59,60,61,62,66,71,72,73,74,76,77,80,82,98],pad=[1,2]),
   draw=[("web",[(0,427,79,461),(288,427,366,461)],[5]),("keep",[(69,376,78,426)],[5]),("keep",[(611,176,622,362)],[11]),("keep",[(8,[(829,94),(827,200),(829,330),(835,474)])],[10])]),
 })
