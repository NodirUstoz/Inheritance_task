## Hayotiy muammolarga asoslangan merosxo'rlik mavzusidan masalalar!

Quyidagi masalalar osondan o'rta darajagacha tartiblangan. Har bir masala real hayotdagi vaziyatga asoslangan bo'lib, **klasslar va merosxo'rlik (inheritance)** mavzusini mustahkamlashga qaratilgan.

---

## 1-Masala: Transport vositalari iyerarxiyasi

**Qiyinlik: Oson**

Quyidagi klasslarni yarating:

- `Transport` – asosiy klass:
  - atributlari: `model`, `yil`
  - `malumot()` metodi: `"Model: {model}, Yil: {yil}"` satrini qaytarsin

- `Avtomobil(Transport)` – meros oluvchi klass:
  - qo'shimcha atribut: `yonilgi_turi`
  - `malumot()` metodini **kengaytiring**: ota klassdagi matnga `", Yonilg'i: {yonilgi_turi}"` qismi qo'shilsin

- `Avtobus(Transport)` – meros oluvchi klass:
  - qo'shimcha atribut: `o_rinlar_soni`
  - `malumot()` metodini **kengaytiring**: ota klassdagi matnga `", O'rinlar: {o_rinlar_soni}"` qismi qo'shilsin

**Talab:** `Avtomobil` va `Avtobus` klasslarida `super()` dan foydalaning.

**Namuna:**
```python
a = Avtomobil("Cobalt", 2022, "benzin")
print(a.malumot())

b = Avtobus("Isuzu", 2018, 40)
print(b.malumot())
```

---

## 2-Masala: Kutubxona tizimi – kitob turlari

**Qiyinlik: Oson-O'rta**

`Kitob` nomli asosiy klass yarating:

- atributlari: `nom`, `muallif`, `yil`
- `taqdimot()` metodi: `"\"{nom}\" - {muallif} ({yil})"` satrini qaytarsin

Quyidagi meros oluvchi klasslarni yarating:

- `ElektronKitob(Kitob)`:
  - qo'shimcha atribut: `fayl_hajmi_mb`
  - `taqdimot()` metodini kengaytiring: oxirida `" [Elektron, {fayl_hajmi_mb}MB]"` qo'shilsin

- `AudioKitob(Kitob)`:
  - qo'shimcha atribut: `davomiylik_soat`
  - `taqdimot()` metodini kengaytiring: oxirida `" [Audio, {davomiylik_soat} soat]"` qo'shilsin

**Namuna:**
```python
e = ElektronKitob("Python asoslari", "Ali", 2023, 5)
a = AudioKitob("O'tkan kunlar", "Abdulla Qodiriy", 2020, 12)

print(e.taqdimot())
print(a.taqdimot())
```

---

## 3-Masala: Xodimlar va maosh tizimi

**Qiyinlik: O'rta**

`Xodim` nomli asosiy klass yarating:

- atributlari: `ism`, `asosiy_maosh`
- `oylik()` metodi asosiy maoshni qaytarsin
- `malumot()` metodi: `"Ism: {ism}, Oylik: {oylik()}"` satrini qaytarsin

Quyidagi klasslarni meros oling:

- `Oqsoch(Xodim)`:
  - qo'shimcha atribut: `bonus_foiz` (masalan, 20 – 20%)
  - `oylik()` metodini qayta yozing: asosiy maoshga foiz bo'yicha bonus qo'shilsin

- `SoatbayXodim(Xodim)`:
  - atributlar: `soat` va `soatlik_stavka`
  - Konstruktorida `asosiy_maosh` o'rniga `soat * soatlik_stavka` dan foydalangan holda ota klass konstruktorini chaqiring (`super()`).

**Namuna:**
```python
o = Oqsoch("Dilshod", 5_000_000, 20)
s = SoatbayXodim("Aziza", soat=160, soatlik_stavka=50_000)

print(o.malumot())
print(s.malumot())
```

---

## 4-Masala: Onlayn do'kon – Mahsulot turlari

**Qiyinlik: O'rta**

`Mahsulot` nomli asosiy klass yarating:

- atributlari: `nom`, `narx`
- `chegirmali_narx(foiz)` metodi: berilgan foizga ko'ra narxni kamaytirib, yangi narxni qaytarsin

Quyidagi klasslarni meros oling:

- `Elektronika(Mahsulot)`:
  - qo'shimcha atribut: `kafolat_oy`
  - `malumot()` metodi: `"Nom: {nom}, Narx: {narx}, Kafolat: {kafolat_oy} oy"`

- `OziqOvqat(Mahsulot)`:
  - qo'shimcha atribut: `yaroqlilik_kuni` (string, masalan `"2026-12-31"`)
  - `malumot()` metodi: `"Nom: {nom}, Narx: {narx}, Yaroqlilik: {yaroqlilik_kuni}"`

**Talab:** `Elektronika` va `OziqOvqat` uchun alohida `malumot()` metodlari yozing.

---

## 5-Masala: Talabalar va imtihon natijalari (ko'p bosqichli merosxo'rlik)

**Qiyinlik: O'rta**

Quyidagi iyerarxiyani yarating:

- `Shaxs`:
  - atribut: `ism`

- `Talaba(Shaxs)`:
  - qo'shimcha atribut: `id_raqam`

- `ImtihonNatijasi(Talaba)`:
  - qo'shimcha atribut: `baholar` (ro'yxat)
  - `ortalama()` metodi: baholarning o'rtacha qiymatini qaytarsin
  - `status()` metodi:
    - agar o'rtacha ≥ 86 bo'lsa: `"A'lo"`
    - 71–85: `"Yaxshi"`
    - 56–70: `"Qoniqarli"`
    - aks holda: `"Qoniqarsiz"`

**Namuna:**
```python
natija = ImtihonNatijasi("Ali", "T001", [90, 80, 100])
print(natija.ism)          # Ali
print(natija.id_raqam)     # T001
print(natija.ortalama())   # 90.0
print(natija.status())     # A'lo
```

---

## 6-Masala: Bank hisoblari – ko'p merosxo'rlik

**Qiyinlik: O'rta-Qiyin**

Quyidagi klasslarni yarating:

- `Hisob`:
  - atributlar: `raqam`, `egasi`, `balans`
  - metodlar: `kirim(summa)`, `chiqim(summa)` – oddiy qo'shish/ayirish, balans yetarli bo'lmasa xatolik matni qaytarsin

- `JamgArmaMixin`:
  - atribut: `foiz_stavka`
  - `foiz_qosh()` metodi: balansga yillik foizni qo'shsin

- `KreditMixin`:
  - atribut: `limit`
  - `chiqim(summa)` metodini qayta yozing: balans + limit doirasida chiqimga ruxsat bering

`VIPHisob` klassini yarating:

- meros olishi: `VIPHisob(Hisob, JamgArmaMixin, KreditMixin)`
- Konstruktorida barcha kerakli atributlarni qabul qilib, mos ota klasslarni `super()` orqali to'g'ri ishga tushiring.

**Namuna:**
```python
vip = VIPHisob("001", "Karim", 2_000_000, foiz_stavka=12, limit=500_000)
vip.foiz_qosh()
print(vip.balans)
vip.chiqim(2_400_000)   # limit hisobga olinadi
print(vip.balans)
```

---

## 7-Masala: Onlayn o'quv platformasi – kurs turlari

**Qiyinlik: O'rta**

`Kurs` nomli asosiy klass yarating:

- atributlar: `nom`, `davomiylik_hafta`, `narx`
- `malumot()` metodi: `"Kurs: {nom}, Davomiylik: {davomiylik_hafta} hafta, Narx: {narx}"`

Quyidagi meros oluvchi klasslarni yarating:

- `OnlaynKurs(Kurs)`:
  - qo'shimcha atribut: `platforma`
  - `malumot()` metodini kengaytiring: oxirida `", Platforma: {platforma}"` bo'lsin

- `OfflineKurs(Kurs)`:
  - qo'shimcha atribut: `manzil`
  - `malumot()` metodini kengaytiring: oxirida `", Manzil: {manzil}"` bo'lsin

**Talab:** `OnlaynKurs` va `OfflineKurs` obyektlarini ro'yxatda saqlab, sikl orqali `malumot()`larini chaqiring (polimorfizm).

---

## 8-Masala: Restoran menyusi – merosxo'rlik va polimorfizm

**Qiyinlik: O'rta**

`Taom` nomli asosiy klass yarating:

- atributlar: `nom`, `narx`
- `tavsif()` metodi: `"Taom: {nom}, Narx: {narx}"`

Quyidagi klasslarni meros oling:

- `IssiqTaom(Taom)`:
  - qo'shimcha atribut: `kaloriya`
  - `tavsif()` metodini kengaytiring: kaloriya ma'lumotini ham qo'shing

- `Ichimlik(Taom)`:
  - qo'shimcha atribut: `hajm_ml`
  - `tavsif()` metodini kengaytiring: hajm ma'lumotini ham qo'shing

`chegirma_qollash(taomlar, foiz)` funksiyasini yozing:

- Argument sifatida `Taom` (yoki undan meros olgan) obyektlar ro'yxatini qabul qilsin
- Har bir taom narxini berilgan foizga kamaytirsin

---

## 9-Masala: IT jamoasidagi rollar – abstrakt klass

**Qiyinlik: O'rta-Qiyin**

`abc` modulidan foydalanib, `ABC` dan meros oluvchi `JamoaAzo` abstrakt klassini yarating:

- atribut: `ism`
- abstrakt metod: `vazifa()`

Quyidagi konkret klasslarni yarating:

- `BackendDasturchi(JamoaAzo)` – `vazifa()` metodi `"API va ma'lumotlar bazasi bilan ishlaydi"` deb qaytarsin
- `FrontendDasturchi(JamoaAzo)` – `vazifa()` metodi `"UI va foydalanuvchi tajribasini yaratadi"` deb qaytarsin
- `Tester(JamoaAzo)` – `vazifa()` metodi `"Tizimni test qiladi"` deb qaytarsin

`hisobot(azolar)` funksiyasini yozing:

- `JamoaAzo` obyektlari ro'yxatini qabul qiladi
- Har biri uchun `"Ism: {ism}, Vazifa: {vazifa()}"` matnini chop etadi

---

## 10-Masala: Qadam sanagich ilovasi – merosxo'rlik orqali kengaytirish

**Qiyinlik: O'rta**

`QadamSanagich` nomli klass yarating:

- atributlar: `kunlik_maqsad`, `qadamlar` (ro'yxat, bir haftalik)
- `bajarilgan_kunlar()` metodi – nechta kunda maqsad bajarilganini qaytarsin
- `ortalama_qadam()` metodi – o'rtacha kunlik qadamlarni qaytarsin

`MotivatsionQadamSanagich(QadamSanagich)` klassini yarating:

- `motivatsiya_xabari()` metodi:
  - agar `bajarilgan_kunlar()` ≥ 5 bo'lsa: `"Barakalla! Siz juda faol ekansiz!"`
  - aks holda: `"Harakatni ko'proq oshiring!"`

**Namuna:**
```python
hafta = [10000, 7500, 8200, 9000, 5000, 12000, 8000]
q = MotivatsionQadamSanagich(8000, hafta)
print(q.bajarilgan_kunlar())
print(q.ortalama_qadam())
print(q.motivatsiya_xabari())
```

---

Bu masalalarni Python'da **klasslar, merosxo'rlik, super(), ko'p merosxo'rlik, polimorfizm va abstrakt klasslar** tushunchalarini qo'llagan holda yechishga harakat qiling.

## Hayotiy mavzudagi algoritmik masalalar (10 ta)

Quyidagi masalalar osondan o'rta darajagacha tartiblangan. Har bir masala real hayotdagi vaziyatga asoslangan bo'lib, sizdan algoritm tuzish va dastur yozishni talab qiladi.

---

## 1-Masala: Do'kondagi qaytim

**Qiyinlik: Oson**

Bir do'konda tovar narxi va mijoz to'lagan summa berilgan. Siz `qaytim_hisobla(narx, tolangan)` funksiyasini yozing.

- Agar `tolangan < narx` bo'lsa, "Pul yetarli emas" satrini qaytarsin
- Aks holda, qaytimni butun son ko'rinishida qaytarsin

**Namuna:**
```python
print(qaytim_hisobla(12000, 20000))   # 8000
print(qaytim_hisobla(15000, 10000))   # Pul yetarli emas
```

---

## 2-Masala: Avtobusdagi bo'sh o'rinlar

**Qiyinlik: Oson**

Avtobusda jami o'rinlar soni va hozirgi yo'lovchilar soni berilgan. `borsh_orinlar(jami, yolovchilar)` funksiyasini yozing.

- Agar yo'lovchilar soni jami o'rinlardan ko'p bo'lsa, "Joy yetmaydi" deb qaytaring
- Aks holda, nechta bo'sh o'rin borligini qaytaring

**Namuna:**
```python
print(borsh_orinlar(40, 32))   # 8
print(borsh_orinlar(50, 55))   # Joy yetmaydi
```

---

## 3-Masala: Kutubxona jarima hisoblash

**Qiyinlik: Oson-O'rta**

Kutubxonada kitobni kech qaytarganlik uchun jarima tizimi bor:

- 1–5 kun kechiksa: har bir kun uchun 1000 so'm
- 6–10 kun kechiksa: har bir kun uchun 2000 so'm
- 10 kundan ko'p bo'lsa: har bir kun uchun 3000 so'm

`jarima_hisobla(kechikkan_kun)` funksiyasini yozing, u umumiy jarimani hisoblab qaytarsin.

**Namuna:**
```python
print(jarima_hisobla(3))   # 3000
print(jarima_hisobla(7))   # 5*1000 + 2*2000 = 9000
print(jarima_hisobla(12))  # 5*1000 + 5*2000 + 2*3000 = 21000
```

---

## 4-Masala: Talabalar reytingi

**Qiyinlik: O'rta**

Guruhdagi talabalar baholari berilgan ro'yxat ko'rinishida (`[baho1, baho2, ...]`). `reyting_tahlil(baholar)` funksiyasini yozing.

Funksiya quyidagilarni o'z ichiga olgan lug'at (dictionary) qaytarsin:

- `"ortalama"` – o'rtacha baho (float)
- `"eng_yuqori"` – eng yuqori baho
- `"eng_past"` – eng past baho
- `"a_soni"` – 86–100 oralig'idagi baholar soni

**Namuna:**
```python
baholar = [56, 89, 100, 75, 90, 86]
natija = reyting_tahlil(baholar)
print(natija)
# Masalan:
# {
#   "ortalama": 82.67,
#   "eng_yuqori": 100,
#   "eng_past": 56,
#   "a_soni": 3
# }
```

---

## 5-Masala: Onlayn do'kon savatchasi

**Qiyinlik: O'rta**

Onlayn do'konda xarid savatchasi quyidagicha ifodalanadi: har bir mahsulot uchun `(nom, narx, soni)` ko'rinishidagi tuplamlar ro'yxati:

```python
savat = [
    ("Non", 4000, 2),
    ("Sut", 9000, 1),
    ("Olma", 6000, 3)
]
```

`umumiy_summa(savat)` funksiyasini yozing:

- Har bir mahsulot uchun `narx * soni` ni hisoblang
- Ularning yig'indisini qaytaring

**Namuna:**
```python
print(umumiy_summa(savat))   # 4000*2 + 9000*1 + 6000*3 = 38000
```

---

## 6-Masala: Aviachipta narxi (yosh va chemodan)

**Qiyinlik: O'rta**

Aviachipta bazaviy narxi va yo'lovchi ma'lumotlari berilgan. Chegirma va qo'shimcha to'lov qoidalari:

- 12 yoshgacha bo'lsa: 50% chegirma
- 60 yoshdan katta bo'lsa: 30% chegirma
- Chemodan og'irligi 20 kg dan oshsa, har 1 kg uchun 10 000 so'm qo'shimcha to'lov

`chipta_narxi(baza_narx, yosh, bagaj_kg)` funksiyasini yozing va yakuniy narxni qaytaring.

**Namuna:**
```python
print(chipta_narxi(500000, 10, 15))   # 250000
print(chipta_narxi(500000, 65, 25))   # 350000 + 50000 = 400000
```

---

## 7-Masala: Kunlik qadamlar maqsadi

**Qiyinlik: O'rta**

Foydalanuvchi 7 kunlik qadamlar sonini ro'yxat ko'rinishida kiritadi: `[kun1, kun2, ..., kun7]`. Maqsad – har kuni kamida 8000 qadam yurish.

`qadam_tahlil(qadamlar)` funksiyasini yozing:

- Nechta kunda maqsad bajarilganini hisoblang
- Nechta kunda bajarilmaganini hisoblang
- O'rtacha kunlik qadamlar sonini toping

Funksiya natijani lug'at ko'rinishida qaytarsin:

```python
{
  "bajarilgan": ...,
  "bajarilmagan": ...,
  "ortalama": ...
}
```

**Namuna:**
```python
hafta = [10000, 7500, 8200, 9000, 5000, 12000, 8000]
print(qadam_tahlil(hafta))
```

---

## 8-Masala: Bank kartalarini filtrlash

**Qiyinlik: O'rta**

Sizda bank kartalari ro'yxati bor. Har bir kartada `("egasi", balans, "tur")` ko'rinishida ma'lumot saqlanadi, bu yerda `"tur"` `"kredit"` yoki `"debet"` bo'lishi mumkin.

`kartalarni_filtrlash(kartalar, tur, min_balans)` funksiyasini yozing:

- Faqat berilgan turdagi (`tur`) kartalarni tanlang
- Balansi `min_balans` dan kam bo'lmagan kartalarni qoldiring
- Natijani yangi ro'yxat ko'rinishida qaytaring

**Namuna:**
```python
kartalar = [
    ("Ali", 1_000_000, "debet"),
    ("Vali", 500_000, "kredit"),
    ("Hasan", 3_000_000, "debet"),
    ("Husan", 200_000, "kredit")
]

print(kartalarni_filtrlash(kartalar, "debet", 2_000_000))
# [("Hasan", 3000000, "debet")]
```

---

## 9-Masala: Jamoaviy loyihadagi vazifalar

**Qiyinlik: O'rta**

IT jamoasida vazifalar quyidagicha saqlanadi:

```python
vazifalar = [
    {"nom": "Backend API", "soatlar": 10, "status": "bajarildi"},
    {"nom": "Frontend UI", "soatlar": 8, "status": "jarayonda"},
    {"nom": "Testing", "soatlar": 6, "status": "kutilmoqda"},
]
```

`vazifa_statistikasi(vazifalar)` funksiyasini yozing:

- `"bajarildi"` bo'lgan vazifalar soni
- `"jarayonda"` bo'lgan vazifalar soni
- `"kutilmoqda"` bo'lgan vazifalar soni
- Umumiy rejalashtirilgan soatlar yig'indisi

Funksiya lug'at ko'rinishida natija qaytarsin.

**Namuna:**
```python
print(vazifa_statistikasi(vazifalar))
```

---

## 10-Masala: Restorandagi buyurtmalar navbati

**Qiyinlik: O'rta**

Restoranda buyurtmalar navbatda turadi. Har bir buyurtma `{"id": ..., "mijoz": ..., "vaqt": ...}` ko'rinishida bo'lsin, bu yerda `vaqt` – buyurtma berilgan daqiqa (butun son).

`navbatni_tartibla(buyurtmalar)` funksiyasini yozing:

- Buyurtmalarni `vaqt` bo'yicha o'sish tartibida saralab qaytaring
- Agar ikki buyurtmaning vaqti bir xil bo'lsa, ularning ichki tartibi o'zgarmasin (stabil sort)

**Namuna:**
```python
buyurtmalar = [
    {"id": 1, "mijoz": "Ali", "vaqt": 15},
    {"id": 2, "mijoz": "Vali", "vaqt": 10},
    {"id": 3, "mijoz": "Hasan", "vaqt": 15},
]

natija = navbatni_tartibla(buyurtmalar)
print(natija)
```

---

Bu masalalarni Python yordamida yechishga harakat qiling. Har bir funksiya uchun test misollarini yozib, kodingizni tekshiring.

Link: https://clck.ru/3RVyEJ