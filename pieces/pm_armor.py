"""Blue Force Gear PLATEminus V2 body armor (Wolf Gray). Coordinates as if each texture were 1024 px, numbers from parts.py pm_armor; B, P turn pixels of the 1900 px map into them. Black spacer mesh under the shoulders stays the game's own."""
k=1024/1900; B=lambda *v:tuple(q*k for q in v); P=lambda *p:[(x*k,y*k) for x,y in p]
C=dict(angle=205,
 untouched=[],
 textures={
  'item_equipment_armor_bfg_plateminus_gry_d':dict(fabric_width=5,
   ids=dict(fabric=[0,1,2,6,7,8,10,13,14,15,16,18,21]+list(range(38,46)),web=[9,11,22,23,24,25,26,27,28,29,30,31,32,36],pad=[3,4,5,33,34,35,37],keep=[12,17,19,20]),
   draw=[("web",[B(1013,1019,1373,1076),P((838,1158),(987,1171),(982,1250),(945,1206),(870,1206),(836,1262)),P((1398,1178),(1542,1157),(1547,1252),(1500,1201),(1440,1201),(1412,1257))],[0]),
    ("web",[B(3,250,76,312),B(668,266,742,312)],[10]),("web",[B(33,840,106,897),B(703,840,770,907)],[1])]),
 })
