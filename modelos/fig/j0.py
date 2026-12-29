from rumi import *
print('pie',pie); 
for b in ['root','spine05','spine04','spine03','spine02','spine01','neck01','neck02','neck03','head','clavicle.L','shoulder01.L','upperarm01.L','upperarm02.L','lowerarm01.L','wrist.L','upperleg01.L','lowerleg01.L','foot.L','finger1-1.L','finger1-2.L','finger2-1.L','finger2-2.L','finger3-1.L','finger3-2.L','finger5-1.L','finger5-2.L']: print(b,HU[b][0].round(3),par[b])
print('H',H,'O',O)
for o in OB: print(o['n'],len(o['V']),len(o['F']),o['sub'],o['V'].min(0).round(3),o['V'].max(0).round(3))
