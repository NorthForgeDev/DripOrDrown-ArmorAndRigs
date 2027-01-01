"""WARTECH TV-109 + TV-106 chest rig (A-TACS FG pouches, olive belt and harness, MultiCam pull tabs). Coordinates as if each texture were 1024 px, numbers from parts.py tv109; B turns pixels of the 1900 px map into them. Magazines, radio, carabiner and red cross stay the game's own."""
k=1024/1900; B=lambda *v:tuple(q*k for q in v)
C=dict(angle=205,
 untouched=[],
 textures={
  'Razgruz-R1_diffuse':dict(soft=True,fabric_width=99,
   old_camo=dict(soft=26,on=("fabric",),only=[1,2,3,6,7,10,11,12,14,15,17,19,20,21,25,27,28,29,30,44,46,53,54,56,65,67,77,84,87,93]),
   by_panel=[("web",(80,83,62)),("web",(108,106,77)),("web",(60,61,53)),("web",(42,42,27)),("keep",(4,4,3)),("keep",(40,38,40))],
   ids=dict(fabric=[0,1,2,3,4,6,7,8,10,11,12,14,15,17,19,20,21,25,27,28,29,30,44,46,53,54,56,65,67,77,84,87,93],pad=[5,9,33],web=[13,16,23,26,36,37,38,41,43,45,58,59,62,85],
    keep=[22,24,31,32,34,35,49,51,55,63,68,69,71,72,73,74,99,122],hard=[81,91,92,113,128,129,130,135,145,148,151,161,162,143,174]),
   draw=[("web",[B(292,255,1698,405)],[0]),("web",[B(610,470,870,632)],[4]),("web",[B(596,760,650,815)],[2]),("web",[B(1222,820,1290,925),B(1380,820,1450,925)],[10]),("web",[B(1466,820,1545,925),B(1620,820,1696,925)],[11]),
    ("hard",[B(1195,640,1335,775)],[13]),("hard",[B(1510,565,1612,665)],[26]),("keep",[B(493,1815,511,1865),B(478,1831,526,1849)],[20])]),
 })
