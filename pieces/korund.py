"""NPP KlASS Korund-VM body armor (Black). Coordinates as if each texture were 1024 px, numbers from parts.py korund; B turns pixels of the 1900 px map into them. Metal buckles and zipper pulls stay the game's own."""
k=1024/1900; B=lambda *v:tuple(q*k for q in v)
C=dict(angle=205,
 untouched=[],
 textures={
  'armor_korundvm_d':dict(fabric_width=5,
   ids=dict(fabric=[0,3,4,5,7,8,12,13],pad=[1,2,6,9,10,11,15,16,19,22],web=[14,17,18,20,21,23,24,25,26,31,34,35,36,37,38,39,40,41],keep=[30,32,59,60,61,62,90,91,95]),
   draw=[("web",[B(248,258,328,396),B(637,269,721,421),B(904,269,990,422),B(1309,261,1394,400)],[0])]),
 })
