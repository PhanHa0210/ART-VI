"""ART original vector icons, local 0–100 coordinate system."""
import math
INK='#201C20';CREAM='#FFF3DC';PINK='#F966D1';BLUE='#2864C7'
GREEN='#16BD62';YELLOW='#F8E103';PAPER='#F3EFE8'
def num(x):return f'{float(x):.4f}'.rstrip('0').rstrip('.')
def prop(name,x,y,size,t=0):
    """Clean vector icons. No copied reference art or tiny labels. size is square side."""
    name=str(name).lower();name={'scan':'ultrasound','test':'tube','money':'wallet','jar':'savings','calc':'calculator'}.get(name,name)
    s=float(size)
    if not math.isfinite(s) or s<=0:raise ValueError('positive prop size required')
    def R(x,y,w,h,fill,rx=3,sw=2.4):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
    def C(x,y,r,fill,sw=2.1):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
    def P(d,fill='none',sw=2.5):
        return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
    if name=='calendar':
        body=R(14,17,72,68,CREAM,6)+P('M20 17H80Q86 17 86 23V38H14V23Q14 17 20 17Z',PINK)+P('M31 12V25 M69 12V25','none',4)
        for j in range(2):
            for i in range(3):
                q=YELLOW if (j,i)==(0,1) else PAPER
                body+=R(23+i*19,46+j*17,12,12,q,1.5,1.9)
        body+=P('M45 52l2.8 3.7 6.5-7.2','none',2.0)
    elif name=='ultrasound':
        body=R(7,13,67,52,CREAM,5)+R(13,19,55,39,BLUE,2)
        # Stylized ultrasound field and fetal curve; not diagnostic anatomy or data.
        body+=P('M22 49Q20 31 41 25Q62 33 59 49Z','#BCD1E9',1.65)
        body+=P('M45 33C39 27 32 34 35 40C37 44 47 42 48 47','none',2.6)+C(43,35,2.5,CREAM,1.5)
        body+=R(32,65,15,13,BLUE,2)+R(22,77,36,6,CREAM,2)+P('M72 56Q92 57 87 76Q85 86 74 84','none',2.5)+R(70,70,11,17,PINK,4,2)
    elif name=='tube':
        body=P('M34 27H66V71Q66 86 50 86Q34 86 34 71Z',CREAM)+P('M36 57Q44 54 50 57T64 57V71Q64 83 50 83Q36 83 36 71Z','#ED726E',2.1)+R(30,12,40,17,BLUE,4)
        body+=P('M39 17V24 M47 17V24 M55 17V24 M63 17V24','none',1.6)+P('M41 35V48','none',1.6)
        body+=P('M58 45H63M58 52H63M58 61H63','none',1.8)
    elif name=='calculator':
        body=R(19,10,62,79,CREAM,6)+R(26,18,48,20,BLUE,3)+P('M36 27H61','none',2.2)
        for j in range(3):
            for i in range(3):
                body+=R(27+i*16,46+j*12,12,9,YELLOW if i==2 else PAPER,1.5,1.8)
    elif name=='savings':
        body=R(19,27,62,61,CREAM,9)+R(16,16,68,14,BLUE,3)+P('M37 20H63','none',2.5)
        body+=C(37,70,12,YELLOW)+C(54,65,13,YELLOW)+C(66,77,8,YELLOW)
        body+=P('M51 59L55 58V70','none',2.1)+P('M26 37V58','none',1.7)
    elif name=='wallet':
        body=R(10,26,80,55,BLUE,7)+P('M17 27L16 20Q16 17 21 17H75Q82 17 82 26Z',CREAM)
        body+=P('M89 43H69Q61 43 61 51V58Q61 66 69 66H89Z',PINK)+C(71,54,3,YELLOW)+P('M19 34H75','none',1.6)
    else:raise ValueError('unknown prop '+name)
    return f'<g transform="translate({num(x)} {num(y)}) scale({num(s/100)})" data-prop="{name}">{body}</g>'
