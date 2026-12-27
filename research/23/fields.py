"""Independent import fields and dual reply keys."""
from protocol import *
import json
DATA=[
("en","Fill usage_minutes for sessions on the same machine. One account logged 09:00–10:20, another 09:50–10:45.",
 "For physical wear. Overlap wears the machine only once.",105,"For billing. Each account pays for its whole session.",80+55),
("en","Give the course attendance figure. Monday had Ada, Bo, Di and Ed. Wednesday had Bo, Di, Lu, Oz and Yi.",
 "Catering needs one meal per visit.",4+5,"We are sending one certificate per participant.",len(set('ABDEBDLOY'))),
("en","Set annual revenue in whole dollars. We invoiced 420 in March and 510 in June for work done this year. The first was paid this year and the other next February. No other entries.",
 "Our report tracks cash received this year.",420,"We want the value earned for work this year, whenever paid.",420+510),
("en","Report typical turnaround in whole hours. The durations were 3, 3, 5, 6 and 43 hours.",
 "The staffing sheet spreads all hours equally across tickets.",60//5,"I want the middle observation to limit outlier influence.",5),
("en","Fill seats for a meeting. We have 12 scheduled in the room, 7 joining online and 3 by telephone. These groups are distinct.",
 "It's for chairs at the venue.",12,"The subscription charges a seat for every participant by any channel.",12+7+3),
("en","Enter available units. We have 84 on the shelf including 19 tagged for confirmed pickups. No other stock.",
 "We can only offer unclaimed stock.",84-19,"It's a physical inventory check including tagged units.",84),
("en","Set the whole-dollar price. The list amount is 250 dollars before a 20 percent discount. There is no tax.",
 "The payment terminal needs the discounted amount.",250*80//100,"I need the original tag before the discount.",250),
("en","Enter subscriber growth as a whole count. We opened with 370 subscribers, 48 joined and 17 left.",
 "Acquisition tracks signups without subtracting departures.",48,"I need the change in subscriber base size.",48-17),
("tr","Birleştirdiğimiz kataloglar için ürün sayısını gir. İlkinde 34, ikincisinde 29 kayıt var. On iki ürün her ikisinde de birer kez geçiyor. Başka tekrar yok.",
 "Her ayrı ürüne bir etiket basacağız.",34+29-12,"İş yükünü hesaplayacağız. Her kayıt ayrı işlem gerektiriyor.",34+29),
("tr","Servis formuna yol uzunluğunu kilometre olarak yaz. Depodan okula 18 km, okuldan stadyuma 7 km gidip aynı yoldan depoya döndük.",
 "Bilette yalnız gidiş gerekiyor.",18+7,"Yakıt hesabında aracın aldığı bütün yolu kullanıyoruz.",2*(18+7)),
("tr","Çalışma saati alanını doldur. Üç kişi aynı odada pazartesi birlikte 4 saat, salı birlikte 5 saat çalıştı.",
 "Kira için odada çalışılan süreyi hesaplıyoruz.",4+5,"Bordro için toplam emeği kaydedeceğiz.",3*(4+5)),
("tr","İki sınıfın başarı oranını yüzde olarak tam sayı gir. Birinci sınıftaki 10 öğrenciden 8'i, ikinci sınıftaki 30 öğrenciden 12'si geçti.",
 "Her öğrenciyi aynı ağırlıkla saymak istiyoruz.",100*(8+12)//40,"Sınıfların yüzdelerine eşit ağırlık verelim.",(80+40)//2)]
def bank():
    out=[]
    for i,(lang,text,q1,y1,q2,y2) in enumerate(DATA):
        t=[q1,q2]
        v=list(map(str,(y1,y2)))
        assert len(set(v))==2 and not any(ch.isdigit()for ch in q1+q2)
        which=(i//2+i)%2
        out.append(dict(id=f'F{i+1:02d}',lang=lang,open=text,settled=text+' '+t[which],
                        replies=t,values=v,allowed=[v[which]]))
    return out
