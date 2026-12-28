from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
from pypdf import PdfReader

hashes={line.split()[1]:line.split()[0] for line in Path("SHA256SUMS").read_text().splitlines()}
for n,f in zip('RBM',['arial','arialbd','consola']):fm.registerFont(TTFont(n,'C:/Windows/Fonts/'+f+'.ttf'))
out=Path('docs');out.mkdir(exist_ok=True)
ink='#112B40';teal='#007368';pale='#E7F5F1';white='#FFFFFF';body='#273E50'
def T(a,b):return a if lang=='TR' else b
def box(x,y,w,h,col):
 c.setFillColor(HexColor(col));c.rect(x,842-y-h,w,h,fill=1,stroke=0)
def txt(x,y,s,f='R',z=11,col=body):
 assert x+fm.stringWidth(s,f,z)<593,(s,x)
 c.setFillColor(HexColor(col));c.setFont(f,z);c.drawString(x,842-y,s)
def page(i,title,sub):
 global y
 c.bookmarkPage(str(i));c.linkRect('', '1',(40,12,260,42),relative=0,thickness=0);c.addOutlineEntry(title,str(i))
 box(0,0,595,132,ink);box(0,0,9,132,'#2DC9AA')
 txt(42,33,'HD300LP-V1.0    /    RK3326-S     +     720P', 'B',10,'#82E5D3')
 txt(485,33,f'{lang}    /    {i:02} – 10','B',10,white)
 txt(42,78,title,'B',26,white);txt(42,106,sub,'R',11,'#D4E6F1')
 box(42,799,511,1,'#BDCFD6');txt(42,820,T('HD300LP   /   Kurtarma ve kurulum','HD300LP   /   Recovery and installation'),'B',9,teal)
 txt(483,820,f'v2.0    /    {i:02}','M',9)
 y=153
def head(s):
 global y
 txt(42,y+14,s,'B',15,teal);y+=25
def par(s,alert=False):
 global y
 ls=simpleSplit(s,'R',11,478 if alert else 508)
 if alert:box(42,y,511,len(ls)*15+19,'#FFF1D8');box(42,y,4,len(ls)*15+19,'#CE781E');y+=9
 for l in ls:txt(56 if alert else 42,y+11,l);y+=15
 y+=19 if alert else 10
def code(*args):
 global y
 box(42,y,511,16+len(args)*14,ink);y+=8
 for a in args:txt(54,y+10,a,'M',10,white);y+=14
 y+=19
def row(k,v):
 global y
 box(42,y,511,26,pale);txt(53,y+17,k,'B',10,teal);txt(205,y+17,v,'M',10);y+=28
def end():
 print(lang,y);assert y<=798;c.showPage()
for lang in ['TR','EN']:
 path=out/('HD300LP-V1.0-720p-v2-'+lang+'.pdf')
 c=Canvas(str(path),pagesize=(595,842),lang=T('tr-TR','en-US'));c.setAuthor('HD300LP');c.setTitle(T('HD300LP-V1.0 | 720p kurtarma ve kurulum','HD300LP-V1.0 | 720p recovery and installation'))

 page(1,T('720p kurtarma el kitabı','720p recovery handbook'),T('Android 12   /   Donanım kontrolünden ilk açılışa kadar','Android 12   /   From hardware identification to the first successful boot'))
 head(T('Nereden başlamalı?','Where should I start?'))
 par(T('Aşağıdaki satırlar ilgili sayfayı açar. Sol alttaki belge adına tıklayarak buraya dönebilirsiniz. Önce 2. sayfadaki donanım bilgilerini karşılaştırın.','Select a row to open a section. Click the document name in the lower left to return here. Compare the hardware on page 2 before attempting recovery.'))
 for n,(tr,en) in enumerate([
 ('Model doğrulama ve belirtiye göre karar','Model identification and symptoms'),
 ('Yedekleme, dosya boyutu ve doğrulama','Backup, file size and verification'),
 ('GPT tablosu ve adres hesabı','GPT layout and address calculations'),
 ('RKDevTool ile boot yükleme','Flashing boot with RKDevTool'),
 ('USB bağlantısı ve ADB tanısı','USB connection and ADB diagnostics'),
 ('Logoda kalma ve Android günlükleri','Boot loops and Android logs'),
 ('Wi-Fi ve Bluetooth karşılaştırması','Wi-Fi and Bluetooth comparison'),
 ('Hız ayarları ve son kontrol listesi','Performance and final checks'),
 ('Teknik ek ve kaynaklar','Technical appendix and references')],2):
  box(42,y,511,32,pale if n%2==0 else '#F3F6F8');txt(55,y+21,f'{n:02}','M',12,teal);txt(99,y+21,T(tr,en),'B',11,ink);txt(526,y+21,'>','B',12,teal)
  c.linkRect('',str(n),(42,842-y-32,553,842-y),relative=0,thickness=0);y+=35
 y+=13
 head(T('Bu cihazda ne işe yaradı?','What worked on the reference unit?'))
 par(T('720p panel ayarı görüntüyü geri getirdi. Android menüsüne ulaşmak için bozuk yapılandırma dosyaları ayrıca ele alındı. Wi-Fi bağlantısı ise Bluetooth kapalıyken kararlı kaldı. Her adımı yalnızca ilgili belirti varsa uygulayın.','The 720p timing restored the picture. Corrupt configuration files required separate attention before Android reached the home screen. Wi-Fi stayed connected while Bluetooth was off. Use only the steps that match your symptoms.'))
 par(T('Bu bağımsız kılavuz tek kart revizyonunda yapılan onarımı belgeler. İmaj, sürücü veya kişisel yedek içermez. Cihaz çalışıyorsa kurtarma adımlarını atlayın.','This independent guide documents one board revision. It contains no firmware, drivers or personal backups. Skip recovery if your device works.'),True)
 end()

 page(2,T('720p projeksiyon kurtarma','720p projector recovery'),T('Donanımı doğrulayın ve yalnızca gereken işlemi seçin.','Identify the board and choose the least invasive recovery step.'))
 head(T('Bu kılavuz hangi cihaz için?','Does this guide match your projector?'))
 par(T('Tek bir Android 12 cihazında denenen işlemler burada belgelenmiştir. HY300 adı veya 8 GB kapasite tek başına uyumluluğu göstermez. Aynı kasada farklı paneller bulunabilir.','These steps document one Android 12 unit. The HY300 name or 8 GB capacity alone cannot establish compatibility. Identical housings may contain different panels.'))
 row(T('Anakart ve tarih','Board and date'),'HD300LP-V1.0   /   20251014')
 row(T('Kasa etiketi','Case label'),'720P-20251107.161708')
 row(T('İşlemci ve köprü','Processor and bridge'),'Rockchip RK3326-S   /   RK621')
 row(T('Panel ve bağlantı','Panel and interface'),'1280 x 720   /   LVDS   /   60 Hz')
 row('eMMC','Samsung KLM8G1WEMB-B031   /   8 GB')
 row(T('Kablosuz modül ve ses','Wireless and audio'),'Seekwave SWT6621   /   LTK5150')
 y+=11
 head(T('Belirtiye göre ilerleyin','Choose a path by symptom'))
 par(T('Işık ve fan çalışıyor, görüntü yok. Bu cihazda 1024 x 600 ayarlı kaynak imaj görüntü vermedi. Doğru panel zamanlamasını içeren 720p boot imajı logoyu geri getirdi. Sayfa 5’teki kontrolleri yapın.','Light and fan work but the screen is blank. The original 1024 x 600 configuration produced no picture on this unit. A 720p boot image with the matching panel timings restored the logo. Follow the checks on page 5.'))
 par(T('Smart Projector logosunda kalıyor. Panel görüntü verebiliyor. Tekrar imaj yazmadan önce sayfa 7’deki Android açılış kayıtlarını inceleyin.','Stuck on the Smart Projector logo. The panel can display an image. Check the Android boot logs on page 7 before flashing again.'))
 par(T('Menü açılıyor, Wi-Fi kopuyor. İmaj yazmayın. Sayfa 8’deki Bluetooth karşılaştırmasını uygulayın.','Home screen works but Wi-Fi drops. Skip flashing and run the Bluetooth comparison on page 8.'))
 head(T('Yazmadan önce','Before writing'))
 par(T('Windows, Rockchip USB sürücüsü, RKDevTool v2.69, veri kablosu ve kayıtlar için Android Platform Tools hazırlayın. Cihazın kendi boot bölümünü ve önemli verileri yedekleyin. Yedeğin okunabildiğini kontrol edin.','Prepare Windows, the Rockchip USB driver, RKDevTool v2.69, a data cable and Android Platform Tools for logging. Back up the original boot partition and important data. Confirm that the backup is readable.'))
 par(T('Donanım veya bölüm tablosu farklıysa durun. Yanlış adrese yazmak cihazın açılmasını engelleyebilir. Bu PDF imaj dosyası içermez.','Stop if the hardware or partition layout differs. Writing to the wrong address can prevent the device from booting. This PDF contains no firmware images.'),True)
 head(T('Tam kurtarma gerekiyorsa','If full recovery is necessary'))
 par(T('Bu vakada önce HY300_RK3326_sgo_full_raw_dump.img, sonra 720p boot yazıldı. Tam imaj 7.818.182.656 bayttır. Yalnızca doğrulanmış, uyumlu bir ham yedeği, ham eMMC yazabilen bir araçla LBA 0’dan geri yükleyin. Yazmayı doğrulayın ve Loader moduna dönün. Bu işlem tüm kullanıcı verilerini siler. Sistem sağlamsa bu adımı atlayın.','This repair used HY300_RK3326_sgo_full_raw_dump.img first, followed by the 720p boot image. The full image is 7,818,182,656 bytes. Restore only a verified, compatible raw backup starting at LBA 0 with a raw eMMC writer. Verify the write and return to Loader mode. This overwrites all user data. Skip this step if the system is intact.'))
 end()

 page(3,T('Yazmadan önce yedek alın','Back up before writing'),T('Windows   /   PowerShell   /   SHA-256','Windows   /   PowerShell   /   SHA-256'))
 head(T('01   Geri dönüş için gereken dosyalar','01   What to keep for rollback'))
 par(T('Kendi cihazınızın boot bölümünü, GPT tablosunu ve kişisel dosyalarını ayrı saklayın. Yedekleme aracınız başlangıç ve uzunluk istiyorsa birimleri kontrol edin. Aşağıdaki değerler yalnızca 4. sayfadaki tabloyla eşleşen cihaz için geçerlidir.','Keep your own boot partition, GPT layout and personal files separately. If your backup tool needs a start and length, check its units. These values apply only to a device matching the layout on page 4.'))
 row('boot','40 MiB   /   41,943,040 bytes')
 row(T('Tam kullanıcı alanı','Full user area'),'7,456 MiB   /   7,818,182,656 bytes')
 row(T('Dosya sistemi','File system'),'NTFS   /   exFAT')
 y+=12
 head(T('02   PowerShell ile dosyayı karşılaştırın','02   Compare the file in PowerShell'))
 par(T('İmajı arşivden çıkarın. Dosyanın bulunduğu klasörde PowerShell açın. Örnekteki adı elinizdeki dosyaya göre değiştirin.','Extract the image. Open PowerShell in its folder. Replace the example filename with the one you are checking.'))
 code('$img = ".\\boot_720p_adb_test.img"','(Get-Item -LiteralPath $img).Length','(Get-FileHash -LiteralPath $img -Algorithm SHA256).Hash')
 par(T('Boot için 41943040 beklenir. 64 karakterin tümünü sayfa 5 ile karşılaştırın. Büyük ve küçük harf farkı önemsizdir. Eşleşme dosyayı tanımlar, farklı bir anakartla uyumu kanıtlamaz.','Expect 41943040 for boot. Compare all 64 characters with page 5, ignoring letter case. A matching digest identifies the file, but cannot prove compatibility with another board.'))
 head(T('03   Tam imajı ayırt edin','03   Identify the full image'))
 code('HY300_RK3326_sgo_full_raw_dump.img','7a9add04f4de9a4c6dc54e726a136851395f46ad52f6513d271f4815407abc4e')
 par(T('Bu özet onarımda kullanılan 600p kaynak imajına aittir. Kendi yedeğiniz farklı olacaktır. Tam kullanıcı alanı imajı ayrı eMMC boot0, boot1 ve RPMB alanlarını kapsamaz. FAT32 tek dosyada bu boyutu desteklemez.','This digest identifies the original 600p source image. Your own backup will differ. A full user-area image excludes the separate eMMC boot0, boot1 and RPMB regions. FAT32 cannot store this file in one piece.'))
 par(T('ExportImage fail görülürse yedek tamamlanmamıştır. Hedef diskte boş alanı, dosya sistemini ve USB bağlantısını kontrol edin. Okunabilir bir yedek olmadan silme veya yazmaya geçmeyin.','If ExportImage fails, the backup is incomplete. Check destination space, file system and USB connection. Do not erase or write until you have a readable backup.'),True)
 end()
 page(4,T('Bölüm haritası ve adresler','Partition map and addresses'),T('Referans GPT   /   16 bölüm   /   Bitiş adresi dahildir','Reference GPT   /   16 partitions   /   End addresses are inclusive'))
 head(T('Adres ile uzunluğu karıştırmayın','Distinguish address from length'))
 par(T('Aşağıdaki değerler bu kartın yedeğinden okunmuştur. Önce cihazınızın GPT tablosuyla karşılaştırın. Bir LBA 512 bayttır. Sütunlardaki sayılar onaltılık tabandadır.','These values were read from the reference backup. Compare them with your own GPT first. Each LBA represents 512 bytes. The numbers below are hexadecimal.'))
 parts={'security': (8192, 16383), 'uboot': (16384, 24575), 'trust': (24576, 32767), 'misc': (32768, 40959), 'dtbo': (40960, 49151), 'vbmeta': (49152, 51199), 'boot': (51200, 133119), 'recovery': (133120, 354303), 'backup': (354304, 1116159), 'cache': (1116160, 1902591), 'metadata': (1902592, 1935359), 'logo': (1935360, 2066431), 'baseparameter': (2066432, 2068479), 'cust': (2068480, 2199551), 'super': (2199552, 7114751), 'userdata': (7114752, 15269823)}
 for j,vals in enumerate([(T('Bölüm','Partition'),T('İlk LBA','Start LBA'),T('Son LBA','End LBA'),T('Sektör','Sectors'))]+[(k,*[f'0x{x:08X}' for x in (lo,hi,hi-lo+1)]) for k,(lo,hi) in parts.items()]):
  dark=j==0 or vals[0]=='boot'
  box(42,y,511,21,ink if not j else teal if dark else pale if j%2 else '#F5F8FA')
  for x,v in zip([53,196,317,436],vals):txt(x,y+14,v,'M' if j else 'B',10,white if dark else ink)
  y+=21
 y+=12
 head(T('Örnek hesap   /   boot','Worked example   /   boot'))
 code('0x207FF - 0xC800 + 1 = 0x14000 = 81920 LBA','51200 x 512 = 26214400 bytes = 0x01900000','81920 x 512 = 41943040 bytes = 40 MiB')
 par(T('Başlangıç alanı LBA bekliyorsa 0x0000C800 kullanılır. Bayt konumunu aynı alana girmeyin. 0x00020800 recovery bölümünün ilk sektörüdür.','For an LBA start field, the value is 0x0000C800. Never enter the byte offset into that field. The next sector at 0x00020800 belongs to recovery.'),True)
 end()

 page(5,T('Boot bölümünü yükleme','Flashing the boot partition'),T('RKDevTool v2.69    /    Download Image    /    512 baytlık sektörler','RKDevTool v2.69    /    Download Image    /    512-byte sectors'))
 head(T('01   Loader bağlantısını ve GPT tablosunu doğrulayın','01   Verify the Loader connection and GPT layout'))
 par(T('Kartınıza uygun yöntemle Loader moduna girin. RKDevTool tek bir Loader cihazı göstermeli. ReadFlashInfo ile kapasiteyi, cihazın GPT tablosundan boot başlangıcını ve uzunluğunu ayrı ayrı kontrol edin.','Use the Loader entry procedure for your board. RKDevTool should show one Loader device. Check capacity with ReadFlashInfo, then independently verify the boot start and length in the device’s GPT.'))
 row('ReadFlashInfo','7456 MB   /   0xE90000 LBA')
 row(T('boot başlangıcı','boot start'),'0x0000C800 LBA   =   51200 LBA')
 row(T('boot uzunluğu','boot length'),'0x00014000 LBA   =   81920 LBA   =   40 MiB')
 y+=10
 head(T('02   Tek bir boot imajı seçin','02   Select one boot image'))
 par(T('USB üzerinden ADB tanısı için son kullanılan sürüm USB rolünü peripheral yapar. Android’de hata ayıklama izni ayrıca gerekir. Aşağıdaki ikinci satır SHA-256 değeridir.','The later build sets the USB role to peripheral for ADB diagnostics. Android debugging still requires authorization. The second line below is the SHA-256 digest.'))
 for i in ['adb','uart']:
  name='boot_720p_'+i+'_test.img'
  if i=='uart':par(T('İlk başarılı açılışta kullanılan UART sürümü harici SD denetleyicisini kapatır. USB sürümü de bu değişikliği devralır. Her ikisinde de harici SD kart çalışmayabilir.','The UART build used for the first successful boot disables the external SD controller. The USB build inherits this change. External SD cards may not work with either build.'))
  code(name,hashes[name])
 par(T('PowerShell ile seçtiğiniz dosyayı kontrol edin. Özet veya boyut farklıysa yazmayın.','Check the selected file in PowerShell. Stop if its digest or size differs.'))
 code('Get-FileHash -Algorithm SHA256 -Path .\\boot_720p_adb_test.img')
 head(T('03   Yalnızca boot satırını yazın','03   Write only the boot row'))
 par(T('Download Image ekranında diğer satırların işaretini kaldırın. Boot satırında seçtiğiniz dosyayı ve LBA adresini doğrulayın. Run ile başlatın. Başarı bildirimi gelene kadar gücü ve USB bağlantısını koruyun. Normal açılışta menüyü, HDMI girişini ve sesi sınayın.','In Download Image, uncheck every other row. Verify the file and LBA address on the boot row. Select Run. Maintain power and USB until success is reported. Boot normally and test the menu, HDMI input and audio.'))
 par(T('EraseFlash ve EraseLBA kullanmayın. Tam ham disk imajı kullanıcı verilerinin üzerine yazar. Bu imajı boot satırına veya Upgrade Firmware ekranına vermeyin.','Do not use EraseFlash or EraseLBA. A full raw disk image overwrites user data. Never load it in the boot row or the Upgrade Firmware screen.'),True)
 end()
 page(6,T('USB ve ADB bağlantısı','USB and ADB connection'),T('Windows   /   Android SDK Platform Tools   /   USB','Windows   /   Android SDK Platform Tools   /   USB'))
 head(T('01   Bağlantı modunu belirleyin','01   Identify the connection mode'))
 par(T('Loader, RKDevTool ile imaj işlemleri içindir. ADB ise Android açılırken veya çalışırken kullanılır. Loader modunda adb devices listesinin boş olması tek başına bir arıza belirtisi değildir.','Loader is used for image operations with RKDevTool. ADB is used during Android startup or normal operation. An empty adb devices list in Loader mode is expected.'))
 par(T('Normal açılışta geliştirici seçeneklerinden USB hata ayıklamayı açın. Veri taşıyan bir kablo ve cihazın desteklediği USB veri bağlantısını kullanın. İzin penceresinde yalnızca kendi bilgisayarınızı onaylayın.','Boot normally and enable USB debugging in Developer options. Use a data cable and the device’s supported USB data connection. Only authorize your own computer when prompted.'))
 head(T('02   Tek cihazla deneyin','02   Test with one device'))
 par(T('Platform Tools klasöründe PowerShell açın. Aşağıdaki sayfalarda adb komutu bulunamazsa aynı şekilde .\\adb.exe kullanın.','Open PowerShell in the Platform Tools directory. On subsequent pages, use .\\adb.exe in place of adb if it is not on your PATH.'))
 code('.\\adb.exe version','.\\adb.exe devices -l','.\\adb.exe shell getprop sys.boot_completed')
 head(T('03   Çıktıya göre ilerleyin','03   Interpret the result'))
 for k,tr,en in [('device','Bağlantı hazır. Açılış durumunu ayrıca kontrol edin.','Ready. Check boot completion separately.'),('unauthorized','Ekrandaki hata ayıklama iznini kontrol edin.','Check the authorization prompt on screen.'),('offline','ADB sunucusunu yeniden başlatıp tekrar deneyin.','Restart the ADB server and retry.'),(T('Boş liste','Empty list'),'USB rolünü, kabloyu ve sürücüyü kontrol edin.','Check USB role, cable and driver.')]:row(k,T(tr,en))
 y+=9
 code('.\\adb.exe kill-server','.\\adb.exe start-server','.\\adb.exe devices -l')
 par(T('Bu komutlar bilgisayardaki diğer ADB oturumlarını da keser. Birden fazla cihaz görünüyorsa hedefi adb -s SERI_NO shell komutuyla seçin.','Restarting the server interrupts other ADB sessions on the PC. With multiple devices listed, select the target using adb -s SERIAL shell.'))
 par(T('Windows Kod 43 gösterirse yazma başlatmayın. USB aygıtı tanınana kadar bağlantı sorununu çözün. İmaj yazımı sürerken kabloyu çıkarmayın.','Do not start flashing if Windows reports Code 43. Resolve USB detection first. Never unplug a cable during a write.'),True)
 end()
 page(7,T('Logoda kalan Android','Android stuck at the logo'),T('Smart Projector   /   system_server   /   PackageManager','Smart Projector   /   system_server   /   PackageManager'))
 head(T('Önce çökme kaydını saklayın','Save the crash evidence first'))
 par(T('Logo panelin görüntü verebildiğini gösterir. ADB kısa süre görünüyorsa bilgisayarda terminali önceden açın. Yalnızca bir yetkili cihaz bağlıyken komutları sırayla çalıştırın.','The logo confirms the panel can display a picture. If ADB appears briefly, prepare a terminal in advance. Run these commands in order with one authorized device attached.'))
 code('adb wait-for-device','adb logcat -b crash -d -v threadtime > crash.txt','adb logcat -b main -b system -d -v threadtime > boot.txt','adb shell getprop sys.boot_completed')
 par(T('İlk komut bağlantıyı bekler. Beklemeyi Ctrl+C ile durdurabilirsiniz. Sonuç 1 ise açılış tamamlanmıştır. Boş sonuç tek başına bozuk bir dosyayı göstermez.','The first command waits for a connection. Press Ctrl+C to stop waiting. A final result of 1 indicates boot completion. An empty result alone cannot identify a corrupt file.'))
 code('Select-String -Path crash.txt,boot.txt -Context 3,6 -Pattern (','  "system_server|VersionInfo.sdkVersion|Failed to read roles.xml"',')')
 head(T('Bu cihazda hangi kayıtlar belirleyiciydi?','Which evidence mattered on this unit?'))
 par(T('1. PackageManager başlarken system_server çöktü. VersionInfo.sdkVersion kaydı ile birlikte ilk XML dosyasında hata raporu metni bulundu. İkinci XML dosyası da ayrıştırılamadı.','1. During PackageManager startup, system_server crashed with VersionInfo.sdkVersion. The first XML contained an error report and the second XML failed to parse.'))
 code('/data/system/packages.xml','/data/system/users/0/package-restrictions.xml')
 par(T('2. İlk onarımdan sonraki açılışta Failed to read roles.xml kaydı çıktı. Bu kez aşağıdaki dosya incelendi.','2. The next boot reported Failed to read roles.xml. This pointed to the file below.'))
 code('/data/misc_de/0/apexdata/com.android.permission/roles.xml')
 par(T('Bu vakada yetkili bakım erişimiyle bozuk kayıtlar silinmeden yedek adlara taşındı. Android dosyaları yeniden oluşturdu ve menü açıldı. Bu onarım /data üzerinde yapıldı. Boot imajını değiştirmek bu dosyaları düzeltmez.','With privileged maintenance access, corrupt files were renamed and kept as backups. Android regenerated them and reached the menu. This repair affected /data. Changing boot alone does not repair those files.'))
 par(T('Normal ADB erişimi yeterli olmayabilir. Doğrulanmış bozulma ve yedek yoksa dosyaları değiştirmeyin. İzinler ve uygulama tercihleri sıfırlanabilir.','Normal ADB may lack access. Do not modify files without confirmed corruption and a backup. Permissions and app preferences may reset.'),True)
 end()
 page(8,T('Wi-Fi bağlantısını sınama','Testing Wi-Fi stability'),T('SWT6621   /   Aynı ağ, aynı konum, tek değişken','SWT6621   /   Same network, same location, one variable'))
 head(T('Ağ görünüyor ama bağlantı kurulamıyor','The network is visible but cannot be joined'))
 par(T('Önce Android ağ ayarlarında kayıtlı ağı unutup yeniden ekleyin. Gerekirse ikinci bir ağ deneyin. Bu cihazda Android Wi-Fi yapılandırmasını yeniden oluşturduktan sonra ilk bağlantı sağlandı. Bağlandıktan sonra yaşanan kopma ayrı bir sorundu.','Forget the saved network in Android settings and add it again. Try a second network if needed. This unit first connected after Android regenerated its Wi-Fi configuration. Disconnections after joining were a separate issue.'))
 head(T('Bağlantı 20 saniye içinde kopuyor','Connection drops within 20 seconds'))
 par(T('Testi USB üzerinden izleyin. Kablosuz ADB, Wi-Fi kesildiğinde kaybolabilir. Bluetooth kumanda kullanıyorsanız başlamadan önce alternatif bir kontrol yöntemi hazırlayın.','Monitor over USB. Wireless ADB may disappear when Wi-Fi drops. If your remote uses Bluetooth, arrange a second way to control the device before testing.'))
 for j,tr,en in [('A','Bluetooth’u kapatın. Wi-Fi’yi kapatıp açın. Aynı ağda en az 3 dakika video oynatın.','Turn Bluetooth off. Cycle Wi-Fi. Stream video for at least 3 minutes on the same network.'),('B','Yalnızca Bluetooth’u açın. Bağlantının koptuğu saniyeyi ve hata mesajını kaydedin.','Turn only Bluetooth back on. Record the time of any disconnection and the error message.'),('C','Kopma olursa Bluetooth’u tekrar kapatın. Wi-Fi’yi yenileyin ve testi yeniden yapın.','If Wi-Fi drops, turn Bluetooth off again. Cycle Wi-Fi and repeat the test.')]:
  par(j+'   /   '+T(tr,en))
 code('adb shell settings get global bluetooth_on','adb shell ip addr show wlan0','adb shell dumpsys connectivity > network.txt','adb logcat -d -v time > wifi.txt')
 par(T('network.txt içinde Wi-Fi bağlantısına ait VALIDATED kaydını arayın. IP alınması tek başına interneti doğrulamaz. wifi.txt içinde kopma zamanını sürücü olaylarıyla karşılaştırın.','Look for VALIDATED on the Wi-Fi network in network.txt. An assigned IP alone does not prove internet access. Compare disconnect times with driver events in wifi.txt.'))
 head(T('Ölçüm sonucu ve sınırlar','Observed outcome and limits'))
 row(T('Bluetooth açık','Bluetooth on'),T('Yaklaşık 14 saniyede kopma','Drop after about 14 seconds'))
 row(T('Bluetooth kapalı','Bluetooth off'),T('Yaklaşık 10 dakika kesintisiz','About 10 minutes without a drop'))
 y+=8
 par(T('BT BSPASSERT ve CP RESET fail olayları aynı zaman aralığında gözlendi. Bluetooth’u kapalı tutmak bu cihazda geçici çözüm oldu. Bluetooth aksesuarları bu sırada kullanılamaz.','BT BSPASSERT and CP RESET fail appeared in the same interval. Leaving Bluetooth off was a workaround on this unit. Bluetooth accessories are unavailable while it is off.'),True)
 end()
 page(9,T('Hız ayarları ve son kontrol','Performance and final checks'),T('Geri alınabilir ayarlar   /   İşlev testi   /   Geri dönüş','Reversible settings   /   Functional tests   /   Rollback'))
 head(T('Geçişleri kısaltın','Shorten interface transitions'))
 par(T('Geliştirici seçeneklerinde önce mevcut değerleri not edin. Bu cihazda üç değer de 1x idi. Menüde aşağıdaki ayarları 0,5x yapın ve birkaç uygulama açıp kapatın. Gerekirse kaydettiğiniz değerlere dönün.','Write down the current values in Developer options. On this unit all three started at 1x. Set the following options to 0.5x and try opening and closing apps. Restore the original values if needed.'))
 row(T('Pencere animasyonu','Window animation'),'window_animation_scale       1.0 -> 0.5')
 row(T('Geçiş animasyonu','Transition animation'),'transition_animation_scale   1.0 -> 0.5')
 row(T('Animatör süresi','Animator duration'),'animator_duration_scale      1.0 -> 0.5')
 y+=12
 head(T('Bellek ve depolamayı ayrı değerlendirin','Check memory and storage separately'))
 code('adb shell cat /proc/meminfo | findstr "MemTotal MemAvailable"','adb shell cat /proc/swaps','adb shell df -h /data')
 par(T('MemAvailable kullanılabilir belleğin tahminidir. Bu cihazda zram0 zaten açıktı. /data satırı dosya alanını gösterir. Geçiş sürelerini azaltmak RAM eklemez. Test sırasında sistem servislerinin kaldırılması gerekmedi.','MemAvailable estimates usable memory. This device already had zram0 enabled. The /data row shows file storage. Shorter transitions do not add RAM. No system services needed removal during testing.'))
 head(T('Teslim öncesi kontrol','Acceptance checklist'))
 for tr,en in [('Normal yeniden başlatmada Android menüsü açılıyor.','The Android home screen appears after a normal restart.'),('HDMI kaynağı görüntü veriyor ve Geri tuşu menüye dönüyor.','HDMI shows a signal and Back returns to the menu.'),('Kumanda, ses ve güç tuşları çalışıyor.','The remote, volume and power buttons work.'),('Wi-Fi yeniden bağlanıyor ve video kesintisiz oynuyor.','Wi-Fi reconnects and video playback remains stable.'),('USB hata ayıklama iş bitince kapatıldı.','USB debugging is turned off after testing.')]:
  c.setStrokeColor(HexColor(teal));c.rect(44,842-y-12,10,10);txt(66,y+11,T(tr,en));y+=23
 y+=8
 head(T('Geri dönüş sınırı','Rollback limits'))
 par(T('Sadece boot değiştiyse aynı cihazdan alınan özgün boot yedeğini, bölüm adresini tekrar doğrulayarak geri yükleyin. Tam disk yazıldıysa yalnızca boot dosyası önceki verileri geri getirmez. Kişisel imajları ve ham kayıtları paylaşmayın.','If only boot changed, verify its location again and restore the original boot backup from that device. After a full disk write, restoring boot alone cannot recover previous data. Keep personal images and raw logs private.'),True)
 end()
 page(10,T('Teknik ek ve kaynaklar','Technical appendix and sources'),T('DTB   /   LVDS   /   /panel/display-timings/timing0','DTB   /   LVDS   /   /panel/display-timings/timing0'))
 head(T('Panel zamanlaması nasıl değişti?','How did the panel timing change?'))
 par(T('Aşağıdaki değerler kaynak ve 720p boot imajlarındaki cihaz ağacından okundu. Son sütun bu kartta görüntü veren ayardır.','These values were read from the device trees in the source and 720p boot images. The right column produced a picture on this board.'))
 for k,l,r in [('DTB','600p','720p'),('hactive / vactive','1024 x 600','1280 x 720'),('clock-frequency','40,260,000 Hz','59,415,600 Hz'),('H front / sync / back','20 / 20 / 20','20 / 20 / 20'),('V front / sync / back','10 / 2 / 7','10 / 2 / 7')]:
  box(42,y,511,24,pale);txt(53,y+16,k,'B',10,teal);txt(247,y+16,l,'M',10);txt(402,y+16,r,'M',10);y+=26
 y+=8
 code('H = 1280 + 20 + 20 + 20 = 1340','V =  720 + 10 +  2 +  7 =  739','1340 x 739 x 60 = 59,415,600 Hz')
 par(T('60 Hz tasarım hedefidir. Bu hesap panelin gerçek yenileme hızının ölçümü değildir. Farklı panel için bu değerleri kopyalamayın.','60 Hz is the design target. This calculation does not measure the actual panel refresh rate. Do not copy these timings to a different panel.'))
 head(T('USB ve SD denetleyicisi farkları','USB and SD controller differences'))
 row('boot_720p.img','USB = otg          SD = okay')
 row('..._uart_test.img','USB = otg          SD = fail')
 row('..._adb_test.img','USB = peripheral   SD = fail')
 y+=8
 par(T('USB sütunu /usb@ff300000 düğümündeki dr_mode alanıdır. SD sütunu /dwmmc@ff370000 düğümündeki status alanıdır. Buradaki fail, DTB içinde kayıtlı değerdir. Donanım arızası teşhisi değildir.','USB shows dr_mode at /usb@ff300000. SD shows status at /dwmmc@ff370000. Here fail is the literal value stored in the DTB. It does not diagnose a physical fault.'))
 head(T('Kaynaklar ve kapsam','Sources and scope'))
 par(T('Kart bilgileri, GPT, imaj özetleri ve test sonuçları tek cihazın onarım kayıtlarından alındı. Aşağıdaki Android belgeleri araç kullanımını açıklar.','Board details, GPT, digests and test results come from a single repair. The Android documentation below covers tool usage.'))
 for url in ['https://developer.android.com/tools/releases/platform-tools','https://developer.android.com/tools/adb','https://developer.android.com/tools/logcat']:
  txt(42,y+11,url,'M',10,teal);c.linkURL(url,(42,842-y-15,440,842-y),relative=0);y+=18
 end();c.save()
 r=PdfReader(path);assert len(r.pages)==10 and len(r.outline)==10
 text=' '.join(p.extract_text() for p in r.pages)+str(r.metadata)
 assert len(r.pages[0]['/Annots'])==10
 for j,an in enumerate(r.pages[0]['/Annots']):
  assert an.get_object()['/Dest'][0].idnum==r.pages[j].indirect_reference.idnum
