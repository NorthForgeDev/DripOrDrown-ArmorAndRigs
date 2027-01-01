"""Eagle Allied Industries MBSS plate carrier (Coyote Brown). Panel numbers from parts.py mbss; shapes are measured on the 1900 px map and brought to 1024 by S. MOLLE, bindings, loop fields are webbing; smoke grenade, magazines, chem light, patch, scissors, tourniquet stay."""
S=lambda *b:tuple(round(v*1024/1900) for v in b)
D=lambda r,*p:[(r,S(*q)) for q in p]
LV=dict(fabric=dict(level=.95),web=dict(level=.95))
ROWS=[(895,950),(1010,1070),(1132,1192),(1252,1312),(1373,1435),(1495,1555),(1617,1677),(1742,1803)]
UP=[(190,308,570,688),(180,303,575,695),(172,292,588,707),(162,282,595,718),(150,268,608,728),(137,257,620,740),(130,248,628,748)]
C=dict(angle=205,
 textures={
  'Armor_MBSS_d':dict(base="web",shade=LV,
   ids=dict(fabric=[0,1,14],pad=[2,3,5],keep=[17,49],hard=[35,37,40,41,52,53,54,55,56,57,58,59,60,62,63,64,65,66,69,70,71,72,73,74,75,76,77,79,80,82,83,84,85,86,88,99,100,105,106,107,108,109,110,111,112,113,114,115,116,117,118]),
   draw=[("web",[S(0,a,870,b) for a,b in ROWS]+[S(x,ROWS[i][1]-2,y,ROWS[i+1][0]+2) for i,u in enumerate(UP) for x,y in(u[:2],u[2:])],[0]),
    ("web",[S(790,a,1680,b) for a,b in((975,1038),(1102,1163),(1225,1290),(1348,1410),(1470,1532),(1592,1653),(1710,1773))],[1]),
    ("web",[S(1170,100,1300,180),S(1170,345,1300,420)],[14]),("keep",D(8,(865,915),(1066,903),(1237,900),(1408,903),(1610,914)),[1]),("keep",D(8,(270,1866),(437,1868),(606,1866)),[0])]),
  'Armor_MBSS_Pouch_02_d':dict(base="web",shade=LV,
   ids=dict(fabric=[0,1,2,3,4,5,6,9,23,24,27,29,31],keep=[8,10,13,32,47,54,55,70]),
   draw=[("keep",D(11,(874,53),(382,690),(920,669),(1373,951),(1849,1676),(66,1857)),[17,18,19,20,21,22]),("keep",D(15,(900,1058),(1099,1343),(341,1762)),[0,1,2])]),
  'Armor_MBSS_Pouch_01_d':dict(base="keep",shade=LV,
   ids=dict(fabric=[3,4,7,8,10,11],web=[0,2,5,13,20,21,24,25,27,28,29,30,33,37,41,42,51,52,59,60,61,64,78,85,86,89,97,100],
    hard=[47,49,74,79,82,83,98,99,101,103,104,105,110,114,115,118,119,123,125,128,130,142,144,145,147,148,149])),
 })
