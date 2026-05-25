# Turing-Machine-Binary-Multiplier

Bu proje, Python kullanılarak geliştirilmiş tek bantlı bir deterministik Turing Makinesi (TM) simülatörüdür. Temel amacı, verilen iki ikili (binary) sayının çarpımını donanımsal "kaydır ve topla" (shift & add) mantığını kullanarak modellemektir.

Bilgisayar mimarilerindeki standart çarpma işlemi, direkt bir çarpım tablosu yerine bit kaydırma işlemleriyle yapılır. Bu proje, söz konusu donanımsal davranışı Turing Makinesi durum geçişleri (state transitions) ile soyutlayarak simüle eder.

## Çalışma Mantığı ve Bant Formatı
Kullanıcıdan alınan iki adet binary sayı, simülatör tarafından tek bir bant üzerinde birleştirilir. Sistem sayıları ayırmak ve sonuç alanını belirlemek için özel ayraç karakterleri (`*` ve `=`) kullanır.

- **Bant Formatı:** `[Birinci Sayı] * [İkinci Sayı] = [Sonuç]`
- **Örnek Bant:** `11*10=`

Simülatör, başlangıç durumundan (`q_start`) itibaren okuma/yazma kafasını sağa kaydırarak şu adımları izler:
1. `*` ayracını bulur ve solundaki veriyi 1. sayı, sağındakini 2. sayı olarak ayrıştırır.
2. `=` işaretini bulduktan sonra `q_shift_and_add` durumuna geçer.
3. İkinci sayının bitlerini sağdan sola okuyarak, bit `1` ise birinci sayıyı sola kaydırıp sonuca ekler; `0` ise sadece kaydırma yapar.
4. Elde edilen final sonucunu `=` işaretinin sağındaki boş hücrelere yazar ve `q_accept` durumunda durur.

## Örnek Girdi ve Çıktılar
Sistem sadece `0` ve `1` karakterlerini kabul eder.

- ✅ **Standart Çarpım:** `11` ve `10` -> Bant: `11*10=` -> Çıktı: `110` (Decimal: 6)
- ✅ **Sıfır ile Çarpım:** `101` ve `0` -> Bant: `101*0=` -> Çıktı: `0` (Decimal: 0)
- ✅ **Birim Eleman:** `111` ve `1` -> Bant: `111*1=` -> Çıktı: `111` (Decimal: 7)

## Nasıl Çalıştırılır?
Simülatör çalıştığında terminal üzerinde okunan sembol, yazılan sembol, kafa hareketi (R/L/N) ve mevcut durumu adım adım loglayarak görsel bir izleme sunar. 

Projeyi klonladıktan sonra terminal veya komut satırında aşağıdaki kodu çalıştırmanız yeterlidir:

```bash
python turing_carpma.py
