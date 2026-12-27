"""手冊小圖的畫圖工具。畫圖的程式寫在自己的暫存檔，不用提交：
    import sys; sys.path.insert(0, 'src/books'); from draw import *
    I['pump'] = C(24,24,16) + P('M24 8L34 20H14Z','k')
    save('hyd')          # 寫到 src/books/icons/hyd.txt
最後面的 mech() 是機械通用全部的圖，可以當範例。畫布 48×48，(0,0) 在左上角。
P 路徑、C 圓、R 方框、gear 齒輪外形、poly 正多邊形、arr 直箭頭、rot 弧形箭頭（度，順時針為正）、th 螺紋、hat 剖面線"""
import math, os
I = {}
def P(d,c=''): return f'<path{f" class={c}" if c else ""} d="{d}"/>'
def C(x,y,r,c=''): return f'<circle{f" class={c}" if c else ""} cx="{x}" cy="{y}" r="{r}"/>'
def R(x,y,w,h,rx=0,c=''): return f'<rect{f" class={c}" if c else ""} x="{x}" y="{y}" width="{w}" height="{h}"'+(f' rx="{rx}"' if rx else '')+'/>'
def n(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def poly(cx,cy,r,k,rot=0): return 'M'+'L'.join(f'{n(cx+r*math.cos(rot+2*math.pi*i/k))} {n(cy+r*math.sin(rot+2*math.pi*i/k))}' for i in range(k))+'Z'
def gear(cx,cy,r,k,h=3.5,rot=0):
    p=[]
    for i in range(k):
        for f,q in ((-.28,r-h),(-.17,r),(.17,r),(.28,r-h)):
            a=rot+2*math.pi*(i+f)/k; p.append(f'{n(cx+q*math.cos(a))} {n(cy+q*math.sin(a))}')
    return 'M'+'L'.join(p)+'Z'
def arr(x1,y1,x2,y2,c='a',h=4,both=0):
    a=math.atan2(y2-y1,x2-x1); s=f'M{x1} {y1}L{x2} {y2}'
    for (x,y,b) in [(x2,y2,a)]+([(x1,y1,a+math.pi)] if both else []):
        s+=f'M{n(x-h*math.cos(b-.5))} {n(y-h*math.sin(b-.5))}L{x} {y}L{n(x-h*math.cos(b+.5))} {n(y-h*math.sin(b+.5))}'
    return P(s,c)
def rot(cx,cy,r,a0,a1,c='a',h=4):  # 弧形箭頭（度）
    a,b=math.radians(a0),math.radians(a1); x,y=cx+r*math.cos(b),cy+r*math.sin(b); sw=1 if a1>a0 else 0; t=b+(math.pi/2 if sw else -math.pi/2)
    big=1 if abs(a1-a0)>180 else 0
    return P(f'M{n(cx+r*math.cos(a))} {n(cy+r*math.sin(a))}A{r} {r} 0 {big} {sw} {n(x)} {n(y)}M{n(x-h*math.cos(t-.6))} {n(y-h*math.sin(t-.6))}L{n(x)} {n(y)}L{n(x-h*math.cos(t+.6))} {n(y-h*math.sin(t+.6))}',c)
def th(x,y0,y1,w,s=3.5):  # 直立螺紋：外框＋斜線
    d=f'M{x} {y0}V{y1}M{x+w} {y0}V{y1}'; y=y0+s
    while y<=y1: d+=f'M{x} {n(y)}L{x+w} {n(y-s*.6)}'; y+=s
    return P(d)
def hat(x,y,w,h,s=5):  # 剖面線
    d='';k=s
    while k<w+h:
        x0,y0=(x+k,y) if k<=w else (x+w,y+k-w); x1,y1=(x,y+k) if k<=h else (x+k-h,y+h); d+=f'M{n(x0)} {n(y0)}L{n(x1)} {n(y1)}'; k+=s
    return P(d,'t')
def save(tag):
    d = os.path.dirname(os.path.abspath(__file__)) + '/icons'; os.makedirs(d, exist_ok=True)
    with open(f'{d}/{tag}.txt', 'w', encoding='utf-8') as f:
        f.write('# 卡片|圖（48×48 的 SVG 內容或一個 emoji）。class：a 重點色、k 淡色填滿、t 細線、c 中心線、b 粗線、f 填滿（挖洞）、o 粗圈\n')
        for k, v in I.items():
            if v: f.write(f'{k}|{v}\n')
def mech():
    # 扣件
    I['screw#1']=P('M15 12Q24 4 33 12Z')+P('M24 7V12','a')+th(20,12,36,8)+P('M20 36L24 43L28 36')
    I['bolt']=P('M14 6H34V14H14ZM20 6V14M28 6V14')+th(19,14,43,10)+P('M19 43H29')
    I['set screw']=th(17,10,34,14)+P('M17 10H31M17 34L24 41L31 34')+P('M21 10V17H27V10','a')
    I['socket head cap screw']=R(14,5,20,14,2)+P('M20 5V13H28V5','a')+th(19,19,43,10)+P('M19 43H29')
    I['stud']=th(19,5,17,10)+P('M19 5H29M19 17V31M29 17V31')+th(19,31,43,10)+P('M19 43H29')
    I['anchor bolt']=th(20,5,17,8)+P('M20 5H28M15 11H33')+P('M4 20H44','b')+P('M20 17V36Q20 42 26 42H34V35H28V17')+P('M8 27L11 24M36 28L39 25M9 38L12 35M40 40L43 37','t')
    I['thread#1']=P('M14 6L34 10L14 14L34 18L14 22L34 26L14 30L34 34L14 38L34 42')+P('M14 4V44M34 4V44','t')
    I['pitch#1']=P('M6 30L12 18L18 30L24 18L30 30L36 18L42 30M6 40H42')+P('M12 14V7M24 14V7','t')+arr(12,10,24,10,both=1)
    I['nut#1']=I['hex nut']=P(poly(24,24,19,6))+C(24,24,9)+C(24,24,11.5,'t')
    I['lock nut']=P('M10 20H38V40H10ZM18 20V40M30 20V40')+P('M14 20Q14 10 24 10Q34 10 34 20','a')
    I['washer']=C(24,24,18)+C(24,24,8)
    I['lock washer']=P('M27 6.3A18 18 0 1 1 20 6.3L21.5 15.5A9 9 0 1 0 26 15.3Z')
    I['spacer']=P('M12 12V36M36 12V36')+'<ellipse cx="24" cy="12" rx="12" ry="5"/><ellipse class="t" cx="24" cy="12" rx="5" ry="2"/>'+P('M12 36A12 5 0 0 0 36 36')
    I['shim']=R(6,8,36,10)+R(6,30,36,10)+P('M6 24H42','a')
    I['gasket']=P('M12 8H36Q42 8 42 14V34Q42 40 36 40H12Q6 40 6 34V14Q6 8 12 8ZM17 15Q13 15 13 19V29Q13 33 17 33H31Q35 33 35 29V19Q35 15 31 15Z','f')+C(9.5,11.5,1.3)+C(38.5,11.5,1.3)+C(9.5,36.5,1.3)+C(38.5,36.5,1.3)
    I['bolted joint']=R(5,18,38,7)+R(5,25,38,7)+P('M17 10H31V18H17ZM17 32H31V38H17ZM20 38V43H28V38','a')
    I['rivet']=R(5,18,38,6)+R(5,24,38,6)+P('M15 18Q24 6 33 18ZM15 30Q24 42 33 30Z','a')
    I['tighten']=P(poly(24,24,10,6))+rot(24,24,18,-150,120)
    I['loosen']=P(poly(24,24,10,6))+rot(24,24,18,-30,-300)
    # 銷鍵扣環
    I['pin#1']=I['dowel pin']=P('M14 10L18 6H30L34 10V38L30 42H18L14 38ZM14 10H34M14 38H34')
    I['key#1']=C(24,26,17)+R(19,5,10,10,0,'k')
    I['keyway']=P('M19 10.5V17H29V10.5','a')+P('M29 10.5A17 17 0 1 1 19 10.5')
    I['spline']=P(gear(24,24,18,10,4))+C(24,24,7,'t')
    I['ring#2']=C(24,24,18)+C(24,24,13)
    I['snap ring']=I['retaining ring']=P('M19 8A17 17 0 1 0 29 8L31.5 13A11.5 11.5 0 1 1 16.5 13Z')+C(18.5,12,1.2)+C(29.5,12,1.2)
    # 工具
    I['wrench']=P('M34 5A9 9 0 0 0 24 17L7 34A5 5 0 0 0 14 41L31 24A9 9 0 0 0 43 14L37 19L30 18L29 11Z')
    I['screwdriver']=P('M30 5L43 18L33 28L20 15ZM25 21L9 37L6 42L11 39L27 23')
    I['Allen key']=P('M12 5H18V34H42V40H18Q12 40 12 34Z')
    I['ratchet']=P(gear(30,17,11,12,3))+C(30,17,3)+P('M22 24L8 38A4 4 0 0 0 13 43L28 29')
    I['clamp']=P('M34 42H14Q8 42 8 36V10H34V16H14V36H34Z')+P('M30 36V22M26 22H34M30 42V46M25 46H35','a')
    I['toolbox']=R(5,18,38,23,2)+P('M16 18V12Q16 9 19 9H29Q32 9 32 12V18M5 27H43')+R(21,24,6,6)
    I['jack']=P('M8 42H40M14 42L18 24H30L34 42M21 24V12H27V24M17 12H31V8H17Z')+arr(39,26,39,12)
    I['hoist']=P('M6 6H42M16 6V11H32V6M14 11H34V20H14ZM24 20V28')+P('M24 28V32A5 5 0 1 1 19 37','a')
    # 軸
    I['shaft']=P('M4 19H14V15H34V19H44V29H34V33H14V29H4ZM14 19V29M34 19V29')+P('M1 24H47','c')
    I['axle']=R(5,9,8,30,3)+R(35,9,8,30,3)+R(13,21,22,6,0,'k')
    I['hub']=C(24,24,19)+C(24,24,8,'k')+C(24,24,3)+P('M24 16V5M24 32V43M16 24H5M32 24H43')
    I['sleeve#1']=P('M8 14H40V34H8ZM8 19H40M8 29H40')+P('M3 24H45','c')
    I['collar#1']=P('M3 19H45V29H3Z')+R(18,11,12,26,1,'k')
    I['shoulder#1']=P('M4 17H24V31H4ZM24 9H44V39H24Z')+P('M24 9V17M24 31V39','a')
    I['crank']=C(12,34,7)+C(12,34,2.5)+P('M17 29L33 13M21 35L37 19')+C(36,14,6)+rot(12,34,14,-100,-10)
    I['eccentric shaft']=C(24,24,18)+C(30,24,6,'k')+P('M24 4V44M4 24H44','c')
    def brg(cx=24,cy=24): return C(cx,cy,19)+C(cx,cy,15.5)+C(cx,cy,8.5)+C(cx,cy,5.5)
    def balls(k,r,R0): return ''.join(C(n(24+R0*math.cos(2*math.pi*i/k)),n(24+R0*math.sin(2*math.pi*i/k)),r,'k') for i in range(k))
    I['bearing']=I['ball bearing']=brg()+balls(8,3.2,12)
    I['roller bearing']=C(24,24,19)+C(24,24,6)+R(6,6,0,0)[:0]+''.join(f'<rect class="k" x="21" y="7" width="6" height="9" transform="rotate({i*45} 24 24)"/>' for i in range(8))
    I['thrust bearing']=R(6,12,36,6)+R(6,30,36,6)+C(12,24,5,'k')+C(24,24,5,'k')+C(36,24,5,'k')+arr(24,1,24,10)
    I['air bearing']=R(8,10,32,12)+R(4,32,40,8)+P('M13 27H17M22 27H26M31 27H35','a')
    I['bushing']=C(24,24,18)+C(24,24,12,'k')+C(24,24,8.5)
    I['bearing seat']=P('M5 40H43V34H36A13 13 0 1 0 12 34H5Z')+C(24,26,7,'a')
    # 齒輪
    I['gear#1']=I['spur gear']=P(gear(24,24,20,12,4.5))+C(24,24,6)
    I['pinion']=P(gear(31,16,15,16,3))+C(31,16,4)+P(gear(12.5,34,9.5,8,3.2),'k')
    I['helical gear']=R(12,5,24,38,1)+P('M12 13L36 5M12 21L36 13M12 29L36 21M12 37L36 29M16 43L36 37M4 20H12M4 28H12M36 20H44M36 28H44')
    I['bevel gear']=P('M8 34L18 20H30L40 34ZM12 34L20 20M18 34L22 20M24 34V20M30 34L26 20M36 34L28 20M19 34V43H29V34')
    I['worm gear']=C(24,32,13)+P(gear(24,32,14,16,2.5))+C(24,32,4)+R(5,6,38,10,3,'k')+P('M11 16L15 6M18 16L22 6M25 16L29 6M32 16L36 6')
    I['planetary gear']=C(24,24,20)+P(gear(24,24,7.5,8,2),'k')+''.join(P(gear(24+12*math.cos(a),24+12*math.sin(a),5.8,8,1.7)) for a in (-math.pi/2,math.pi/6,5*math.pi/6))
    I['gear tooth']=P('M3 38Q8 36 12 35L16 14H32L36 35Q40 36 45 38')+P('M12 35L16 14H32L36 35','a')
    I['gearbox']=R(9,10,30,28,2)+P(gear(19,24,7,8,2))+P(gear(31,24,5.5,6,2))+P('M2 21H9M2 27H9M39 21H46M39 27H46')
    I['gear ratio']=P(gear(15,27,12,14,2.5))+P(gear(34.5,21,8,9,2.5),'k')+rot(34.5,21,12,-140,-20)
    I['rack#1']=P('M3 36V22H7L9 15H13L15 22H20L22 15H26L28 22H33L35 15H39L41 22H45V36Z')
    I['rack and pinion']=P(gear(24,16,13,11,3.5))+C(24,16,3)+P('M3 42V34H7L9 28H13L15 34H20L22 28H26L28 34H33L35 28H39L41 34H45V42Z','k')
    I['backlash#1']=P('M4 6H44M10 6L15 24H21L26 6')+P('M30 42L25 27H36L41 42M4 42H44')+arr(21,33,28,33)+P('M21 15H27','t')
    # 皮帶鏈條
    I['belt#1']=I['tension'] if 'tension' in I else C(13,24,9)+C(37,24,5)+P('M12 14L37.5 18M12 34L37.5 30','a')+P('M12 14A10 10 0 0 0 12 34M37.5 18A6 6 0 0 1 37.5 30','a')+C(13,24,2)+C(37,24,1.5)
    I['pulley']=P('M12 5H18L20 13H28L30 5H36V43H30L28 35H20L18 43H12ZM20 13V35M28 13V35')+P('M4 24H44','c')
    I['chain']=''.join(R(x,19,16,10,5) for x in (2,16,30))+C(16.5,24,1.5,'k')+C(31,24,1.5,'k')
    I['sprocket']=P(poly(24,24,1,3))[:0]+P('M'+'L'.join(f'{n(24+q*math.cos(2*math.pi*(i+f)/11))} {n(24+q*math.sin(2*math.pi*(i+f)/11))}' for i in range(11) for f,q in ((-.3,15),(-.06,20),(.06,20),(.3,15)))+'Z')+C(24,24,6)+C(24,24,10.5,'t')
    I['roller']=P('M10 14V34M38 14V34')+'<ellipse cx="38" cy="24" rx="4" ry="10"/>'+P('M10 14H38M10 34H38M10 14A4 10 0 0 0 10 34M2 24H6M42 24H46')
    I['conveyor']=C(10,33,6)+C(38,33,6)+P('M10 27H38M10 39H38')+R(17,13,14,14,0,'k')+arr(34,8,45,8)
    # 聯軸器等
    I['coupling']=P('M2 20H12V28H2M46 20H36V28H46')+R(12,11,10,26)+R(26,11,10,26)+P('M22 17H26M22 24H26M22 31H26','a')
    I['universal joint']=P('M3 19H12L20 12M3 29H12L20 36M20 12V36')+P('M45 7L35 14L28 13M47 15L39 22L32 36M28 13L32 36')+C(24,24,4,'k')
    I['clutch']=P('M2 21H14V27H2ZM46 21H34V27H46Z')+R(14,8,6,32,1)+R(28,8,6,32,1)+arr(20,24,27,24,both=1,h=3)
    I['brake']=C(22,24,17)+C(22,24,5)+P('M33 12H43V36H33','a')+P('M36 16V32','a')
    I['flywheel']=C(24,24,20)+C(24,24,14)+C(24,24,5)+P('M24 10V19M24 29V38M10 24H19M29 24H38')
    # 機構
    I['lever']=P('M4 22L44 14')+P('M18 40L24 19L30 40Z','k')+arr(42,3,42,12)+R(4,12,8,8)
    I['linkage']=P('M4 42H44','t')+P('M10 40L16 16L38 10L40 40')+''.join(C(x,y,3,'k') for x,y in ((10,40),(16,16),(38,10),(40,40)))
    I['cam']=P('M14 32A11 11 0 1 0 31 25L24 7Q21 4 19 8L13 25')[:0]+P('M12 26Q11 41 24 42Q37 41 36 26Q34 14 28 12Q24 10 20 12Q14 14 12 26Z')+C(24,31,3,'k')+P('M20 8H28V1M20 8V1','a')
    I['joint#0']=''
    I['hinge']=P('M22 8H6V40H22M26 8H42V40H26')+R(21,8,6,8)+R(21,16,6,8,0,'k')+R(21,24,6,8)+R(21,32,6,8,0,'k')+C(12,16,1.5)+C(12,32,1.5)+C(36,16,1.5)+C(36,32,1.5)
    I['articulated']=P('M8 42H22M15 42V32L24 14L40 20V28')+C(15,31,3.5,'k')+C(24,14,3.5,'k')+C(40,20,3,'k')+P('M36 28H44M36 28V33M44 28V33')
    I['flexure']=P('M5 8H43V16H5ZM5 34H43V42H5Z')+P('M12 16Q9 25 12 34M36 16Q33 25 36 34','a')
    # 直線
    I['linear guide']=P('M3 34H45V41H3Z')+P('M14 20H34V34H14Z','k')+arr(12,12,36,12,both=1)
    I['ball screw']=R(2,20,44,8)+P('M6 28L10 20M12 28L16 20M34 28L38 20M40 28L44 20')+R(17,12,14,24,1)+C(20.5,18,2,'k')+C(27.5,18,2,'k')+C(20.5,30,2,'k')+C(27.5,30,2,'k')
    I['lead screw']=R(2,19,44,10)+P('M4 29L8 19M10 29L14 19M34 29L38 19M40 29L44 19')+R(17,12,14,24,1,'k')
    I['stroke#1']=R(4,16,24,16)+P('M16 16V32M20 16V32M20 24H32')+P('M44 21V27','t')+P('M32 21V27')+arr(32,38,44,38,both=1,h=3)
    I['linear']=arr(4,24,44,24)
    I['reciprocating']=R(16,14,16,14)+P('M4 34H44')+arr(6,41,42,41,both=1)
    # 旋轉
    I['rotate']=I['rotation']=C(24,24,4,'k')+rot(24,24,16,-160,120)
    I['revolution#1']=C(24,24,3,'k')+rot(24,24,17,-85,262)
    I['indexing table']=C(24,24,20)+''.join(R(n(24+13*math.cos(a)-3),n(24+13*math.sin(a)-3),6,6,0,'k') for a in [i*math.pi/3 for i in range(6)])+C(24,24,3)
    # 結構
    I['frame']=P('M7 6H41V42H7ZM14 13H34V35H14Z')
    I['base#1']=P('M4 34H44V42H4Z','k')+R(14,10,20,24)
    I['column#1']=P('M14 6H34V11H14ZM14 37H34V42H14ZM18 11V37M30 11V37')
    I['beam#1']=P('M4 12L30 6L44 12L18 18ZM4 12V16L9 17.5V30L4 31V35L18 41V37L13 35V19.5M18 18V22L13 20.5')[:0]+P('M12 8H36V14H27V34H36V40H12V34H21V14H12Z')
    I['bracket']=P('M9 6H16V34H42V41H9Z')+P('M16 20L30 34')+C(12.5,14,1.3)+C(35,37.5,1.3)
    I['gantry']=P('M6 42V10H42V42M12 42V16H36V42M3 42H15M33 42H45')+R(20,8,8,14,0,'k')
    I['cantilever']=P('M8 6V42','b')+P('M3 12L8 8M3 20L8 16M3 28L8 24M3 36L8 32M3 44L8 40','t')+R(8,20,34,7)+arr(39,6,39,18)
    I['support#1']=P('M4 14H44V20H4Z')+P('M12 20L6 34H18ZM36 20L30 34H42Z','k')+P('M3 38H45')
    I['flange']=C(24,24,20)+C(24,24,8)+''.join(C(n(24+14*math.cos(a)),n(24+14*math.sin(a)),2.2,'k') for a in [math.pi/6+i*math.pi/3 for i in range(6)])
    I['gusset']=P('M8 5H14V36H43V42H8Z')+P('M14 14L36 36H14Z','k')
    I['tie rod']=R(4,8,7,32)+R(37,8,7,32)+P('M1 14H47M1 34H47','a')
    I['foundation']=R(16,6,16,18)+P('M10 24H38V31H44V42H4V31H10Z','k')
    # 板與殼
    I['plate#1']=P('M4 28L18 14H44L30 28ZM4 28V33H30V28M30 33L44 19V14')
    I['sheet metal']=P('M4 34L14 18H30L36 8H44L36 24H22L12 40Z')[:0]+P('M4 36H18L30 20H44M4 38.5H19L31 22.5H44M4 36V38.5M44 20V22.5')+P('M4 36L10 26','t')
    I['housing#1']=P('M6 40H42M10 40V18Q10 8 24 8Q38 8 38 18V40')+C(24,24,8)+C(24,24,4,'t')
    I['enclosure']=R(8,6,32,36,2)+R(15,12,18,13)+P('M33 31V36')
    I['cover#1']=P('M10 24H38V42H10Z')+P('M7 14H41V20H7ZM20 14V10H28V14','a')
    I['panel#1']=R(6,8,36,32,2)+C(10.5,12.5,1.3)+C(37.5,12.5,1.3)+C(10.5,35.5,1.3)+C(37.5,35.5,1.3)
    I['end cap']=P('M4 14H30V34H4M4 14V34')+P('M34 11H42V37H34V31H38M34 11V17H38V31','a')
    # 防護
    I['guard']=C(24,30,11)+P('M8 30A16 16 0 0 1 40 30M5 30A19 19 0 0 1 43 30M5 30H8M40 30H43','a')+P('M24 22V30L30 33')
    I['stopper']=I['hard stop']=P('M3 38H45')+R(33,18,8,20,0,'k')+R(6,24,14,14)+arr(21,31,31,31)
    I['damper']=P('M24 3V18M14 18H34M10 12V32H38V12M24 32V45')
    I['counterweight']=P('M4 16H44M24 16V42M16 42H32')+R(5,16,10,14,0,'k')+C(40,23,5)+P('M40 16V18')
    # 彈簧
    I['spring#1']=P('M12 5H36L12 12L36 17L12 24L36 29L12 36L36 41H12')
    I['torsion spring']=C(24,22,10)+C(24,22,7)+P('M14 22V44M31 28L43 40')
    I['disc spring']=P('M4 30L18 18H30L44 30M4 33L18 21H30L44 33M4 30V33M44 30V33M18 18V21M30 18V21')
    I['compression']=R(15,16,18,16)+arr(24,3,24,14)+arr(24,45,24,34)
    I['torsion']=R(12,18,24,12)+P('M12 24L36 18M12 30L36 24','t')+rot(8,24,9,60,-60)+rot(40,24,9,240,120)
    I['tension']=R(15,18,18,12)+arr(13,24,2,24)+arr(35,24,46,24)
    # 把手等
    I['handle#1']=P('M6 34H14M34 34H42M10 34V20Q10 14 16 14H32Q38 14 38 20V34','b')
    I['knob']=P(gear(24,24,18,14,2))+C(24,24,11)+P('M24 13V20','a')
    I['dial#2']=C(24,24,19)+P('M24 24L34 14','a')+P('M24 7V11M41 24H37M7 24H11M12 12L15 15M36 12L33 15M12 36L15 33')+C(24,24,2,'k')
    I['wheel']=C(24,24,20)+C(24,24,14)+C(24,24,3,'k')
    I['caster']=P('M12 6H36V11H12ZM18 11L15 33H21L30 11')+C(18,34,9)+C(18,34,2,'k')
    I['rack#2']=P('M8 5V43M40 5V43M8 12H40M8 24H40M8 36H40')+R(12,17,8,7,0,'k')+R(26,15,9,9)+R(16,29,12,7)
    I['nameplate']=R(4,12,40,24,2)+C(8,16,1)+C(40,16,1)+C(8,32,1)+C(40,32,1)+P('M13 20H35M13 25H35M13 30H26','t')
    # 潤滑密封
    I['lubricate']=I['lubricant']=P('M24 5Q36 20 36 29A12 12 0 0 1 12 29Q12 20 24 5Z','k')
    I['grease fitting']=P('M18 26H30V32H18ZM20 32V43H28V32M20 26L18 20H30L28 26')+C(24,14,6)+C(24,14,1.5,'k')
    I['oil seal']=C(24,24,20)+C(24,24,16,'t')+C(24,24,11,'a')+C(24,24,8)
    I['O-ring']=C(24,24,17,'o')
    # 液氣壓
    I['pump']=C(24,24,16)+P('M24 8L34 20H14Z','k')+P('M24 8V2M24 40V46')
    I['cylinder#1']=R(4,14,28,20,2)+P('M14 14V34M18 14V34','a')+P('M18 22H44V26H18')
    I['piston']=P('M10 6V42M38 6V42','t')+P('M12 12H36V26H12ZM12 16H36M12 20H36')+P('M21 26L20 42H28L27 26','a')
    I['valve']=P('M6 22L24 31L6 40ZM42 22L24 31L42 40Z')+P('M24 31V14M14 12H34','a')
    I['leak']=P('M4 10H44M4 20H22M27 20H44')+P('M24.5 25Q29 32 29 35A4.5 4.5 0 0 1 20 35Q20 32 24.5 25Z','k')
    # 動力
    I['motor']=R(6,13,28,22,3)+P('M12 13V35M18 13V35M24 13V35M34 22H45V26H34M10 35V40H30V35')
    I['linear encoder']=R(3,30,42,8)+P('M7 30V34M11 30V34M15 30V34M19 30V34M23 30V34M27 30V34M31 30V34M35 30V34M39 30V34M43 30V34','t')+R(16,12,16,14,1,'k')
    # 力
    I['force']=R(24,14,18,20)+arr(3,24,22,24)
    I['torque']=C(24,24,7)+C(24,24,2,'k')+rot(24,24,17,-150,60)
    I['weight']=P('M14 18H34L40 42H8Z','k')+C(24,12,5)
    I['gravity']=C(24,10,6,'k')+arr(24,20,24,38)+P('M6 43H42')
    I['load#1']=P('M6 30H42V35H6ZM12 35L8 43H16ZM36 35L32 43H40Z')+''.join(arr(x,10,x,27,h=3.5) for x in (12,24,36))
    I['thrust']=R(4,18,30,12)+arr(34,24,46,24)+P('M10 18V30M16 18V30','t')
    # 應力
    I['tensile']=I['tension']
    I['shear']=P('M6 13H34V23H6ZM14 25H42V35H14Z')+arr(36,18,46,18)+arr(12,30,2,30)
    I['bending']=P('M4 16Q24 36 44 16M4 23Q24 43 44 23M4 16V23M44 16V23')+arr(24,4,24,22)
    I['bending moment']=R(12,20,24,8)+rot(12,24,9,120,240)+rot(36,24,9,60,-60)
    I['deflection']=P('M4 16H44','c')+P('M4 16Q24 36 44 16')+arr(24,16,24,26,h=3)
    I['deformation']=R(6,12,14,24,0,'t')+arr(22,24,29,24,h=3)+P('M33 15Q28 24 33 33H43Q48 24 43 15Z')
    I['buckling']=P('M20 42Q36 26 20 10M26 42Q42 26 26 10','')+P('M14 10H32M14 42H32')+arr(23,1,23,8,h=3)
    I['crack']=R(6,8,36,32)+P('M26 8L21 16L28 22L22 30','a')
    I['fracture#1']=P('M4 16H22L18 21L23 26L19 32H4ZM44 16H29L25 21L30 26L26 32H44Z')
    # 振動
    I['vibration']=R(16,14,16,20)+P('M11 14Q7 24 11 34M37 14Q41 24 37 34M6 17Q3 24 6 31M42 17Q45 24 42 31','a')
    I['resonance']=P('M4 40H44M4 40V6','t')+P('M4 36Q18 36 22 12Q24 6 26 12Q30 36 44 36','a')
    I['balance#2']=P('M6 20H42M24 20L18 40H30Z')+R(8,10,8,10,0,'k')+R(32,10,8,10,0,'k')
    I['displacement#2']=R(4,14,13,16,0,'t')+R(31,14,13,16)+arr(10,38,38,38)
    # 方向
    I['axis']=P('M14 14H34V34H14Z')+P('M24 2V46','c')
    I['axial']=R(8,17,32,14)+P('M2 24H46','c')+arr(14,9,34,9)
    I['radial']=C(24,24,9)+''.join(arr(n(24+10*math.cos(a)) if 0 else round(24+11*math.cos(a),1),round(24+11*math.sin(a),1),round(24+20*math.cos(a),1),round(24+20*math.sin(a),1),h=3) for a in [i*math.pi/3 for i in range(6)])
    I['parallel']=P('M8 34L30 8M18 40L40 14','b')
    I['perpendicular']=P('M24 6V38M6 38H42','b')+P('M24 31H31V38','a')
    I['concentric']=C(24,24,19)+C(24,24,9)+P('M24 1V47M1 24H47','c')
    I['eccentric#1']=C(24,24,19)+C(30,24,9)+P('M24 1V47M1 24H47','c')+P('M30 12V36','a')
    I['align']=R(3,17,17,14)+R(28,17,17,14)+P('M1 24H47','c')
    I['misalignment']=R(3,13,17,14)+R(28,21,17,14)+P('M1 20H24M24 28H47','c')
    I['level#1']=R(3,17,42,14,2)+R(16,20,16,8,4)+C(24,24,2.5,'k')+P('M20 20V28M28 20V28','t')
    I['clearance']=P('M4 8H44V16H4ZM4 30H44V40H4Z')+arr(24,16,24,30,both=1,h=3)
    I['runout']=C(22,26,15)+C(24.5,25,15,'t')+C(22,26,2,'k')+rot(22,26,20,-70,10)
    # 配合
    def fit(g): return P(f'M6 6H{16-g}V42H6ZM{32+g} 6H42V42H{32+g}Z')+hat(6,6,10-g,36)+hat(32+g,6,10-g,36)
    I['clearance fit']=fit(1)+R(19,2,10,44,0,'k')
    I['press fit']=I['interference fit']=fit(0)+R(16,2,16,44,0,'k')+arr(8,24,15,24,h=3)[:0]
    # 尺寸
    I['length']=R(5,14,38,12)+P('M5 29V40M43 29V40','t')+arr(5,36,43,36,both=1)
    I['width']=P('M8 30L20 12H42L30 30Z')+P('M8 33V41M30 33V41','t')+arr(8,38,30,38,both=1)
    I['height']=R(18,6,24,36)+P('M4 6H15M4 42H15','t')+arr(9,6,9,42,both=1)
    I['depth']=P('M4 10H14V36H34V10H44V44H4Z')+arr(24,10,24,35)+P('M14 10H34','c')
    I['thickness']=P('M4 19H44V29H4Z')+arr(24,6,24,18,h=3)+arr(24,42,24,30,h=3)
    I['diameter']=C(24,24,18)+arr(6,24,42,24,both=1)
    I['radius']=C(24,24,18)+C(24,24,1.5,'k')+arr(24,24,37,11)
    I['angle']=P('M42 38H6L32 8','b')+P('M22 38A16 16 0 0 0 16.5 26','a')
    I['volume#2']=P('M8 16L24 7L40 16V34L24 43L8 34ZM8 16L24 25L40 16M24 25V43')
    I['dimension']=R(12,14,24,18)+P('M12 35V44M36 35V44','t')+arr(12,41,36,41,both=1)
    # 孔槽
    def blk(cut,hl): return P(cut)+hl
    I['hole']=R(6,8,36,32,1)+C(24,24,8,'a')
    I['through hole#1']=P('M4 10H17V38H4ZM31 10H44V38H31Z')+hat(4,10,13,28)+hat(31,10,13,28)+P('M17 10V38M31 10V38','a')+P('M24 5V43','c')
    I['blind hole']=P('M4 8H17V27L24 32L31 27V8H44V42H4Z')+P('M17 8V27L24 32L31 27V8','a')+P('M24 3V36','c')+P('M8 38L12 34M20 40L25 35M34 40L40 34M8 26L13 21M35 24L40 19','t')
    I['tapped hole']=P('M4 8H17V38H4ZM31 8H44V38H31Z')+P('M17 8L20 11L17 14L20 17L17 20L20 23L17 26L20 29L17 32L20 35L17 38M31 8L28 11L31 14L28 17L31 20L28 23L31 26L28 29L31 32L28 35L31 38','a')
    I['groove']=P('M4 16H18V22H30V16H44V34H30V28H18V34H4Z')+P('M18 16V22H30V16M18 34V28H30V34','a')
    I['slot']=R(4,12,40,24,1)+R(12,19,24,10,5,'a')
    I['notch']=P('M5 12H18L24 26L30 12H43V40H5Z')+P('M18 12L24 26L30 12','a')
    I['recess#1']=P('M4 14H14V24H34V14H44V40H4Z')+P('M14 14V24H34V14','a')
    I['chamfer']=P('M8 40V18L18 8H40V40Z')+P('M8 18L18 8','a')
    # 加工
    I['weld']=P('M4 36H44V42H4ZM21 8H27V36H21Z')+P('M27 27Q36 27 36 36H27ZM21 27Q12 27 12 36H21Z','k')
    I['bend']=P('M8 6V32Q8 40 16 40H42M16 6V28Q16 32 20 32H42M8 6H16M42 32V40')
    I['press#2']=P('M8 5H40V13H8ZM8 38H40V44H8ZM11 13V38M37 13V38')+P('M17 13V24H31V13','a')+R(18,32,12,6,0,'k')
    I['roughness']=P('M4 26L8 18L12 27L16 20L20 28L24 17L28 25L32 19L36 28L40 20L44 26','a')+P('M4 26V40H44V26')
    I['expansion#2']=R(16,16,16,16)+arr(24,14,24,4)+arr(24,34,24,44)+arr(14,24,4,24)+arr(34,24,44,24)
    I['thermal expansion']=R(6,20,24,10)+R(30,20,8,10,0,'t')+arr(8,38,38,38)+P('M14 6Q11 10 14 13M22 6Q19 10 22 13','a')
    I['stack-up']=R(6,14,8,20)+R(14,14,12,20)+R(26,14,7,20)+R(33,14,9,20)+P('M6 37V44M42 37V44','t')+arr(6,41,42,41,both=1,h=3)
    I['jam#1']=P('M4 34H44M4 12H22L28 18M44 12H34L30 16')+R(12,20,12,12,0,'k')+R(24,18,12,12,0,'k')
    emo={'engineer':'👷','fatigue':'','3D printing':'','drawing':'📐','sketch':'✏️','rust':'','heat':'🔥','repair':'🔧','speed':'','overheat':'🥵','standard':'','granite':'🪨','plastic':'','magnet':''}
    for k,v in emo.items():
        if v and k not in ('repair','overheat','granite','drawing'): I[k]=v

    I['universal joint']=P('M2 20H10V28H2M10 20L17 11H27V17M10 28L17 37H27V31')+'<g transform="rotate(-22 24 24)">'+P('M46 20H40V28H46M40 21H20V27H40')+'</g>'+C(24,24,3.5,'k')
    I['backlash#1']=P('M3 38H7L10 20H17L20 38H28L31 20H38L41 38H45')+P('M19 6L22 32H25.500L28.500 6M8 6H40','')+arr(27,24,30.5,24,h=3)+P('M23.5 38V44','t')
    I['torsion']=R(12,17,24,14)+P('M12 26L22 17M16 31L32 17M26 31L36 22','t')+rot(10,24,8,100,260)+rot(38,24,8,-80,80)
    I['screwdriver']='<g transform="rotate(45 24 24)">'+R(19,-2,10,20,3,'k')+P('M24 18V39M21 39H27L26 47H22Z')+'</g>'
    I['guard']=P(gear(24,30,11,9,3))+C(24,30,3)+P('M6 31A18 18 0 0 1 42 31','a')+P('M3 31H9M39 31H45','a')
    save('mech')
