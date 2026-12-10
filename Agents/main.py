from datetime import datetime
import random

# # Today = datetime.now().strftime("%d/%m/%Y") #format time kısaltılısı

# # Past = datetime.strptime("12/05/2025","%d/%m/%Y") #parsed time 

# # print(Today)
# # print(Past)

# def check_day_diff(current_date:str) -> int:
#     first_day = datetime.now()
#     last_day = datetime.strptime(current_date,"%d/%m/%Y")

#     result= abs((first_day - last_day).days) # sadece günleri almak icin days dedik

#     return result < 15

# @tool
# def check_is_refund(purchase_date:str) -> str:
#     """
#     Satın alınma tarihine göre iade yapılıp yapılmıcagını kontrol eder.

#     Args:
#         purchase_date:Satın alma tarihi.(%d/%m/%Y formatında olmalı.)
        
#     Returns:
#         Iade yapılıp yapılmıcagının sonucunu verir.
#     """
#     result = check_day_diff(purchase_date)
#     if result == False :
#         return f"You cannot refund."
#     else :
#         return f"You can refund."


# print(check_is_refund("12/04/2026"))


# def get_count_of_players(team:str) -> str:
#     """
#     Takımdaki oyuncu sayısını kullanıcıya döner.

#     Args:
#         team:Takım ismi.
    
#     Returns:
#         Takımdaki oyuncu sayısının sonucunu verir.
#     """

#     sayı=21

#     return f"{team} takımının {sayı} oyuncusu vardır."

# def get_value_of_player(team:str,player:str)->str:
#     """
#     Oyuncunun hangi takımda oynadıgının bilgisini verir.
#     Oyuncunun piyasa degerinin bilgisini verir.

#     Args:
#         team:Takım ismi.
#         player:Oyuncu ismi.
    
#     Returns:
#         Oynuncunun oynadıgı takımı ve piyasa degerini döner.
#     """
#     value=30

#     return f"{player} {team} takımında oynuyor ve piyasa degeri {value}'dur."


# def check_time_played(current_time:str)->int:

#     Now=datetime.now()         #.strftime("%d/%m/%Y") -> bu kısmı soracaz. bide kac yıl oynadıgını yazmak istiyoruz
#     Past=datetime.strptime(current_time,"%d/%m/%Y")

#     result= abs((Now-Past).days)
#     return result


# def time_played(team:str,player:str,purchase_time:int)->str:
#     """
#     Bir oyuncunun hangi takımda ne kadar süre oynadıgının bilgisini verir.

#     Args:
#         team:Takim ismi.
#         player:Oyuncu ismi.
#         time:Oyuncunun takımda oynadıgı süre.(güncel)
    
#     Returns:
#         Bir oyuncunun takımda ne kadar süredir oynadıgını döner.
#     """
#     result=check_time_played(purchase_time)

#     return f"{player} {result} gündür {team} takımında oynuyor."




# print(time_played("Galatasaray","Icardi","01/09/2022"))



#Tarihtekı yıl kısmına bakıcaz.

# bugun=datetime.now()

# dogum_tarihi = datetime.strptime("20/08/2004","%d/%m/%Y")

# fark=(abs(bugun-dogum_tarihi).days)

# print(fark)

# yil=fark//365

# print(yil)

# numbers2=[1,2,3,32,5,6,7,8,9]
# numbers=[[1,2,3],[4,5,6,7],[8,9,10,11,12]]
# letters="abcd"
# notlar=[23,76,87,34,34]

# print(numbers2)

# a=sorted(numbers2)
# print(a)

# print(numbers2)


# fruits = ["apple", "banana"]

# for index, value in enumerate(fruits):
#     print(index, value)
    
# print(notlar)
 
# takimlar={
#     "Gs":{
#         "oyunucular":{
#             "icardi":{
#                 "deger":"15M£",
#                 "gol":"15",
#             },
#             "osimen":{
#                 "deger":"75M£",
#             },
#             "sara":{
#                 "deger":"75M£"
#             }
#         }
#     }
# }

# print(kisiler["stev"]["bolum"]["not"])

# print(kisiler)

#araba = {"model":"Linea","renk":"Gri","yil":2011,"marka":"FİAT","fiyat":500000}

# del araba["fiyat"]
# print(araba)

# araba["fiyat"]=500000
# print(araba)

# araba.update({"fiyat":510000})
# print(araba)

# araba.clear()
# print(araba)

# araba.update({"model":"520i","renk":"Beyaz","yil":2018,"marka":"BWM","fiyat":2000000})
# print(araba)

# araba.pop("renk")
# print(araba)

# print("")

# print(araba.values())
# print(araba.keys())
# print(araba.items())

# araba = [
#     {"model":"Linea","marka":"FİAT","fiyat":500000},
#     {"model":"520i","marka":"BMW","fiyat":5000000},
#     {"model":"S31","marka":"Ferrai","fiyat":50000000},
#     {"model":"Linear","marka":"Bentley","fiyat":2000000}
#     ]

# model_l_ile_baslayanlar=list(filter(lambda araba : startswith("L")araba["model"].,araba))
# print(model_l_ile_baslayanlar)

# fiyat_1milyondan_fazla=list(filter(lambda araba: araba["fiyat"]>1000000,araba))
# print(fiyat_1milyondan_fazla)

# liste=[1,2,4,6,7,9,45,345,123,12]

# def dokuz_kati(x):
#     if x % 9 == 0:
#         return True
#     return False

# dokuza_bolunuyormu = list(filter(dokuz_kati,liste))

# print(dokuza_bolunuyormu)


stok={"laptop":10,
      "telefon":3,
      "kulaklik":0,
      "tablet":7,
      "klavye":2,  
    }


urunler={"laptop":{"marka":"Apple","model":"Macbook Pro M5 Max","fiyat":100000},
        "telefon":{"marka":"Apple","model":"Iphone 17 Pro Max","fiyat":90000},
        "kulaklik":{"marka":"Apple","model":"Airpods Pro(Gen3)","fiyat":30000},
        "tablet":{"marka":"Apple","model":"Ipad Pro 11","fiyat":700000},
        "klavye":{"marka":"Logitech","model":"MX","fiyat":800000},
    }

satislar={}


def urun_bilgisi_getir(urun:str) -> dict:
    
    aranan_urun=urun.lower()

    if aranan_urun not in urunler:

        return {"Hata":f"{urun} urunu bulunamadi."}
    
    # print(stok.get(aranan_urun))

    # stok_durumu=stok.get(aranan_urun) 

    # if stok_durumu > 0:
    #     print("Stokta bulanmaktadir.")
    # else:
    #     print("Stokta bulunmamaktadir.")

    # print(urunler.get(aranan_urun))

    urun_bilgisi=urunler[aranan_urun].copy()
    urun_bilgisi["stok"] = stok.get(aranan_urun)
    urun_bilgisi["stok_durumu"] = "Stokta var" if stok.get(aranan_urun) > 0 else "Stokta yok."

    return urun_bilgisi

#print(urun_bilgisi_getir("klavye"))

def satis_yap(urun:str,miktar:int)-> dict:

    istenilen_urun=urun.lower()

    if istenilen_urun not in urunler:
        return {"Hata":f"Stokta yok."}

    stoktaki_urun=stok.get(istenilen_urun) 

    if miktar > stoktaki_urun:
        return {"Hata":f"Stok yetersiz!"}
    
    stok[istenilen_urun] -= miktar
    
    satis_numarasi=random.randint(10000,99999)

    satislar[satis_numarasi] = {"urun":istenilen_urun,
                                "marka":urunler[istenilen_urun]["marka"],
                                "model":urunler[istenilen_urun]["model"],
                                "adet":miktar,
                                "birim_fiyat":urunler[istenilen_urun]["fiyat"],
                                "tutar":urunler[istenilen_urun]["fiyat"]*miktar,
                                "durum":"Onaylandi.",
                                "tarih":datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
                                }
    
    return satislar[satis_numarasi]

# print(satis_yap("laptop",5))

# print(satis_yap("laptop",2))

# print(satislar)

def güncel_stok_belirle(urun:str,miktar:int)->dict:

    girilen_urun=urun.lower()

    if girilen_urun not in urunler:
        return {"Hata":f"{urun} urunu bulunamadi."}

    stok_durumu=stok.get(girilen_urun)    

    if miktar > stok_durumu:
        return {"Hata":f"Stok yetersiz!"}
    
    guncel_stok_durumu = stok_durumu - miktar

    satis_no=random.randint(1000,9999)

    satislar[satis_no] = {"urun":girilen_urun,
                                    "marka":urunler[girilen_urun]["marka"],
                                    "model":urunler[girilen_urun]["model"], 
                                    "alinan_adet":miktar,
                                    "stokta_kalan":guncel_stok_durumu,
                                    "birim_fiyat":urunler[girilen_urun]["fiyat"],
                                    "tutar":urunler[girilen_urun]["fiyat"]*miktar,
                                    "durum":"Onaylandi.",
                                    "stokta_kalan":guncel_stok_durumu,
                                    "tarih":datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
                                    }
    
    return satislar[satis_no]

# print(güncel_stok_belirle("laptop", 3))
print(güncel_stok_belirle("TABLET", 3))

print(satislar)