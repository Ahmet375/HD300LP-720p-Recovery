# HY300 & HD300LP-V1.0 Rockchip RK3326-S · 720p Recovery

**Rockchip RK3326-S · LVDS 1280 × 720 · Samsung 8 GB eMMC · Android 12**

**[Recovery ZIP / Kurtarma ZIP dosyası](https://github.com/Ahmet375/HD300LP-720p-Recovery/releases/tag/v2.0)**

[English handbook](docs/HD300LP-V1.0-720p-v2-EN.pdf) · [Türkçe kurtarma kılavuzu](docs/HD300LP-V1.0-720p-v2-TR.pdf) · [SHA-256](SHA256SUMS)

## English

This project documents a single HD300LP-V1.0 projector repair. A 1024 × 600 boot configuration left the panel blank. Matching the LVDS timings restored the picture. Android startup and Wi-Fi issues needed separate troubleshooting. See pages 7–8 of the handbook.

**Check the board and partition layout first.** A HY300 label or flash size alone cannot establish compatibility. The reference board is dated 20251014 and uses RK621, SWT6621 and Samsung KLM8G1WEMB-B031. Back up your own device. Skip flashing if it works.

### Reproduce the images offline

Use Python 3.10+ with the standard library. Supply your own matching 40 MiB 600p boot file or the matching 7,818,182,656-byte raw user-area image. The raw input is read only at the reference boot offset. The script checks the boot digest before creating a new output directory. It never connects to a projector.

~~~sh
python build.py boot_sgo_600p_backup.img generated
~~~

The input digest is listed in SHA256SUMS. Output files are read back and verified. Use a new directory for each run. A mismatch means stop and identify your firmware.

| Output | Purpose | USB role | External SD controller |
| --- | --- | --- | --- |
| boot_720p.img | Panel timing only | OTG | Enabled in DTB |
| boot_720p_uart_test.img | Diagnostic console, first successful Android boot | OTG | Disabled |
| boot_720p_adb_test.img | Later USB diagnostic build | Peripheral | Disabled |

These are alternatives. Never flash them in sequence as a set. USB peripheral mode still requires Android debugging authorization. Diagnostic builds enable verbose console logging. Keep logs private. Bluetooth off was a workaround on the tested unit and prevents using Bluetooth accessories.

In Releases, download **HD300LP_V1.0_720P_Kurtarma.zip** under Assets. Read README_EN.txt and use SHA256.txt inside that archive to check both images. The raw image has the original 600p boot and freshly emptied user file systems. Vendor storage, security and misc were zeroed. This copy has not been restore-tested. A full write can erase device-specific records and prevent boot. Skip it on an intact system. Never write the standalone boot image to LBA 0. The tool does not repair Android user data. Review the handbook before any write. Incorrect offsets can render a device unbootable.

## Türkçe

Bu proje tek bir HD300LP-V1.0 projeksiyonun onarımını belgeler. 1024 × 600 ayarlı kaynak sistemde görüntü gelmedi. LVDS zamanlaması düzeltilince panel çalıştı. Android açılışı ve Wi-Fi kopmaları için ayrı işlemler gerekti. Kılavuzun 7 ve 8. sayfalarına bakın.

**Önce kartı ve bölüm tablosunu doğrulayın.** HY300 adı veya eMMC kapasitesi uyumluluğu kanıtlamaz. Referans anakart 20251014 tarihli olup RK621, SWT6621 ve Samsung KLM8G1WEMB-B031 kullanır. Önce kendi yedeğinizi alın. Çalışan cihaza imaj yazmayın.

### İmajları bilgisayarda üretme

Python 3.10 veya üzeri yeterlidir. Yukarıdaki komutu kendi 40 MiB 600p boot dosyanızla çalıştırın. Alternatif olarak girdi yolu yerine 7.818.182.656 baytlık uyumlu ham imajı verebilirsiniz. Araç ham imajdan yalnızca boot bölümünü okur. Projeksiyona bağlanmaz.

Araç boot özetini SHA256SUMS içindeki referansla karşılaştırır. Eşleşme varsa yeni klasöre üç seçenek yazar ve her birini doğrular. Her çalıştırmada yeni bir klasör adı seçin. Özet farklıysa işlemi durdurun.

- **720p** yalnızca panel zamanlamasını değiştirir.
- **UART** ilk başarılı açılışta kullanılan tanı sürümüdür. Harici SD denetleyicisi kapalıdır.
- **ADB** UART değişikliklerini korur ve USB rolünü peripheral yapar. Android hata ayıklama yetkisi ayrıca gerekir.

Üç imajı peş peşe yüklemeyin. Tanı sürümleri ayrıntılı günlük tutar. Günlükleri özel saklayın. Bu cihazdaki Wi-Fi kopmasına geçici çözüm olarak Bluetooth kapatıldı. Bluetooth aksesuarları bu durumda çalışmaz.

Releases bölümünde Assets altındaki **HD300LP_V1.0_720P_Kurtarma.zip** dosyasını indirin. Arşivdeki README.txt dosyasını okuyun ve iki imajı arşivdeki SHA256.txt ile doğrulayın. Ham imaj özgün 600p boot içerir. Kullanıcı dosya sistemleri boş oluşturuldu. Üretici kayıt alanı, security ve misc sıfırlandı. Temiz tam imaj cihazda sınanmadı. Tam yazma cihaza özgü kayıtları silebilir ve açılışı engelleyebilir. Sistem sağlamsa bu adımı atlayın. Ayrı boot imajını LBA 0’a yazmayın. Araç Android kullanıcı verilerini onarmaz. Yanlış adrese yazmak cihazın açılmasını engelleyebilir.

## Documentation source / Kılavuz kaynağı

Windows with Arial, Arial Bold and Consolas. Run from the repository root to rebuild both PDFs. / Windows üzerinde Arial, Arial Bold ve Consolas ile iki PDF’yi yeniden üretmek için proje kökünde çalıştırın.

~~~sh
python -m pip install reportlab pypdf
python manual.py
~~~
