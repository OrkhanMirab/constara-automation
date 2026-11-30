# Araşdırma agenti + TEST XƏTTİ (istifadəçi 2026-11-30)

İstifadəçi: «hazırkı üslubla hər dəfə ~1000 baxış keçirik, sükanı belə saxla. Amma sürətlə viral olacaq şeylər lazımdır →
başqa format və ssenarilər yoxla. Test videoları Trial Reels ilə birbaşa paylaşılsın, gündə 3 video olar.
Araşdırarkən AZAD ol: insan fiqurunu dəyişək-dəyişməyək, rəng, axış — hər şeyi dəyərləndir; başqalarının videolarından faydalan.»

Hər gün 21:41 TR scheduled task **təzə sessiya** açır və bu faylı icra etdirir. Təsdiq gözləmə (istifadəçi həvalə edib). Cavablar Azərbaycanca, qısa.

## Xətlər
- **Əsas xətt** (gecə işçisi, `plan/<tarix>.json`): gündə 2 video, sübut olunmuş üslub (işıqlı bölünmüş ekran). **Bu agent ona TOXUNMUR.**
- **Test xətti** (bu agent, `plan/<sabah>-test.json`): gündə 1 video, **Instagram Trial Reels** (`"trial": true` → yalnız izləməyənlərə göstərilir;
  `graduation_strategy=SS_PERFORMANCE` → yaxşı işləsə IG özü izləyicilərə də açır). Yalnız Instagram (FB/YT yox). Önizləmə/təsdiq LAZIM DEYİL
  (CLAUDE.md «Mütləq qayda #1»-in test xətti istisnası). MP4 + qısa izah istifadəçiyə sonra göndərilir.

## Azadlıq (test xəttində hər şey sınana bilər)
Personaj (siluet / rəngli / fiqursuz / əl, obyekt, kinetik tipografiya / maskot), rəng palitrası, kamera, temp və uzunluq (7–45 s),
hook quruluşu, səs (diktorlu/diktorsuz, musiqi əhvalı, SFX), mətn miqdarı, mövzu (motivasiya, intizam, finans, psixologiya, bacarıqlar, faktlar),
loop, seriya ideyası. Əvvəl rədd edilənləri (3D manekən, chat/mətn ekranı, 11 s loop) yalnız **açıq yeni bucaqla** yenidən sına və bunu qeyd et.
Sərhədlər: başqasının videosunu, səhnəsini, mətnini, personajını, musiqisini KOPYALAMA (IG orijinal olmayan məzmunun reach-ini kəsir) —
**quruluşu, hook-u, ritmi öyrən, öz versiyamızı qur.** Su nişanı, real şəxs/brend təqlidi yox.

## Hər gün
### 0. Qurulum
1. `add_repo` (OrkhanMirab/constara-automation, push) → `/home/user/constara-automation` yoxdursa clone; `git fetch origin main && git checkout -B arastirma origin/main`.
2. `add_repo` (OrkhanMirab/constara-stats, push) → `/home/user/constara-stats`. Lazım olsa Constara (read) → `/home/user/Constara`.
3. `pip install -q kokoro-onnx soundfile scipy yt-dlp`; kokoro modelləri `/home/user/kokoro` (gece-sessiyasi.md §1.2).

### 1. Öz nəticələrimiz
- `constara-stats`: `git pull`, `python3 analiz.py 14`, son 7 günün snapshot-ları. **Test videolarını (`*-trial-*`) ayrıca** əsas xətlə müqayisə et:
  baxış (24 s), orta izləmə, göndərmə/reach, saxlama, follow. Trial reels `topla.py`-ın media siyahısına düşmürsə — `posted/<id>/result.json`-dakı
  media id ilə insights-ı birbaşa çək və ya bunu hesabatda qeyd et.
- Hər test formatı 2 videoda sınanır. Qərar: **QALİB** (baxış və ya göndərmə əsas xəttin medianından ≥1,5×) → istifadəçiyə «əsas xəttə keçirək» təklifi;
  **UDUZAN** (2 videoda < 0,7×) → at və ya köklü dəyiş; arada → 1 dəyişikliklə 3-cü sınaq.

### 2. Kənar araşdırma (30–40 dəq, hər gün başqa bucaq)
- YouTube Shorts (açıqdır): `yt-dlp --flat-playlist --print "%(id)s|%(view_count)s|%(title)s" "https://www.youtube.com/@<kanal>/shorts" -I 1:30`,
  `"ytsearch30:<açar söz> shorts"`. Kanalın medianından 5–10× çox baxış alan videoları tap (outlier), örtüyünü `https://i.ytimg.com/vi/<id>/hq720.jpg`
  yüklə və bax (Read). Video faylı yüklənmir (bot yoxlaması) — başlıq, örtük, baxış, kanal kontekstindən hook/format çıxar.
- WebSearch: viral format trendləri, hook araşdırmaları, animasiya səhifələrinin analizi, IG/TikTok alqoritm yenilikləri.
- Instagram/TikTok birbaşa açılmır → istifadəçi skrinşot/ekran yazısı atsa, ən dəyərli mənbə odur.
- Öz videolarımıza tənqidi bax (son 3 əsas xətt MP4-ünün açar kadrları): personaj, rəng, axış, ilk 1 s, mətn, səs — nə zəifdir?

### 3. Sabahkı test videosu
- Seçim: 2-ci sınağı gözləyən format varsa → onun 2-ci videosu; yoxsa yeni hipotez. **Bir videoda bir əsas dəyişən** (məs. «fiqursuz kinetik tipografiya»).
- Ssenari: `.claude/skills/ssenari/SKILL.md` əsasdır, amma test xəttində onun qaydalarından da kənara çıxmaq olar (səbəbini yaz).
- Mühərrik: `video-src/_metafor/` (m26_scene.html və s.) və ya yeni `video-src/_test/<ad>/`. Render → açar kadrlara bax → ffmpeg H.264/AAC 1080×1920.
- `reels/<sabah>-test` budağına push (`video-src/_alet/reels.py` push_branch məntiqi), sonra `plan/<sabah>-test.json`:
  `{"date": "<sabah>", "reels": [{"trial": true, "video_branch": "reels/<sabah>-test", "video": "t.mp4", "title": "T## <AD>", "caption": "..."}], "reels_times": ["HH:MM"]}`
  Saat əsas xəttin saatlarından ≥90 dəq aralı (gecə işçisi əsas saatları gecə yazır → `reels_times`-ə bax, yoxdursa 12:00/21:30 arası seç).
  **`plan/<sabah>-test.json` artıq varsa (istifadəçi/ana sessiya qoyub) — ÜSTÜNƏ YAZMA**, öz videonu növbəti boş günə (`<sabah+1>-test.json`) yaz.
  `python3 plan.py plan/<sabah>-test.json` ilə yoxla, `git push origin HEAD:main`.

- **Emosiya məcburidir** (istifadəçi 11-30): üz mimikası YOX — hisslərə zərbə vuran HEKAYƏ (risk/simvolik əşya, tanış ağrı, sükut anı, son cümlə). Ssenari skill-i §5a. İstifadəçi hekayə tərzini də istəyir: həftədə ən azı 1 hekayə testi.

### 4. Yaddaş və hesabat
- `video-src/_alet/test-jurnali.md`: cədvəl (tarix | T## | hipotez | dəyişən | nəticə | qərar) + «Öyrəndiklərim» (yeni qaydalar).
- `video-src/_alet/viral-arastirma.md`: yeni tapıntılar (mənbə linki ilə, kopyalanmayan ümumi dərs kimi). Köhnəlmiş fikri sil.
- Əsas xəttə kiçik düzəliş təklifi → `oyrenilenler.md` «Araşdırma təklifləri» (gecə işçisi oxuyur). Böyük dəyişiklik → yalnız istifadəçiyə təklif.
- Hesabat (5–8 sətir): dünənki testin nəticəsi, bu gün nə öyrənildi, sabahkı testin hipotezi + MP4 (SendUserFile) + PushNotification.
- Meta xətası (trial_params qəbul olunmursa, code 100/200) → test planını boşalt, istifadəçiyə xəbər ver, `PAUSE` YARATMA (əsas xətt işləsin).
