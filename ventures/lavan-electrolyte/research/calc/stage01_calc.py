# Stage 0/1 arithmetic. Rate: studio Rs85/USD (2026-11-26); AED peg 3.6725/USD => Rs/AED
usd=85.0; aed=usd/3.6725
print("Rs per AED = %.2f"%aed)
for name,price,n in [("Humantra 20 list (AED115)",115,20),("Humantra 20 sub (AED92)",92,20),("Humantra Starter (AED184/40)",184,40),("Spinneys Lime 20 (AED123.75)",123.75,20),("Trendyol Lime 20 (AED199)",199,20)]:
    ps=price/n; print("%-32s AED %.2f/serv = Rs %.0f ; pack Rs %.0f"%(name,ps,ps*aed,price*aed))
print("--- India per serving (selling price tax-incl.)")
for name,price,n in [("Lavan placeholder",599,20),("Fast&Up Reload tube (Nykaa 259/20)",259,20),("Fast&Up Reload BB 265/20",265,20),("Electral 21.8g 30pk Flipkart 765/30",765,30),("Electral 21.8g 1mg ~22.2",22.2,1),("Gatorade powder 199/5",199,5),("Wellbeing HydraSalt 639/15",639,15),("Wellbeing HydraSalt MRP 799/15",799,15),("What's Up Wellness 399/15",399,15),("Liquid IV Nykaa 12pk 1075/12",1075,12),("Liquid IV Nykaa 3pk 285/3",285,3),("Liquid IV SugarFree 12pk 1296/12",1296,12),("Liquid IV 3pk SF 348/3",348,3)]:
    print("%-40s Rs %.1f/serv"%(name,price/n))
print("Humantra/Lavan serving ratio: %.1fx - %.1fx"%(92/20*aed/29.95,115/20*aed/29.95))
print("--- Lavan unit economics, GST 18% incl, landed 180, ship+fees 90, returns 10% of price (placeholders)")
def p1(p,gst=0.18): return p/(1+gst)-180-90-0.10*p
for p in (599,699,799,899,999):
    P=p1(p); mx=P*(1+0.25*2.5); print("price %d (Rs%.0f/serv): P1 %.0f  maxCAC(25%% repeat counted) %.0f  GO(70%%) %.0f"%(p,p/20,P,mx,0.7*mx))
print("--- orders/month for Rs50k net at various CAC, price 799")
P=p1(799)
for cac in (250,350,450):
    c=P-cac
    print("CAC %d: contribution/order %.0f -> %s"%(cac,c, "%.0f orders/mo"%(50000/c) if c>0 else "never"))
print("--- Fast&Up parent Fullife FY24: rev 188 Cr, loss ~30 Cr => loss/rev %.0f%%"%(30/188*100))
print("--- Market size claims ratio 1420/63 = %.0fx"%(1420/63))
