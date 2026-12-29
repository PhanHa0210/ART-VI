"""Historical V13 example composition. Recheck clinical sources/prices before publication."""
from motion import *
from counters import *
import paper as paper12
def tx(t,on,label,x,y,w,h,ink=K,k='r',align='left',frames=10):
 return print_text(label,x,y,w,h,ink,k,align,t=t,on=on,frames=frames,mode='word')
def fmt(n):return f'{n:,}'.replace(',','.')+' đ'
def running(t,on,n,y=1031):
 z=R(95,y,530,73,K)+tx(t,on+.02,'TẠM TÍNH',111,y+17,184,36,Y)
 z+=T(fmt(n),307,y+15,299,42,Y,'r','right')
 return pop(z,t,on,360,y+36)
def amount(t,labelon,on,label,n,y=568,fill=K,ink=Y):
 z=R(106,y,508,138,fill)+tx(t,labelon+.02,label,123,y+12,474,30,ink,'r','center')
 z+=money(n,123,y+52,474,68,ink,t,on,'r','center')
 return pop(z,t,labelon,360,y+69)
def unit(t,on,n,label,y=329):
 z=shadowcard(95,y,530,102,W)+tx(t,on+.02,label,113,y+10,494,29,K,'s')
 z+=tx(t,on+.08,fmt(n),113,y+47,494,41,K,'r','right')
 return pop(z,t,on,360,y+51)
def qty(t,on,n,y=452):
 z=shadowcard(95,y,530,76,W)+tx(t,on+.02,'Số lượt trong ví dụ',113,y+17,300,37,K,'s')
 z+=tx(t,on+.08,'× '+str(n),438,y+12,171,42,K,'r','right')
 return pop(z,t,on,360,y+38)
def formula(t,c,title,width,price,n,subtotal,desc,ico,palette,note,run,footer_y=1031):
 s=bg(palette)+chapter10(title,width,t)
 # If count is mentioned first, preserve chronological reading order.
 if c['unit']<=c['count']:
  s+=unit(t,c['unit'],price,desc)+qty(t,c['count'],n)
 else:
  s+=qty(t,c['count'],n,y=329)+unit(t,c['unit'],price,desc,y=423)
 s+=amount(t,c.get('total_label',max(c['count'],c['unit'],c['total']-.35)),c['total'],'THÀNH TIỀN',subtotal)
 s+=baseline()+icon(ico,t,tuple(c[k] for k in ('unit','count','total')))
 s+=tx(t,c['total']+RAMP,note,95,974,530,25,K,'s','center')
 s+=running(t,c['total']+RAMP,run,y=footer_y)
 return s
def scope13(t,d,a,c):
 s=bg(W)+chapter10('SỐ LƯỢT KHÁM',358,t)
 lo=c.get('guideline_label',.03)
 z=R(106,345,508,162,K)+tx(t,lo,'BỘ Y TẾ KHUYẾN CÁO',123,362,474,30,Y,'r','center')
 z+=amount10('6–8 LƯỢT',123,410,474,66,Y,t,c['guideline'],'r','center')
 s+=pop(z,t,lo,360,426)
 s+=tx(t,c.get('lowrisk',c['guideline']+.8),'Thai kỳ nguy cơ thấp',106,545,508,38,K,'r','center')
 s+=total10(616,'VÍ DỤ Ở HÀ NỘI','10 LƯỢT',t,c['example'],PINK,K)
 s+=baseline()+icon('calendar',t,(c['guideline'],c['example']))
 s+=tx(t,c.get('week40',c['example']+.4),'Ví dụ dự trù, không phải lịch cố định',95,974,530,29,K,'s','center')
 return s
def fees13(t,d,a,c):return formula(t,c,'1. TIỀN KHÁM',332,320000,10,3200000,'Bình quân mỗi lượt khám','calendar',Y,'Giá dự trù theo các bảng giá tham khảo',3200000)
def scan13(t,d,a,c):return formula(t,c,'2. SIÊU ÂM',304,390000,7,2730000,'Chi phí trung bình mỗi lượt','ultrasound','#F067CA','Số lần tùy chỉ định bác sĩ',5930000)
def line_item(y,label,sub,n,t,labon,on):
 z=shadowcard(95,y,530,122,W)+tx(t,labon+.02,label,111,y+9,496,36)
 z+=tx(t,labon+.12,sub,111,y+49,221,27,K,'s')
 z+=money(n,354,y+51,254,56,K,t,on,'r','right')
 return pop(z,t,labon,360,y+61)
def blood13(t,d,a,c):
 s=bg(W)+chapter10('3. XÉT NGHIỆM MÁU',466,t)
 on=c['blood_label'];z=shadowcard(95,315,530,213,W)
 z+=tx(t,on+.02,'Máu đầu thai kỳ',113,327,494,40)
 z+=money(1200000,113,373,494,61,K,t,c['blood_total'],'r','right')
 z+=tx(t,c.get('details',c['blood_total']+.15),'CTM • Nhóm máu/Rh • HIV • Giang mai',113,448,494,28,K,'s')
 z+=tx(t,c.get('details',c['blood_total']+.15)+.12,'HBsAg • Glucose',113,484,494,27,K,'s')
 s+=pop(z,t,on,360,421)
 s+=line_item(548,'Công thức máu lặp lại','170.000 đ × 1',170000,t,c['repeat_label'],c['repeat_total'])
 s+=line_item(690,'Nghiệm pháp đường huyết','270.000 đ × 1',270000,t,c['ogtt_label'],c['ogtt_total'])
 s+=amount(t,max(c['ogtt_total'],c['total']-.30),c['total'],'CỘNG XÉT NGHIỆM MÁU',1640000,y=840)
 s+=running(t,c['total']+RAMP,7570000,y=1013)
 return s
def urine13(t,d,a,c):return formula(t,c,'4. XÉT NGHIỆM NƯỚC TIỂU',480,120000,10,1200000,'Chi phí mỗi lượt','tube',W,'Tính riêng trong ví dụ này',8770000)
def conditional_item(y,label,price,n,subtotal,t,labon,uniton,counton,totalon):
 z=shadowcard(95,y,530,166,W)+tx(t,labon+.02,label,113,y+12,494,36)
 if uniton<=counton:
  z+=tx(t,uniton,fmt(price),113,y+57,262,31,K,'s')
  z+=tx(t,counton,'× '+str(n),403,y+55,205,32,K,'s','right')
 else:
  z+=tx(t,counton,str(n)+' lần',113,y+57,190,31,K,'s')
  z+=tx(t,uniton,'× '+fmt(price),330,y+55,278,32,K,'s','right')
 z+=money(subtotal,113,y+95,494,61,K,t,totalon,'r','right')
 return pop(z,t,labon,360,y+83)
def late13(t,d,a,c):
 s=bg(Y)+chapter10('5. CUỐI THAI KỲ',386,t)
 s+=conditional_item(340,'Monitor nếu được chỉ định',320000,4,1280000,t,c['monitor_label'],c.get('monitor_unit',c['monitor_label']+.35),c.get('monitor_count',c['monitor_total']-.45),c['monitor_total'])
 s+=conditional_item(552,'Liên cầu B (GBS) nếu làm',350000,1,350000,t,c['gbs_label'],c.get('gbs_unit',c['gbs_total']),c.get('gbs_count',c['gbs_label']+.35),c['gbs_total'])
 s+=baseline()+icon('calendar',t,(c['monitor_label'],c['gbs_label']))
 s+=tx(t,c['gbs_total']+RAMP,'Đo tim thai/cơn gò theo chỉ định bác sĩ',95,974,530,27,K,'s','center')
 s+=running(t,c['gbs_total']+RAMP,10400000)
 return s
def tetanus13(t,d,a,c):
 s=formula(t,c,'6. TIÊM UỐN VÁN (TT)',456,170000,2,340000,'Chi phí mỗi mũi','calendar','#F067CA','Nếu chỉ định 2 mũi, tùy tiền sử tiêm',10740000,footer_y=1055)
 s+=tx(t,c.get('type_note',c['total']+RAMP),'Vắc xin 3 trong 1 có giá khác',95,1004,530,25,K,'s','center')
 return s
def nipt13(t,d,a,c):
 s=bg(W)+chapter10('7. SÀNG LỌC NIPT',416,t)
 s+=tx(t,c['nipt_label'],'Khoản dự trù theo gói mẹ lựa chọn',95,342,530,37)
 s+=amount(t,c['nipt_label'],c['total'],'NIPT',5000000,y=447)
 s+=baseline()+icon('tube',t,(c['nipt_label'],c['total']))
 s+=tx(t,c.get('condition',c['total']+RAMP),'Tùy loại gói xét nghiệm, không phải giá cố định',95,974,530,27,K,'s','center')
 s+=running(t,c['total']+RAMP,15740000)
 return s
def chart13(t,d,a,c):
 s=bg(K)+tag10(95,145,530,80,'TỔNG CHI PHÍ DỰ TRÙ',W,K,'a',t=t,on=0)
 s+=tx(t,0,'Ví dụ 10 lượt khám tại Hà Nội, có NIPT',95,242,530,31,W,'s')
 lo=c.get('base_label',c['total']);on=c['total']
 z=R(95,294,530,155,W)+tx(t,lo+.02,'TỔNG DỰ TRÙ TRƯỚC SINH',113,306,494,30,K,'r','center')
 z+=money(15740000,111,353,498,78,K,t,on,'r','center')
 for x in range(111,614,24):z+=line(x,445,x+11,445,'#B6B2A7',2)
 s+=pop(z,t,lo,360,370)
 groups=[('Khám',3200000,GREEN),('Siêu âm',2730000,'#F6DE3C'),('Xét nghiệm',2840000,'#F167CF'),('Cuối thai kỳ',1630000,'#2864CE'),('Tiêm uốn ván',340000,W),('NIPT',5000000,'#F2A24A')]
 total=sum(n for _,n,_ in groups);assert total==15740000
 start=c.get('breakdown',on);value=counter(total,t-start);x=95;scale=530/total
 for j,(label,n,color) in enumerate(groups):
  left=sum(a[1] for a in groups[:j]);shown=max(0,min(n,(value or 0)-left))
  if shown:s+=R(x+left*scale,500,shown*scale,75,color)
  entry=start+.12+j*.15
  if t>=entry:
   xx=95+(j%2)*272;yy=610+(j//2)*101
   s+=pop(R(xx,yy+6,16,30,color)+tx(t,entry,label,xx+27,yy,215,30,W,'s')+tx(t,entry+.10,fmt(n),xx+27,yy+37,215,40,W,'r'),t,entry,xx+120,yy+37)
 s+=tx(t,start+RAMP,'Các khoản cộng lại thành một giỏ dự trù',95,936,530,28,W,'s','center')
 s+=tx(t,c['exclude'],'Chưa gồm tiền sinh, thuốc và khoản phát sinh',95,986,530,28,W,'s','center')
 s+=tx(t,c['exclude']+.28,'Chi phí thực tế tùy chỉ định và cơ sở khám',95,1027,530,27,W,'s','center')
 return s
REQUIRED=[('line1','line2','line3'),('guideline','example'),('unit','count','total'),('unit','count','total'),('blood_label','blood_total','repeat_label','repeat_total','ogtt_label','ogtt_total','total'),('unit','count','total'),('monitor_label','monitor_total','gbs_label','gbs_total'),('unit','count','total'),('nipt_label','total'),('base_label','total','exclude')]
FUN=(hook10,scope13,fees13,scan13,blood13,urine13,late13,tetanus13,nipt13,chart13)
def frame(i,t,d,a,c):
 if any(k not in c for k in REQUIRED[i]):raise KeyError(f'V13 missing event keys scene {i+1}')
 return paper12.apply(FUN[i](t,d,a,c))
