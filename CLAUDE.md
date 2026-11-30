# constara-automation

Constara tətbiqinin sosial şəbəkə avtomatlaşdırması. Hazırda **@constara.app** Instagram hesabına avtomatik paylaşma işləyir, Facebook səhifəsi **Constara.app**-a da (2026-11-08-dən) avtomatik paylaşır. İstifadəçi (Orxan) Azərbaycanca yazır və Türkiyədə yaşayır. Cavablar Azərbaycanca və qısa olsun. Format və axın `README.md`-dədir.

> **Repo adı 2026-11-15-də `constara-instagram` → `constara-automation` dəyişdi** (GitHub köhnə linkləri yönləndirir; secret-lər/Actions eynidir). Köhnə sessiyalarda qovluq `/home/user/constara-instagram` ola bilər.

## 🛑 MUTLƏQ QAYDA #1 (istifadəçi 11-16: «göstərməmiş mp4-ə çevirmə… kəskin qayda qoy») — HƏR ŞEYDƏN ÜSTÜN
**YENİ TİP / YENİ FORMAT / YENİ SSENARİ quruluşu olan heç bir video istifadəçiyə CANLI HTML önizləmə göstərilmədən və «render et / olar» cavabı alınmadan MP4-ə render EDİLMİR və plana YAZILMIR.**
- Addımlar: ssenari (qısa) → `python3 video-src/_metafor/onizleme.py <scratch> <out.html>` → SendUserFile display=render → **CAVAB GÖZLƏ**. Fonda da render başlatma.
- Gecə işçisi: yeni tipin önizləməsini göndərir və o slotu **sübut olunmuş formatla** (bölünmüş ekran) doldurur. Yeni tip yalnız təsdiqdən SONRA növbəti günün planına düşür.
- «Avtomatik plan bu qaydaya düşmür» istisnası yeni tiplər üçün LƏĞV edilib. İstisna yalnız artıq təsdiqlənmiş formatın (bölünmüş ekran 2D siluet) yeni mövzusudur.
- **İstisna (istifadəçi 11-30): TEST XƏTTİ** — araşdırma agentinin gündəlik Trial Reels test videosu önizləməsiz birbaşa paylaşılır (yalnız izləməyənlərə göstərilir). Əsas xəttə keçən yeni format yenə bu qaydaya tabedir.
- Pozuntu (11-16): M22 chat POV önizləməsiz render olundu və plana yazıldı → istifadəçi rədd etdi («ancaq mətn oxuyacaq insanlar», animasiya istəyir). Chat/mətn ekranı tipli videolar RƏDD.

## 🎯 SƏHİFƏ STRATEGİYASI (istifadəçi 11-19, YENİ — köhnə «hər videoda Constara qrafiki» qaydalarından ÜSTÜN)
Məqsəd **səhifəni böyütmək**. Videolar Constara reklamı deyil: motivasiya, intizam, finans, bacarıqlar, psixologiya və s. mövzularda **maraqlı ssenari + gözəl animasiya** ilə izləyicini çəkib saxlamaq. +1/−5 qrafik sonluğu məcburi deyil. Constara videosu yalnız istifadəçi xüsusi deyəndə hazırlanır. Ssenari qaydası: `.claude/skills/ssenari/SKILL.md` §6.

## 🔬 TEST XƏTTİ + ARAŞDIRMA AGENTİ (istifadəçi 11-30)
«~1000 baxışda sükanı saxla, amma sürətli viral üçün yeni format/ssenari yoxla.» Əsas xətt: gündə 2 video (gecə işçisi, dəyişmir). Test xətti: gündə +1 video, **Instagram Trial Reels** (`plan/<tarix>-test.json`, `"trial": true`, yalnız IG, `SS_PERFORMANCE` ilə yaxşı işləsə izləyicilərə açılır). Hər gün 21:41 TR təzə sessiya = araşdırma agenti: öz rəqəmləri + YouTube Shorts outlier-ləri/web araşdırma → sabahkı test videosu → `test-jurnali.md`. Agent **azaddır** (fiqur, rəng, axış, səs, uzunluq — hər şey), yalnız kopyalama yox. Təlimat: `video-src/_alet/arastirma-agenti.md`, trigger `trig_01SJNi1maWFMSyg3XJvLgzDq` (hər firing təzə sessiya). Qalib format → istifadəçiyə əsas xəttə keçmə təklifi.

## ❤️ EMOSİYA = HİSSƏ ZƏRBƏ VURAN HEKAYƏ (istifadəçi 11-30) — HƏR VİDEODA
İstifadəçi: «emosiya deyəndə üz mimikası nəzərdə tutmurdum, hisslərə zərbə vuracaq videolar». Hər video: konkret risk (simvolik əşya — cibdəki üzük), hamıya tanış ağrı (xəyanət, peşmanlıq, vaxt), zərbədə **sükut + əşyanın yaxın planı**, dib → mübarizə → qayıdış, hekayəni yenidən çərçivələyən **son cümlə** («SHE LOOKED UP. / HE DIDN'T LOOK DOWN.»). Qayda: ssenari skill-i §5a. Nümunə: T02 «Nərdivan» v3. Üz kadrları (`t02_cu.js`) yalnız köməkçi. İstifadəçi hekayə tərzini istəyir → hekayə seriyası test xəttində (həftədə ≥1).

## 💡 İŞIQLI ÜSLUB (11-18-dən): bölünmüş ekran işıqlı mühərrik = `video-src/_metafor/m26_scene.html` (rəngli personaj `pal`, ağ kartda qrafik); nümunələr M26–M30. M28 «10 səhifə» timelapse (yeni tip) önizləməsi `onizleme/` — istifadəçi təsdiqi gözlənilir.

## 💡 SSENARİ SKILL-İ (istifadəçi 11-17: «videolar çox qaranlıqdır, daha başa düşülən, bəsit, hamıya xitab edən»)
Hər yeni video ssenarisi əvvəl `.claude/skills/ssenari/SKILL.md` qaydaları ilə yazılır: səssiz 3 s-də aydın, hamıya aid gündəlik vəziyyət, **işıqlı/gündüz səhnə (tam qara fon və yalnız siluet YOX)**, ekranda ≤1 qısa sətir. Bu, aşağıdakı «gecə, siluet, qara fon» üslub qeydlərindən ÜSTÜNDÜR.

## 🚀 Yeni sessiyanın başlanğıcı
1. Bu faylı oxu (avtomatik yüklənir). «Yol xəritəsi» bölməsi növbəti işi göstərir (FB hazırdır; növbəti: yol xəritəsi §2).
2. **Tətbiqin məlumatı lazımdırsa** (yeni funksiya postu, video mühərriki, strategiyanın tam mətni), `OrkhanMirab/Constara` reposunu
   `add_repo` ilə **read** girişi ilə qoş və `/home/user/life-analytics` qovluğuna klonla. Adi karusel üçün aşağıdakı qısa məlumat kifayətdir.
3. Meta tərəfindəki addımları (Business Settings, use case, token) istifadəçi skrinşotlarla addım-addım edir. Hər dəfə bir addım ver,
   skrinşotu gözlə. Token və secret-ləri **heç vaxt** çata yazdırma: onlar yalnız GitHub Secrets-ə və istifadəçinin `.env` faylına gedir.
4. Bu sessiyada Python 3 + Pillow + ffmpeg + Inter Display şrifti (`/usr/share/fonts/opentype/inter/`) var. Karusel Pillow ilə, video ffmpeg ilə hazırlanır.
5. ~~Hər real postu əvvəl göstər~~ → **2026-11-09-dan istifadəçi qərarı: göstərmədən hazırla və dərhal paylaş**, sonra linkləri + MP4 + TikTok/YouTube mətnini göndər (aşağıda «İstifadəçinin qərarı»). İstisna: Meta/token/kod dəyişikliyi kimi riskli işlər.
6. Hər tamamlanmış addımdan sonra bu faylı yenilə (yol xəritəsində ✅). İstifadəçi istənilən an yeni sessiyaya keçə bilər.

## 📍 Harada qaldıq (2026-11-09 axşam, sessiya bağlandı)
**Edilənlər:** FB avtomatik paylaşma hazır (şəkil/karusel/Reels hər iki platformada ✅). 2 gündə paylaşılanlar: stock chart şəkli, v15 (scroll), v16 (vape), v17 (şəkər), v18 (içki), 2 karusel (craving wave, discipline signs) — linklər «Paylaşılan videolar»-da.
**Növbəti işlər (prioritet sırası):**
1. **Yeni format: «Xal testi» videosu** (istifadəçi «başla» deyəndə; təklif qəbul edilməyib, amma gözlənilir). v15–v18 eyni şablondur — növbəti video fərqli formatda olsun.
2. **Statistika:** v14–v18 + karusellərin rəqəmləri yoxdur. İstifadəçi ya rəqəmləri göndərir, ya da private repo `constara-stats` açıb `IG_ACCESS_TOKEN`/`IG_USER_ID` secret-lərini qoyur → workflow insights çəkir (yol xəritəsi §2). Rəqəmlər gələndə Constara `marketing/VIDEO-QAYDALARI.md` §4-ə yazılmalıdır — bu sessiyadan Constara-ya yazmaq RƏDD edilir → istifadəçiyə de ki, Constara sessiyasında yazdırsın, ya da cədvəli burada `stats.md`-də saxla.
3. İstifadəçi səhərki 2 test postunu (test karusel, test Reels, 2026-11-08) telefondan silməlidir — xatırlat.
4. YouTube/TikTok-a istifadəçi əl ilə yükləyir: ümumi YouTube açıqlaması linksizdir (istifadəçi: «xarici bağlantı hələlik olmayacaq»); başlıq ≤100 simvol, hər videoya ayrıca başlıq.

**Video hazırlamaq (bulud, hər sessiyada, ~5 dəq qurulum):**
- Constara reposunu read ilə klonla (yuxarıdakı qayda) — `marketing/sablon/build.py`, `marketing/render.mjs`, `head.html`, `peep.json`, `rig.js`, `poses.json` oradadır.
- Diktor: `pip install kokoro-onnx soundfile` + `kokoro-v1.0.onnx` və `voices-v1.0.bin` (`https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/<fayl>`), səs `am_michael`, speed 0.95. `vo.py` → `vo.b64` + `cues.json`.
- Şablon: `video-src/v16-quitting-vaping/body.html` (v08 formulası, 7 cue). Yeni mövzu: `video-src/_alet/mk.py <scratch> <ad> <cfg.json>` (nümunə `v17.json`/`v18.json`: başlıq, şrift ölçüsü — uzun başlıqda 36–42px, rəng, tətbiq sətri, №1 caption, 7 diktor cümləsi).
- Yığ: Constara kökündən `python3 marketing/sablon/build.py <body> <cues.json> <vo.b64> <out/index.html> "<ad>"`. Yoxla: `video-src/_alet/snap.mjs` (qlobal playwright, yolu dəyiş) → montage.
- Render: `render.mjs`-i scratch qovluğuna köçür (`<scratch>/vid/render.mjs` + `<scratch>/vid/<ad>/index.html`), `NODE_PATH=$(npm root -g) node render.mjs <ad>` (~8 dəq) → ffmpeg crf 24 ilə kiçilt (~4,5 MB).
- **Tələ:** gözləmə döngəsində `pgrep -f "<fayl adı>"` öz-özünü tapır və sonsuz gözləyir — log faylında «Hazır» sözünü yoxla.
- Karusel: Pillow, `video-src/carousel-*/car*.py` nümunələri (tünd brend, 1080×1350, 7 slayd, son slayd saxlanılası checklist).

## ▶️ YouTube Shorts avtomatik (2026-11-15, qurulur)
- Google Cloud layihəsi `constara-youtube` (istifadəçinin şəxsi hesabında), YouTube Data API v3 ✅, OAuth External **In production** ✅ (logo YOX — logo verification tələb edir), Branding: home/privacy/terms = Constara saytı (`/privacy.html`, `/terms.html`), domen `life-analytics-jade.vercel.app`. Client «constara-uploader» (Web, redirect OAuth Playground). Token Constara kanalının hesabı ilə, scope yalnız `youtube.upload`.
- Secrets: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` ✅ (11-15 qoyuldu). İlk real sınaq ✅ 11-15 19:57 TR: M19 → https://www.youtube.com/shorts/tvJkWzVdObA (private, işləyir). 20:30 M07-dən etibarən hər Reels avtomatik YouTube-a da gedir. Repo variable `YT_PRIVACY` (susmaya görə `private`).
- Kod: `paylas.py` `publish_youtube` — yalnız reels, secret-lər varsa avtomatik platformaya düşür (açıq `platforms` siyahısında yoxdursa getmir). Başlıq = `yt_title` və ya caption-un 1-ci sətri + `#Shorts` (≤100), açıqlama = caption (linksiz), Made for kids = false.
- **Audit gözlənilir:** auditsiz layihədə API yükləmələri **private** qalır → istifadəçi Studio-da public edir/schedule qoyur (gündə 1–2, birdən çox açmasın). Növbəti: YouTube API Services audit formu (privacy səhifəsinə YouTube API + Google Privacy Policy linki əlavə olunmalı — Constara sessiyasında), təsdiqdən sonra `YT_PRIVACY=public`.

## ⭐⭐ ƏSAS VİDEO FORMATI: «2D premium siluet» (istifadəçi 2026-11-15: «əladır, bu formatı yadda saxla, belə videolar hazırlayaq»)
- Nümunə/mühərrik: **M17 «Yol» 2D** — `video-src/_metafor/m17_scene2d.html` + `m17_yol2d.py` (TL/səs/diktor `m17_yol.py`-dan). Render: `python3 m17_yol2d.py <scr> --tts /home/user/kokoro` (səs) → `cp render.mjs <scr>/` → `NODE_PATH=$(npm root -g) node render.mjs <scr>` (~4 dəq, 780 kadr) → ffmpeg `-crf 25 -maxrate 3.5M -bufsize 7M` (~7 MB; dənə səbəbindən crf 20 = 26 MB). Önizləmə: `onizleme.py` (1 MB, telefonda açılır).
- Üslub: gecə, **real insan siluetləri yan görünüşdə** (profil üz, bədən forması, çəkmə, aksesuar: çanta/papaq/eynək), **rim işıq** (isti fənər/soyuq lampa/ay; `litFigure`), IK yeriş (ayaq sürüşmür), qat-qat dağlar, ulduz/ay, dənə+vinyet, kəsimli kadrlar (geniş → yaxın → geniş), sonda geri çəkilmə ilə «mənzərə = Constara qrafiki». Mətn: yuxarıda monospace caption + DAY/SCORE HUD, diktor am_michael 0.92, CTA «Send this to…» + `@constara.app`.
- **RƏDD edilənlər:** 3D (three.js, manekən/X Bot — «adama oxşamır», «3d istəmirəm»); çubuq fiqurlar artıq zəif sayılır. Yeni metaforları bu 2D mühərriklə qur (personaj/səhnə funksiyalarını təkrar istifadə et).
- **M17 «Yol» 2D paylaşıldı** 2026-11-15 12:42 TR: IG https://www.instagram.com/reel/Dfwe4YJDerk/ · FB https://www.facebook.com/reel/29699747562942723/
- **M18 «Alqış»** (11-15, `m18_alqis.py` + `m18_scene2d.html`): izdiham güllür → unudur (telefonlar) → zirvədə şəfəq → alqış; «Same people. Different view.» Yenilik: izdiham (güzgü/ölçü/saç variantları), şəfəq+günəş rim, baloncuklar, sintetik alqış. Paylaşıldı 15:02 TR: IG https://www.instagram.com/reel/Dfwu7I5iYKo/ · FB https://www.facebook.com/reel/1608902817094394/
- **M19 «Göl»** (11-15, `m19_gol.py` + `m19_scene.html`): M14-ün bölünmüş ekranı (1.2K baxış!) + insan siluetləri — THE SWIMMER vs THE READER. Paylaşıldı 19:02 TR: IG https://www.instagram.com/reel/DfxKZc5CCYe/ · FB https://www.facebook.com/reel/1934172024225034/
- **M20 «Divar»** (11-16, `m20_divar.py` + `m20_scene.html`): THE BUILDER vs THE SCROLLER — divarın üst xətti = qrafik, Day 30 çöküş, telefon işığı. **M21 «Zəngli saat»** (`m21_saat.py` + `m21_scene.html`): THE RISER vs THE SNOOZER — yol = qrafik, səma gecə→şəfəq. Hər ikisi M19 mühərrikinin (insan, IK, litFigure, panel, caption) üstündə; səhnə funksiyaları `TOP_PANEL`/`BOT_PANEL`, etiketlər `TL.labels`. **11-16 analizi: bölünmüş ekran 2/2 partladı, 11 s loop zəif → əsas format = bölünmüş ekran 2D siluet** (oyrenilenler.md qayda 7–8).
- **M23 «Bir çəkiliş»** (11-16, YENİ TİP, `m23_bircekilis.py` + `m23_scene.html`): fasiləsiz kamera, divan → qalxır → fəsillər (yağış −5, qar, çiçək, şəfəq), iz = qrafik, «◀◀ REWIND» → yenə divan (loop). İstifadəçi önizləməni bəyəndi («xoşuma gəldi»), 11:25 TR paylaşıldı: IG https://www.instagram.com/reel/Dfy61Sogu3f/ · FB https://www.facebook.com/reel/1122968890333112/ · YT https://www.youtube.com/shorts/QJyKd_Y-Fcs (private). Render tələsi: izi yalnız ekranda görünən aralıqda çək (əks halda shadowBlur ilə 3000 seqment → render 5× yavaş).
- **İstifadəçi qaydası (11-15):** dirsəklər/dizlər tərs olmasın — `solve()`-də bazu ≤20° arxaya limiti; krol qolu: faza həmişə irəli. Yeni pozada qolları yaxından yoxla.
- Fon: M14 «Fənər» (Starter vs Planner) 130 tavanını keçən ilk metafor oldu (219 baxış, ikinci dalğa) → «X vs Y qarşıdurma + sayğac + sonda açılış» quruluşu.

## ⭐ YALNIZ METAFOR ÜSLUBU (istifadəçi, 2026-11-13 16:36, ƏN ÜSTÜN QAYDA)
İstifadəçi («moonshotmotion» hesabının skrinşotları ilə): «Artık sadece bu tarz postlar, reelsler paylaşacağız.»
- Üslub: **qara fon, parlayan ağ fiqur (stick figure, əks/reflection), bir güclü vizual metafor** (kibrit/odun, daş + çəkic zərbələri, qrafik çöküşü, pilləkən, ox atan «bad habits», il dairəsi sayğacı), az mətn (yuxarıda 1 qısa sətir, monospace/serif etiketlər), isti işıq aksenti (narıncı/qızıl), yavaş kamera.
- Mühərrik: `video-src/_metafor/` (M01 «Bank», M10 «Kibrit və odun», ideyalar `ideyalar.md`). Kino, Xal testi, «3 signs», karusel, story — **artıq paylaşılmır** (arxivdə qalır).
- **Kopyalama YOX:** başqa hesabın konkret səhnəsini/mətnini təkrarlama — eyni janrda, öz metaforumuz, Constara-nın +1/−5 və həyat qrafiki ideyasına bağlı.
- İstifadəçi skrinşot atanda: o hekayənin **mesajına** uyğun YENİ, original metafor qur (eyni mövzu, fərqli səhnə).
- **Strategiya (istifadəçi 11-13):** metafor videoları **səhifəyə izləyici çəkmək** üçündür (hiss + göndərmə: CTA «Send this to…/Tag…», sonda `@constara.app`); **arada bir app videosu** həmin izləyiciləri tətbiqə çəkir (LINK). Əksər videolarda LINK yox.
- İstifadəçi «eyni dostlar şəklində» istədi (moonshotmotion «dostlar masada» reelsi): hekayə eyni saxlanıldı, səhnə öz — **M11 «Son şəkil»** (`video-src/_metafor/m11_photo.py` + `m11_scene.html`): hər yaşda dostlarla şəkil (taymer → flaş → polaroid ipə), 12 → 7 → 4 → 3 → 60-da tək → bir köhnə dost gəlir → qızılı polaroid. Masa/şam/qədəh/«AGE NN»/onların caption-u kopyalanmır (Instagram kopya məzmunun reach-ini kəsir).
- Metafor render: `python3 m11_photo.py <scr>` → `cp render.mjs <scr>/` → `NODE_PATH=$(npm root -g) node render.mjs <scr>` (kadrlar) → `ffmpeg -framerate 30 -i frames/f%05d.jpg -i audio.wav -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest out.mp4`. `pip install scipy` lazımdır.

## 🧪 DAİMİ YARADICILIQ — video mexanizmini HƏR GÜN inkişaf etdir (istifadəçi, 2026-11-12, MÜTLƏQ)
İstifadəçi: «tez-tez belə kreativ şeylər et. Bir şablon üzərindən getmək pis olur. Fərqli şeylər sınayıb ən yaxşısını tapmalıyıq. Video mexanizmini daima inkişaf etdir.»
- **Bir şablonda ilişib qalma.** Hər gecə planla yanaşı mühərrikə ən azı **1 yaradıcı yenilik** gətir (yeni səhnə, yeni kamera hərəkəti, yeni musiqi əhvalı və ya ritm, yeni hook quruluşu, yeni keçid, yeni personaj pozası) və onu həmin günün videolarından birində sına.
- **Hər həftə ən azı 1 tam yeni format** (məs. telefon POV, Gün 1 vs Gün 30, kinetik qrafik loop, sual-cavab, «gələcək mən» məktubu) — `kino-arastirma.md`-yə ideya və nəticəni yaz.
- Ardıcıl 2 gün eyni format və eyni vizual olmasın. Hər yeni format 2 videoda sınanır → rəqəmlər (`analiz.py`) → qalib qalır və inkişaf etdirilir, uduzan atılır və ya dəyişdirilir.
- Kiçik yeniliklər (səhnə, rəng, səs, hook) avtomatik edilir. Böyük format dəyişikliyindən sonra istifadəçiyə MP4 + qısa izah göndər.
- Dəyişiklikləri `video-src/_kino/` (və ya yeni `video-src/_<format>/`) mühərrikində et, nümunə cfg-ni `ornek/`-a əlavə et, oyrenilenler.md «Sınaqda»-ya yaz.

## 🧪 Sınaq videoları: HƏMİŞƏ SORUŞ (istifadəçi, 2026-11-12)
- Avtomatik paylaşma planına düşməyən sınaq/nümunə videolarında (yeni format, «nümunə hazırla» və s.) tam render-ə başlamazdan əvvəl istifadəçidən soruş: əvvəl ssenari + açar kadrlar (snap montage) göstərilsin, yoxsa birbaşa MP4 render edilsin. Son kadr (LINK çağırışı və ya yalnız «Constara APP») da soruşulsun.
- **Önizləmə = CANLI HTML (istifadəçi 11-13, M11-də qayda pozuldu → «axmaq» dedi):** sınaq videosunda MP4 render-dən ƏVVƏL `python3 video-src/_metafor/onizleme.py <scratch> <out.html>` (şriftlər + mp3 içində, ▶ Play + zolaq) → SendUserFile display=render. Şəkil montajı kifayət deyil. **«Render et» deməyincə MP4 YOX** (fonda da başlatma).
- **M13 «Körpü»** (11-14, dostluq vs iş, `m13_kopru.py --tts`): iş blokları səni qaldırır, körpü taxtaları düşür (−1), 1 mesaj → qızılı (+1). Paylaşıldı 14:51 TR: IG https://www.instagram.com/reel/DfuI1rODZ5K/ · FB https://www.facebook.com/reel/2985107228538138/
- **M14 «Fənər»** (11-14, bölünmüş ekran Starter vs Planner, istifadəçinin mindset.therapy nümunəsinin mesajı, öz səhnə; `m14_fener.py --tts`). Paylaşıldı 18:26 TR: IG https://www.instagram.com/reel/Dfuhgk8GLgB/ · FB https://www.facebook.com/reel/1105373275833154/
- **M15 «Qum saatı»** (11-14, YENİ FORMAT: 11 s LOOP — istifadəçi: «10–12 s, sürətli, loop, rəngli, pro; ortalama izləmə əsasdır»). Telefon = qum saatı, rəngli kartlar tökülür, AGE 18→74; çevrilmə = tikişsiz loop (simmetriya hiyləsi). `m15_qumsaati.py --tts`. Paylaşıldı 22:36 TR: IG https://www.instagram.com/reel/Dfu-CQvEqFZ/ · FB https://www.facebook.com/reel/1799724138215837/ . **Növbəti videolar bu qısa+loop formatında** (10–12 s).
- M12 «Masa» (11-13): dəyirmi ad günü masası, boş stullar, 60-da ikinci lampa dostu göstərir, diktor am_michael 0.92 (`m12_masa.py --tts <kokoro qovluğu>`). İstifadəçi «stolda olsunlar, o video kimi, ondan yaxşı, premium, rəngli» istədi.
- Avtomatik gündəlik plan (`plan/*.json`) bu qaydaya düşmür — orada əvvəlki kimi göstərmədən hazırla və paylaş.
- Metafor formatı (2026-11-12): `video-src/_metafor/` (M01 «Bank», M10 «Kibrit və odun»; ideyalar `ideyalar.md`). M10-da istifadəçi LINK çağırışını çıxartdı, sonda yalnız «Constara APP».

## 🎬 Kino formatı (K01, 2026-11-12, istifadəçi: «60% qalsın, professional, hisslərə toxunsun»)
- Mühərrik `video-src/_kino/`: `kino.py` (cfg → index.html), `sound.py` (öz musiqimiz + SFX + diktor emalı, −14 LUFS), `body.html` (səhnələr), `snap.mjs` (açar kadrlar).
  Araşdırma və qaydalar: `video-src/_kino/kino-arastirma.md`. Nümunələr: `ornek/k01-not-weak.json`, `ornek/k02-vaping.json`.
- Gündəlik sistemdə: `reels.py` cfg `"format": "kino"`; `gun-plani.md` 14:30 slotu (sınaq, 2 video, sonra analiz). Lazımdır: `pip install scipy`.
- Render ~684 kadr: köhnə şablondan yavaşdır (fon kətanı yarım ölçüdə çəkilir, siluetlərdə SVG filtr var).
- **Tələ:** `/tmp/vid-*` təmizləmək və ya bütün chrome proseslərini öldürmək auto mode tərəfindən bloklanır. Yalnız öz render PID-ni (`ps … | grep "node render.mjs"`) və öz qovluğunu sil.

## 🤖 Avtomatik gündəlik sistem (2026-11-10, istifadəçi qərarı)
İstifadəçi: «10:00–23:00 arası hər 1,5 saatdan bir Reels, hər 30 dəqiqədən bir karusel, gündə 2 story» (risk izah olundu: spam/reach düşməsi; istifadəçi yenə istədi).
- **Tezlik:** `schedule.json` (TR saatı). **YÜNGÜL TEMP (11-11, Meta reklam məhdudiyyətindən sonra istifadəçi: «tempi yüngül saxlayaq, radara düşməyək»): Reels gündə 2** — **11-16-dan istifadəçi: hər gün 2 YENİ saat sınanır (plan `reels_times`) və hər gün 1 sübut olunmuş + 1 YENİ TİP video** (oyrenilenler.md qayda 9–10; **yeni tip yalnız istifadəçi canlı HTML önizləməni təsdiqləyəndən sonra** — «🛑 MUTLƏQ QAYDA #1»); ehtiyat saatlar 15:00, 19:00 (11-16-dan, əvvəl 14:30, 20:30; istifadəçi «ən yaxşı vaxtlar») (biri «3 signs» sübut olunmuş niş, biri Xal testi; əvvəl 4 idi), diktorlu v16 şablonu, `video-src/_alet/reels.py` → `reels/<tarix>` budağı → plan `reels` (`video_branch`, ID `<tarix>-vreel-NN`); **karusel YOX** (11-11 axşam ləğv: reach Reels-in ~3%-i + yüngül temp), story YOX (əvvəl 12:40, 20:40). Tempi yalnız istifadəçi istəyəndə qaldır. Azaltmaq üçün yalnız bu faylı dəyiş.
- **Məzmun = data:** `plan/YYYY-MM-DD.json` (`reels` / `carousels` / `stories` siyahıları; format `plan.py` və `gen/*.py` başında). i-ci element o növün i-ci slotuna düşür. `"from": "HH:MM"` ondan əvvəlki slotları boş saxlayır.
- **Generatorlar** (`gen/`): `carousel.py` (kind list/myth/steps, 2–10 slayd), `story.py`, `reel.py` (kinetik qrafik — **istifadəçi RƏDD etdi 11-10, işlətmə**). Media runner-də hazırlanır (git-ə düşmür); şəkillər `media` budağına tək commit kimi force-push olunur (raw URL), main-ə yalnız `posted/<id>/post.json + result.json`.
- **Paylaşma:** `paylas.yml` bir run ~5,5 saat dövrədə işləyir, hər 2 dəq-dən bir yoxlayır (GitHub cron saatlarla gəlmir — 11-10 səhər 04:48-dən sonra run yox idi); cron (:07, :37) yalnız dövrəni yenidən başladır; hər run ən çox 3 plan elementi; slotdan 120 dəq-dən çox gecikən element atlanır (`failed/<id>` «vaxt keçdi»). `MAX_PER_24H=45`. Köhnə `queue/` yolu da işləyir.
- **Gündəlik sessiya:** hər gecə scheduled task yeni sessiya açır → həmin günün planını yazır (`video-src/_alet/gun-plani.md` təlimatı), lokalda render edib baxır, `main`-ə push edir. Plan yoxdursa o gün heç nə paylaşılmır.
- **Meta bloku (11-10 14:00 TR, HƏLL OLUNDU):** IG `API access blocked` (code 200) + FB 190 — səbəb Meta-nın təsdiq tələbi idi; istifadəçi təsdiqləyəndən sonra tokenlər yenidən işlədi (yeni token lazım olmadı). Təkrarlansa: kökdə `PAUSE` faylı yarat (paylas.py heç nə etmir), istifadəçidən developers.facebook.com → Required actions yoxlamasını istə.
- **Reklam məhdudiyyəti (11-11 13:13 TR, HƏLL OLUNDU 15:20):** Meta portfolio `constara.app`-ı «qaydalara uymayan avtomatlaşdırma» səbəbi ilə reklam üçün məhdudlaşdırdı (paylaşma işləməyə davam etdi). İstifadəçi telefondan inceleme istədi + şəxsiyyət sənədi göndərdi → reklam girişi bərpa olundu. İnceleme yolu: e-poçtdakı düymə FB-yə atırsa, facebook.com/accountquality → portfolio → Request review. Təkrarlansa — tempi azaltmağı təklif et (gündə ~3 post).
- **Video arxivi (11-12):** hər gecə `python3 /home/user/constara-stats/arxiv.py /home/user/constara-automation` → bütün `reels/*` MP4-ləri private `constara-stats` reposunun `video-arxiv` budağına (arxiv.json: başlıq, caption, IG link, status «paylaşılıb/paylaşılmayıb»). Yaxşı videoları yenidən paylaşmaq üçün oradan götür. **Budaq silmək bu sessiyadan alınmır** (git proxy əlaqəni kəsir, MCP-də tool yoxdur) → arxivlənmiş köhnə budaqları istifadəçi GitHub → Branches-dan silir.
- Sınaq: `python3 plan.py plan/<tarix>.json` (cədvəl); generatoru lokalda `python3 gen/carousel.py c.json out/`.

## 🧠 Analiz agenti (2026-11-10, istifadəçi istədi: «hər 3–4 videodan bir Instagram-ı və videoları analiz etsin, videoları, animasiyaları, ssenariləri inkişaf etdirsin») — HAZIR (2026-11-11)
**Toplayıcı:** private repo `OrkhanMirab/constara-stats` (secrets `IG_ACCESS_TOKEN`, `IG_USER_ID`). `topla.py` + `.github/workflows/topla.yml` gündə 3 dəfə (09:07, 17:07, 01:07 TR; story-lər də) → `cedvel.md`/`cedvel.csv`, `data/media/<id>.json` (snapshot-lar), `data/hesab.jsonl` (izləyici). `analiz.py [gün]` → növ/format/saat üzrə median (~24 saatlıq), partlayışlar. Oxumaq: `add_repo` (OrkhanMirab/constara-stats, push) → `/home/user/constara-stats`. API 3 s saxlama faizini vermir (istifadəçidən Insights skrinşotu).
**Analiz:** ayrıca sessiya yox, gecəki plan sessiyasının 0-cı addımı (`gun-plani.md` §0) → `constara-stats/analiz/<tarix>.md` + public `video-src/_alet/oyrenilenler.md` (qaydalar, xam rəqəmsiz) → plan o qaydalara əməl edir. Böyük dəyişikliklər yalnız təklif.
**Gecə tapşırığı: hər 2 gündən bir YENİ söhbət (11-15-dən)** — təlimat `video-src/_alet/gece-sessiyasi.md` (qurulum, gecə işi, rotasiya). İşçi sessiya `create_session(source_url=constara-automation)` ilə açılır (repo mənbə kimi qoşulanda push işləyir — 11-15 sınağı), trigger ona bağlanır, 2-ci gecədən sonra növbəti işçini açıb trigger-i ötürür. Cari işçi: `session_019vqc7RMuHQvw466oKm2Tcw` («Constara gecə işçisi 11-30», 2 gecə: 11-30, 12-01), trigger `trig_01319YcR4Dgvsoj1cjmmM1Gv`. ⚠ **Sessiya zənciri limiti: dərinlik 8** — 11-30 işçisi 8-cidir, ondan `create_session` alınmaya bilər → 12-01 rotasiyasında xəta olsa, istifadəçidən yeni kök sessiya açmasını istə (və ya ana sessiyadan `session_019vqc7Qp4cP5w13oeEWKdrm` aç). **12-01: rotasiya RƏDD olundu (depth 8)** → trigger söndürülmədi, bu sessiya 12-02-dən sonra da gecə işini görür; istifadəçiyə push göndərildi (yeni kök sessiya lazımdır). Əvvəlki: `session_019vqc7TuHyNC3FCpVAvNQLt` (11-28, 11-29; trigger `trig_019tjYTi8tPpRnYZ5bFgMQBt` söndürüldü); `session_019vqc7RX6vuFKUBZZvvoiAT` (11-26, 11-27; trigger `trig_01F8gM78hELHKxPRkBYyYBgQ` söndürüldü); `session_019vqc7Q95ahxvRcLiXr1nwM` (11-24, 11-25; trigger `trig_01NYpzm77V2ivZhRQL1CWa8c` söndürüldü); `session_019vqc7SC7hGsG7AsHCJ86aD` (11-22, 11-23; trigger `trig_01S9VmU8qgrnWTenEiF1y7db` söndürüldü); `session_019vqc7SrdTZQ7YRU6FW3DJC` (11-20, 11-21; trigger `trig_01PDNhDbxVb3kzP5RgfMeJzY` söndürüldü); `session_019vqc7QqEZGyJbd9hEncme1` (11-18, 11-19); ondan əvvəl `session_019vqc7Q58TQSGSYYdJTw1oN` (11-16, 11-17). Köhnə: 11-11–11-15 trigger ana sessiyaya (`session_019vqc7Qp4cP5w13oeEWKdrm`) bağlı idi.
1. **Rəqəm toplayıcı:** Actions job (gündə 1–2 dəfə) hər post üçün insights çəkir (`instagram_manage_insights` icazəsi var): reach, plays/views, ortalama izləmə vaxtı (`ig_reels_avg_watch_time`), saxlama (`saved`), göndərmə (`shares`), şərh, bəyənmə, follows. Statistika **private** repoda (`constara-stats`) saxlanır — bu repo public-dir; istifadəçi private repo açıb `IG_ACCESS_TOKEN`/`IG_USER_ID` secret qoymalıdır (və ya bu repoda yalnız ümumiləşdirilmiş cədvəl).
2. **Analiz sessiyası:** scheduled task hər 4 Reels-dən sonra (≈ hər gün gecə planından əvvəl) yeni sessiya açır → son postların rəqəmlərini oxuyur, format/mövzu/hook/uzunluq/rəng müqayisəsi edir (hansı 3 s-də saxlayır, hansı göndərilir) → `analiz/YYYY-MM-DD.md` hesabat → nəticələri **`video-src/_alet/gun-plani.md` qaydalarına və Reels cfg şablonlarına** yazır (məs. «X tipli hook-lar 2× reach» → növbəti planda üstünlük). Böyük dəyişiklik (yeni animasiya şablonu, format) — təklif kimi istifadəçiyə; kiçik (mövzu, hook, caption, rəng, uzunluq) — avtomatik.
3. Sıra: əvvəl diktorlu Reels pipeline-ı (reels.py) işləsin → sonra toplayıcı → sonra analiz sessiyası. Ən azı ~10 post rəqəmi yığılmadan nəticə çıxarma.

## 🔎 Bilmədiyin şey çıxanda: TƏXMİN ETMƏ, GEDİB BAX
> Tətbiqin reposu: **`OrkhanMirab/Constara`** (köhnə adı `life-analytics`; klon qovluğu `/home/user/life-analytics` və ya `/home/user/Constara` ola bilər). Aşağıdakı «life-analytics» adları həmin repo deməkdir.
Söhbət zamanı tətbiq, brend, keçmiş qərarlar və ya marketinq barədə bilmədiyin bir məlumat lazım olsa (istifadəçi bunu açıq istəyib, 2026-11-08):
1. `/home/user/life-analytics` yoxdursa, `add_repo` (owner `OrkhanMirab`, repo `Constara`, access `read`) çağır, sonra
   `git clone --depth 1 https://github.com/OrkhanMirab/Constara /home/user/life-analytics`. Bu, bir dəfəlik işdir. İstifadəçidən icazə soruşma, sadəcə et.
2. `grep -rn` ilə axtar və yalnız lazım olan 20–40 sətri oxu. Faylı tam oxuma, çünki repo böyükdür.
3. **life-analytics-də heç nə dəyişmə** (o, başqa sessiyaların ərazisidir). Orada nəyisə dəyişmək lazımdırsa, istifadəçiyə de.

| Sual | Harada baxmalı (life-analytics) |
|---|---|
| Tətbiqin hazırkı vəziyyəti, yeni funksiyalar | `docs/beyin/00-indi.md` → oradakı mövzu jurnalları `docs/beyin/is-*.md` |
| Məhsul fikri, auditoriya, qiymət, modullar | `LAYIHE.md` (§1 məhsul, §2 auditoriya, §8 monetizasiya) |
| Keçmiş qərarlar | `docs/beyin/qerarlar.md` |
| Sosial/Instagram tarixçəsi, sayt statistikası | `docs/beyin/is-sosial.md`, `marketing/INSTAGRAM-STRATEGIYA.md` |
| Video hazırlamaq (mühərrik, şablon, üslub) | `marketing/VIDEO-QAYDALARI.md` (§6 başlanğıc), `marketing/render.mjs`, `marketing/sablon/` |
| Hazır videoların siyahısı | `marketing/videolar/README.md` (MP4-lər git-də yoxdur, istifadəçidədir: `D:\Constara Videolar\`) |
| Brend (logo, profil, personaj) | `marketing/brand/`, dizayn: `docs/dizayn-qanunlari.md`, rənglər: `src/index.css` (`@theme`) |
| Tətbiqdəki mətnlər/terminlər (az/tr/en/ru) | `src/i18n/` |
| Ekran görüntüsü lazımdır | `scripts/ui-tour/` (life-analytics CLAUDE.md «Tələlər»: emulyator + Playwright) |

İstifadəçinin kompüterindəki fayllara (`D:\...`) çıxış yoxdur. Onlar lazımdırsa, istifadəçidən repoya yükləməsini və ya çata atmasını istə.

## Constara nədir (qısa)
- Vərdiş + tapşırıq tətbiqi. Fərqi budur: həyatını **qrafiklə** (birja qrafiki kimi) analiz edirsən. Sual «bu gün etdinmi?» yox,
  **«özünə nə qədər sərmayə qoydun, nə qədər itirdin?»**-dır.
- Xal sistemi: yaxşı vərdiş +1/−1, pis vərdiş büdrəyəndə −5, tapşırıq +1. Analiz, MindMap (xəritə), xatırlatmalar var. Dillər az/tr/en/ru.
- Veb: https://life-analytics-jade.vercel.app. Qeydiyyatsız «qonaq rejimi» ilə sınamaq olar. Android (Play Store hələ buraxılmayıb).
- Free: 3 vərdiş, Pro: limitsiz (~$2, ödəniş hələ qurulmayıb). Hədəf: 20–40 yaş, özünü inkişaf etdirmək istəyən, rəqəmləri sevən istifadəçi.

## Instagram strategiyası: əsas qaydalar
Tam mətn: `life-analytics/marketing/INSTAGRAM-STRATEGIYA.md` (2026-11-04). Video qaydaları: `marketing/VIDEO-QAYDALARI.md`.
- Mövqe: geniş şəxsi inkişaf, amma **bir SİSTEM kimi** (vərdiş, intizam, məhsuldarlıq → ölçmək və qrafik).
- Güclü siqnallar: izləmə müddəti, reach başına bəyənmə, **göndərmə (DM-də paylaşma)**, saxlama. Reels və Kəşfet yeni auditoriyaya çatır.
- **Hashtag ən çox 5.** Açar söz caption-un ilk cümləsində və ekrandakı yazıda olsun (Instagram axtarışı onları oxuyur).
- Yalnız orijinal məzmun. Su nişanı və ya başqasının məzmunu olmasın.

## Post növbəyə qoymaq
- `queue/YYYY-MM-DD-ad/post.json` + media yaz, sonra `main`-ə push et. Actions özü paylaşır.
- Şəkil yalnız **JPEG**, karusel 1080×1350. Reels MP4 H.264 + AAC, yuv420p, 1080×1920.
- `publish_after` təbii saatlara qoyulsun (gündə 1–2 post, eyni dəqiqədə yox).
- **Limit:** `MAX_PER_24H=8` (2026-11-09: 4 → 5 → 8, istifadəçi gündə çox post istədi). Cron saatda iki dəfə (:23, :53), GitHub 5–30 dəq gecikdirə bilər (öz limitimiz, Meta-nınkı 100). Yalnız Instagram-a gedən postlar sayılır (yalnız FB postu sayılmır). Limitə dəyən post `queue/`-da gözləyir və log «⏸ Son 24 saatda…» yazır. Push `queue/`-ya toxunmursa, workflow-u `actions_run_trigger` (`paylas.yml`, `main`) ilə işə sal.
- Push-dan sonra nəticəni yoxla: `posted/<ad>/result.json` (permalink) və ya `failed/<ad>/result.json` (xəta).
- Xətalı postu düzəltmək üçün qovluğu `failed/`-dən `queue/`-ya köçür, `result.json`-ı sil və yenidən push et.
- Sınaq üçün `paylas.py`-ı urlopen mock ilə lokalda işlət. Real token heç vaxt repoya yazılmasın.

## Paylaşılan videolar
- **v15** «Scroll addiction: 3 signs you're beating it» (23,7 s, v08 formulası, M ara kadrı yox), 2026-11-08 ~21:08 TR: IG https://www.instagram.com/reel/DffXPO8ie0u/ · FB https://www.facebook.com/reel/2170089730287302/ . Mətnlər `queue`-da yox, `posted/2026-11-08-v15-scroll-signs/post.json`-da; TikTok/YouTube mətni istifadəçiyə `paylasim.md` kimi verildi. Mənbə burada: `video-src/v15-scroll-signs/` (Constara reposuna yazmaq bu sessiyadan rədd edilir). Statistikanı ~20 saat sonra `VIDEO-QAYDALARI.md` §4 cədvəlinə yazmaq lazımdır.
- **v16** «Quitting vaping: 3 signs you're actually quitting» (21,5 s, v15 şablonu, vape nişi), 2026-11-09 15:38 TR: IG https://www.instagram.com/reel/DfhWQhHDJnm/ · FB https://www.facebook.com/reel/1820290745857449/ . Mənbə: `video-src/v16-quitting-vaping/` (body.html + vo.py; yığmaq üçün Constara `marketing/sablon/build.py`, render `marketing/render.mjs`).
- **Karusel** «A craving is a wave: the 10-minute rule» (7 slayd, Pillow, `video-src/carousel-craving-wave/car.py`), 2026-11-09 15:40 TR (istifadəçi «hazır olan kimi getsin» dedi): IG https://www.instagram.com/p/DfhWmkSk7lv/ · FB https://www.facebook.com/122097036609546687/posts/122097604197546687 — FB karuseli də real işlədi ✅.
- **Karusel** «5 signs you're more disciplined than you think» (7 slayd, `video-src/carousel-discipline-signs/car2.py`), istifadəçi «2 saat sonra birdə paylaş» dedi → `publish_after` 17:15 TR (cron :23-də → ~17:25–17:50). Eyni postu təkrar atma (dublikat) — həmişə yeni məzmun.
- Discipline karuseli 2026-11-09 18:09 TR paylaşıldı (cron gecikdi, əl ilə işə salındı): IG https://www.instagram.com/p/DfhnnvZF83F/ · FB https://www.facebook.com/122097036609546687/posts/122097711837546687
- **v17** «Quitting sugar: 3 signs» (21,9 s, v16 şablonu, narıncı başlıq), 2026-11-09 18:10 TR: IG https://www.instagram.com/reel/DfhntohjIEk/ · FB https://www.facebook.com/reel/1605105340912784/ . Mənbə `video-src/v17-quitting-sugar/`.
- **v18** «Quitting drinking: 3 signs» (22,4 s, göy başlıq), 2026-11-09 20:02 TR (cron gəlmədi, send_later + actions_run_trigger ilə): IG https://www.instagram.com/reel/Dfh0cb9iWTm/ · FB https://www.facebook.com/reel/1537239201763525/ . Mənbə `video-src/v18-quitting-drinking/`. Şablon generatoru: `mk.py` məntiqi — v16 body + başlıq/rəng/sətir/N1 caption + vo cümlələri.
- **Dərs:** GitHub schedule cron etibarlı deyil (14:23 UTC run gəlmədi) — vaxtlı post üçün `send_later` ilə özünə xatırlatma qoy və vaxtında `actions_run_trigger` et. Hər run yalnız BİR post paylaşır — növbədə 2 post varsa, ikinci dəfə işə sal.
- **Format müxtəlifliyi (2026-11-09, istifadəçi: «videolar hamısı eyni tərzdədir»):** v15–v18 eyni v08 şablonundandır. Təklif olunan yeni şablonlar: 1) **Xal testi** (canlı +1/−5 sayğacı, izləyici öz xalını sayır, nəticə sonda) — birinci qurulacaq; 2) **Telefon POV** (bildirişlər, ekran vaxtı sayğacı → Constara); 3) **Kinetik qrafik** (personajsız, 12–15 s, loop); 4) **Gün 1 vs Gün 30** (bölünmüş ekran). Rotasiya: «signs» ~40%, qalanları bərabər; ardıcıl iki video eyni formatda olmasın; yeni format 2 videoda sınanır, 3 s ≥50% saxlamırsa düzəlt/at. İstifadəçinin seçimi gözlənilir.
- **İstifadəçinin qərarı (2026-11-09):** «hamısını avtomatik et, vaxtım yoxdur, xoşuma gəlməsə silərəm» — yeni video/karusel üçün əvvəlcədən təsdiq gözləmə, hazırla və **hazır olan kimi** paylaş (`publish_after` qoyma, istifadəçi gecikdirməni istəmədi); sonra linkləri + TikTok/YouTube mətnini göndər.

- **«LINK yaz» çağırışı (2026-11-09, istifadəçi qərarı, BÜTÜN videolarda):** son diktor cümləsi + son kadrda ekran yazısı
  `Comment "LINK" and I'll send you the app.` Caption-da «link in bio» yerinə: `Comment LINK 👇 and I'll DM you the free app.` (bio linki yenə qalır).
  Platformalar: **Instagram** → avtomatik DM (qurulmayana qədər istifadəçi əl ilə yazır); **TikTok** → istifadəçi DM ilə atır; **YouTube** → istifadəçi şərhə linkli cavab yazır
  (2026-11-09 sınaq: bildiriş/Studio səhifəsində link mavi görünür, amma **Shorts pleyerində ağdır — BASILMIR**. Ona görə: link kanal profilinin
  Links bölməsində olsun, «LINK» yazana cavab: «Link is on my channel page 👆». Eyni linki təkrar-təkrar yazma — spam sayıla bilər). Səbəb (huni hesabı, 11-09): 3×500 baxış/gün indiki huni ilə ayda ~5–20 qeydiyyat; açar sözlü DM klikləri ~3–5× artırır.
  Instagram avtomatı üçün iki yol: (a) ManyChat pulsuz plan (kodsuz, ən tez); (b) öz kodumuz — Actions cron şərhləri oxuyur (`instagram_manage_comments`),
  «LINK» tapanda private reply DM (`instagram_manage_messages`, şərhdən sonra 7 gün ərzində). (b) development rejimində rolsuz istifadəçiyə DM göndərə
  bilməyə bilər (Advanced Access/App Review) — əvvəl real sınaq.

## Post silmək: API ilə MÜMKÜN DEYİL (2026-11-08 sınandı)
- `DELETE /{media_id}` karuseldə «Unsupported delete request» (code 100/33), Reels-də «Insufficient permissions» (#10) qaytarır.
- Postu yalnız istifadəçi telefondan silə bilər. Paylaşmazdan əvvəl məzmunu istifadəçiyə göstər.
- `sil.py` + `sil/*.txt` mexanizmi qalır, gələcəkdə şərhləri silmək üçün işlədilə bilər (`instagram_manage_comments` icazəsi var).

## Meta quraşdırması (2026-11-08, hazırdır)
- Meta app «Orkhan Mirabov» (ID `1724058969208012`), **Constara Portfolio**-ya bağlıdır. Use case: «Manage messaging & content on Instagram», API setup with **Unified login**.
- Login configuration `29046229518364839` («Instagram Login Compatible»), token növü SUAT, **vaxtı heç vaxt bitmir**.
- Token icazələri: `instagram_basic`, `instagram_manage_messages`, `instagram_content_publish`, `instagram_manage_comments`, `instagram_manage_insights`.
- Hesab **@constara.app** Instagram Tester kimi əlavə olunub. App Review lazım deyil (development rejimi, öz hesabı).
- IG User ID `17841438908470809`. API ünvanı **graph.facebook.com**: `graph.instagram.com` bu tokeni qəbul etmir. `/me` boş siyahı, `me/accounts` boş data, `debug_token` isə app tokeni tələb edir. Ona görə ID Secrets-dən götürülür.
- Paylaşma limiti: 24 saatda 100 post (`content_publishing_limit`).
- Sınanıb və işləyir: tək şəkil ✅ (2026-11-08, «stock chart» postu), karusel ✅, Reels (resumable upload) ✅. Post silmək ❌ (yuxarıya bax).
- Token yalnız GitHub Secrets-də və istifadəçinin kompüterindəki `D:\Ai\instagram-avto\.env` faylındadır. Heç vaxt çata yazdırma.

## Yol xəritəsi (istifadəçinin qərarı, 2026-11-08)
1. ✅ **Facebook Page avtomatik paylaşma (2026-11-08 HAZIR).** Tək şəkil real sınandı: https://www.facebook.com/122097036609546687/posts/122097036585546687 . Reels FB-də də real işlədi ✅ (v15, 2026-11-08). Karusel FB-də də real işlədi ✅ (2026-11-09). Hər üç növ hər iki platformada sınanıb.
   - ✅ (2026-11-08) FB səhifəsi **Constara.app**, Page ID `1466216953235938`, portfolio «constara.app»-ya (business_id `2195895974357884`) əlavə olundu; Instagram səhifəyə bağlandı. İstifadəçinin şəxsi FB hesabı (Orxan Mirabov) portfolio-da Full access-dir.
   - Səhifə Constara Portfolio-ya əlavə olunmalıdır. ✅
   - App-ə «Manage everything on your Page» use case-i əlavə olunur (`pages_manage_posts`, `pages_read_engagement`, `pages_show_list`).
   - ✅ Use case «Manage everything on your Page» əlavə olundu. Portfolio-da system user YOXDUR («Add» bağlıdır) → token yolu: Graph API Explorer (user token, «current Pages only» → Constara.app) → Access Token Debugger «Extend» (60 günlük user token) → `GET 1466216953235938?fields=access_token` → vaxtı bitməyən Page tokeni. Secrets: `FB_PAGE_ID`, `FB_PAGE_TOKEN` (istifadəçi əlavə edir). Page tokeni yoxlandı: Type Page, **Expires Never**, amma **Data Access Expires ~2027-02-06** — FB xətası çıxsa (data access expired), eyni 5 addımla yeni Page tokeni al. Token istifadəçinin `.env`-indədir (`FB_PAGE_TOKEN`).
   - ✅ Kod yazıldı və mock ilə sınandı (2026-11-08): `publish_instagram` / `publish_facebook`, `platforms` sahəsi, `result.json`-da hər platforma ayrıca. Real FB sınağı: tək şəkil ✅.
   - Kod (`paylas.py`, platform modulu kimi):
     - şəkil: `POST /{page}/photos`;
     - karusel: hər şəkil `published=false` ilə yüklənir, sonra `POST /{page}/feed` + `attached_media`;
     - Reels: `POST /{page}/video_reels` (`upload_phase=start`) → rupload → `finish` + `video_state=PUBLISHED`.
   - `post.json`-a `"platforms": ["instagram","facebook"]` sahəsi əlavə olunur (susmaya görə hər ikisi). Hər platformanın nəticəsi `result.json`-da ayrıca yazılır, biri uğursuz olsa, o biri yenə paylaşılır.
2. Sonra: Story testi (`media_type=STORIES`; Business hesab tələb edə bilər), analitika toplayıcısı (statistika üçün **private** repo, çünki bu repo public-dir), həftəlik məzmun dövrü (Claude həftəni hazırlayır, istifadəçi təsdiqləyir), şərhlərə və DM-lərə avtomatik cavab («şərhdə LINK yaz → DM al»; Vercel webhook lazımdır, Constara saytından ayrıca).
3. Daha sonra: YouTube Shorts (Google audit tələb olunur, auditsiz videolar private qalır) və TikTok (audit tələb olunur, auditsiz postlar yalnız sahibinə görünür).
4. İkinci brend (istifadəçinin rəqəmsal bilik səhifəsi): bu reponun kopyası, ayrıca Meta app və portfolio, ayrıca Secrets və layihə.

## Constara tətbiqi ilə əlaqə
- Brend: tünd fon `#0A0E14`, mətn `#D6DEE8` / `#93A1B2`, aksent `#FF6B35`, yaşıl `#26D67F`, qızıl `#F7C04A`. Şrift Inter Display (Bold başlıq, Medium mətn). Dil Azərbaycanca.
- Video mühərriki və marketinq qaydaları `OrkhanMirab/Constara` reposundadır: `marketing/VIDEO-QAYDALARI.md`, `marketing/render.mjs`. Video lazım olanda o reponu sessiyaya qoş (`add_repo`). Tətbiqin yenilikləri: `docs/beyin/00-indi.md`.
- Bu sessiyada Claude məzmunu sabit kod ilə yox, hər dəfə Pillow (karusel) və ffmpeg (video, H.264/AAC, səssiz trek ilə) ilə yaradır.
