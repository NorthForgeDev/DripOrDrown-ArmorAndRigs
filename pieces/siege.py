"""First Spear Siege-R Optimized M.A.S.S. (Black Division; black carrier, tan and green pouches). Panel numbers from parts.py siege; shapes measured on the 1900 px map, brought to 1024 by S. Gloves, radio, magazines, hard case, carabiner, labels and the LEGEND lettering stay."""
S=lambda *b:tuple(round(v*1024/1900) for v in b)
LV=dict(fabric=dict(level=.95),web=dict(level=.95))
C=dict(angle=205,
 textures={
  'item_equipment_armor_BD4_firstspear_d':dict(base="web",shade=LV,
   ids=dict(fabric=[0,1,2,6,7,8,9,12,13,14,23,26,33],pad=[3,4,5],keep=[15,20,21,36,41,48,49,50,51,53,59,60,62,63,64,69,72,86]),
   draw=[("web",[S(155,900,732,1140)],[0]),("web",[S(870,1600,1440,1838)],[1])]),
  'item_equipment_armor_BD4_firstspear_items_1_d':dict(fabric_width=5,shade=LV,
   by_color=[("fabric",(33,33,36)),("keep",(105,105,108))],by_color_in=[S(585,385,820,465),S(1220,1120,1300,1350)],by_color_median=3,by_color_blur=.8,
   ids=dict(fabric=[0,2,4,5,6,7,8,9,11,13,14,15,18,19],pad=[3],web=[12,16,17,20,22,24,26,31,38],keep=[35,36,43,60,105,118],hard=[21,46,52,58,59,61,62,63,64,70]),
   draw=[("web",[S(1158,120,1518,410),S(920,60,1620,98)],[2]),("web",[S(465,335,970,358)],[10]),("web",[S(1155,925,1185,1565)],[1])]),
  'item_equipment_armor_BD4_firstspear_items_2_d':dict(base="keep",shade=LV,
   ids=dict(fabric=[0,2,3,5,6,10,13,14,15,36,41,45,50],
    web=[19,22,25,28,34,42,44,46,48,49,51,54,57,65,67,69,77,79,80,81,83,84,88,91,104,141,147,161,192,198,207,231,232,255,308])),
 })
