"""LBT-6094A Slick Plate Carrier (Black). Coordinates as if each texture were 1024 px, numbers from parts.py slick; B, P turn pixels of the 1900 px map into them."""
k=1024/1900; B=lambda *v:tuple(q*k for q in v); P=lambda *p:[(x*k,y*k) for x,y in p]
C=dict(angle=205,
 untouched=[],
 textures={
  'ar_slick_d':dict(fabric_width=5,
   ids=dict(fabric=[0,2,4,5,8,9,10,11],web=list(range(12,26))+list(range(28,87)),pad=[1,3,6,7],hard=[26,27]),
   draw=[("web",[B(1037,900,1733,974),B(1037,1068,1733,1141),B(1037,1227,1733,1301),B(1110,1704,1663,1780),B(1014,1638,1111,1819),B(1661,1638,1761,1819)],[0]),
    ("web",[B(240,583,709,831),P((178,543),(242,568),(192,702),(118,679)),P((704,570),(765,543),(827,680),(762,702)),P((86,742),(158,749),(139,905),(66,895)),P((787,755),(856,743),(880,893),(811,905))],[4]),
    ("web",[B(677,28,755,272)],[5])]),
 })
