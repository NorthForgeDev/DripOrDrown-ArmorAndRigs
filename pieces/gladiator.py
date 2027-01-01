"""FORT Gladiator-S plate carrier (MultiCam; brown, green and gray pouches). Coordinates as if each texture were 1024 px, numbers from parts.py gladiator. MOLLE rows and straps are printed like in the original, loop fields plain."""
C=dict(angle=205,
 textures={
  'item_equipment_armor_gladiator_s_mltcm_items_d':dict(fabric_width=5,shade=dict(fabric=dict(level=.95),web=dict(level=.95)),
   by_panel=[("fabric",(85,74,52)),("fabric",(83,79,63)),("fabric",(54,42,26)),("fabric",(80,88,70)),("fabric",(38,34,27)),("keep",(26,25,25)),("keep",(40,41,44)),("keep",(8,8,8)),("keep",(150,140,20)),("keep",(130,130,130))],
   old_camo=dict(soft=24,dark=.28,on=("fabric",)),
   ids=dict(fabric=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,51,53,62],
    web=[17,30,45,46,47,48,49,55,63,67,68,70,71,73,77,81,83,85,86,87,91,94,96,99,100,101,132,139],hard=[89,90,151,162,163],
    keep=[41,44,50,52,56,57,58,65,74,75,76,78,80,93,95,102,103,104,105,110,133,134,135,138,144,145,153,154,164,225,226,230,231])),
  'item_equipment_armor_gladiator_s_mltcm_base_d':dict(base="web",shade=dict(fabric=dict(level=.95),web=dict(level=.95)),
   old_camo=dict(soft=24,dark=.18,relief=.3,on=("fabric","web"),but=[11,12,14,15,17]),              # little relief: in the normal map other things lie on the places of the cummerbund and its webbing (a bag, a carabiner), they were painted in as dark scraps
   ids=dict(fabric=[0,1,2,6,7,8,9,10,13,16,18,19,20,21,23,24,26,30,31,34],pad=[3,4,5],hard=[29,38,50,52,58,60,65,66,70,74,75,76,78,92,97,98,100,107]),
   draw=[("web",[(89,592,224,660)],[2]),
    ("web",[[(494,606),(560,595),(640,594),(742,606),(740,676),(660,672),(560,672),(492,683)]],[1])]),
 })
