"""HighCom Trooper TFO body armor (MultiCam). Coordinates as if each texture were 1024 px, numbers from parts.py trooper; B, P turn pixels of the 1900 px map into them. The USEC patches stay the game's own, their sewn frame gets the webbing color.
Molle rows, belts and the loops on the shoulder straps are printed like the original; bindings, handle, patch frames and the elastic on the belts are plain there too."""
k=1024/1900; B=lambda *v:tuple(q*k for q in v); P=lambda *p:[(x*k,y*k) for x,y in p]
C=dict(angle=205,
 untouched=[],
 textures={
  'item_equipment_armor_trooper_diff':dict(fabric_width=5,
   old_camo=dict(soft=24,on=("fabric","web")),
   ids=dict(fabric=[0,1,5,6,7,8,9],pad=[2,3,4]),
   draw=[("web",[P((15,45),(125,20),(105,200),(97,715),(15,715)),P((842,30),(940,30),(940,712),(862,718),(858,200)),B(280,12,675,62),P((178,33),(780,33),(744,353),(210,351)),
      P((10,930),(88,885),(130,1008),(35,1008)),P((868,885),(950,935),(915,1008),(835,1003)),B(40,992,915,1012)],[1]),
    ("keep",[P((219,62),(741,62),(716,312),(234,312))],[1]),
    ("web",[P((1145,8),(1690,8),(1683,40),(1668,87),(1165,87),(1150,40)),P((935,180),(1008,120),(1024,200),(1014,600),(1008,900),(935,900)),P((1812,200),(1835,120),(1900,180),(1900,900),(1822,900)),
      P((1149,182),(1241,182),(1250,203),(1590,206),(1600,182),(1685,182),(1682,286),(1594,286),(1588,263),(1250,262),(1238,286),(1153,286)),B(1150,283,1684,582),
      B(970,1115,1855,1147),P((970,1122),(1010,1020),(1064,1122)),P((1768,1122),(1816,1020),(1856,1122))],[0]),
    ("keep",[P((1181,315),(1653,317),(1653,559),(1184,556))],[0]),
    ("web",[P((38,1015),(392,1015),(434,1062),(410,1106),(35,1106),(5,1060))],[9]),
    ("web",[B(757,1005,878,1170)],[8]),("web",[B(710,1180,856,1425)],[7]),
    ("hard",[B(552,1012,682,1168)],[8]),("hard",[B(943,1183,1118,1418),B(866,1183,1158,1218),B(866,1387,1158,1420)],[7])]),
 })
