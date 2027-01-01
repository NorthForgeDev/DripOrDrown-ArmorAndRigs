"""FORT Gladiator-S plate carrier (Lightweight, MultiCam; green pouches, skull painted on the bag). Coordinates as if each texture were 1024 px, numbers from parts.py gladiator_light. The carrier is the one of gladiator.py with other panel numbers. Gray tape, scissors, radio stay."""
C=dict(angle=205,
 textures={
  'item_equipment_armor_gladiator_s_light_mltcm_base_d':dict(base="web",shade=dict(fabric=dict(level=.95),web=dict(level=.95)),
   old_camo=dict(soft=24,dark=.25,on=("fabric","web"),but=[9,10,12,13,15]),
   ids=dict(fabric=[0,1,4,5,6,7,8,11,14,17,18,20,21,23,24,25,26,27,28],pad=[2,3],hard=[22,31,42,44,50,53,54,55,56,57,58,70,74,75,77,81]),
   draw=[("web",[(89,592,224,660)],[1]),
    ("web",[[(494,606),(560,595),(640,594),(742,606),(740,676),(660,672),(560,672),(492,683)]],[0])]),
  'item_equipment_armor_gladiator_s_light_mltcm_items_d':dict(fabric_width=5,shade=dict(fabric=dict(level=.95),web=dict(level=.95)),
   by_panel=[("fabric",(85,74,52)),("fabric",(83,79,63)),("fabric",(54,42,26)),("fabric",(80,95,70)),("fabric",(38,34,20)),("keep",(26,25,25)),("keep",(40,41,44)),("keep",(8,8,8)),("keep",(130,130,130))],
   old_camo=dict(soft=45,keep=.35,dark=.12,on=("fabric","web")),
   ids=dict(fabric=[0,3,4,7,8,9,10,11,12,13,14,17,19,20,21,22,27,28,29,50,53,55,58,59,60,66,67,68,69,70,71,72,73,75,77,78],
    web=[2,5,6,31,32,33,34,35,36,37,38,40,41,42,43,44,46,47,48,49,51,54,56,62,63,64,65,74,76,79,95,96,98,105,116],hard=[57,80,119,122,123,143,200,213,219,222,224,301,316,333],
    keep=[1,15,16,18,23,24,25,26,30,39,52,81,82,83,84,85,86,87,88,89,91,92,100,101,102,103,109,110,115,117,118,120,121,127]),
   draw=[("keep",[(264,975,586,989)],[0]),("web",[(820,690,1024,722)],[7]),("web",[(64,770,92,940),(119,770,147,940)],[4])]),
 })
