# SPHIRUS — Ajan zekâsı, mühendislik disiplini ve ortak skill entegrasyonu

**Tarih:** 5 Aralık 2026
**Kapsam:** Claude Code ve Codex'in çalışma disiplini, öğrenme sistemi ve ortak skill altyapısı.

Unreal oyun içeriğine, karaktere, kameraya, dünyaya ya da fiziğe dokunulmadı. Editör kilidi açıktı; editörde iş yapılmadı.

**Sonuç**

- **Hazır:** beş kaynak incelendi ve yöntemleri dört yeni ortak skill'e, genişletilmiş UI skill'ine, ölçülebilir bir öğrenme aracına ve bir ajan test setine dönüştürüldü.
- **Doğrulandı:**
  - Claude ve Codex keşfi, araç testleri, çakışma denetimi.
  - Codex'in yeni skill'leri ilgili görevlerde kendiliğinden açması (gerçek çalıştırma).
- **Kısmi:** "önce/sonra" puan farkı küçük. Mevcut bilgi tabanı zaten güçlüydü; Claude temel ölçümde 54 üzerinden 52 aldı.

## 1. Önceden kurulu olanlar

| Paket | Claude | Codex |
|---|---|---|
| Superpowers | yok | yalnız katalogda (`openai-bundled`); kurulu değil |
| Karpathy Skills | yok | yok |
| Matt Pocock Skills | yok | yok |
| Everything Claude Code (ECC) | yok | yok |
| UI UX Pro Max | yok | yok |

Mevcut sistem:

- **Skill'ler:** 90 canonical skill (`.agents/skills`), 97 Claude girişi.
- **Pluginler:**
  - Claude: Epic Unreal skills 3.1.2, Reference to Game 0.1.0.
  - Codex: OpenAI'nin paketli pluginleri.
- **Hook ve ajan:** proje veya kullanıcı düzeyinde hook yok; `.claude/agents` yok.
- **MCP:** Epic 8000, Nwiro 5353, Blender istemcisi. CoPilot 30000 bu oturumda yetkisiz (401).
- **Ortak bilgi tabanı:** `Docs/AgentKnowledge`.

## 2. Kaynaklar, sürümler, güvenlik

Beş kaynak da sabit commit'lerle karantina klasörüne indirildi:

- Klasör: `SphirusBuild/ThirdParty/agent-skills-src`.
- Shallow clone, git hook'ları kapalı.
- Hiçbir kurulum scripti, hook, `npm` ya da `npx` çalıştırılmadı.

Superpowers, Karpathy ve Pocock'u ben okudum. ECC (4.951 dosya) ve UI UX Pro Max (783 dosya) bağımsız, salt okunur iki inceleme ajanına okutuldu.

| Kaynak | Commit | Lisans | Önemli bulgu |
|---|---|---|---|
| obra/superpowers 7.0.2 | `22f0b46` | MIT | SessionStart hook'u yalnız dosya okuyor ama her oturuma "%1 ihtimalle bile skill çağır" kuralı ekliyor. Bu, director'ın "sadece gerekeni yükle" kuralıyla çelişiyor. |
| andrej-karpathy-skills 1.0.0 | `2c60614` | MIT (README'de; LICENSE dosyası yok) | Dört ilke; hook yok. |
| mattpocock/skills 1.3.2 | `72188b2` | MIT | Yaklaşık 40 skill; çoğu TypeScript, PR ve issue-tracker odaklı. |
| affaan-m/ECC | `4adeee6` | MIT | Kurucu, hook'ları **makine genelindeki** `~/.claude/settings.json` dosyasına yazıyor; Codex config'ine sabitlenmemiş `npx @latest` MCP'ler ekliyor. Ayrıntılar aşağıda. |
| ui-ux-pro-max-skill 2.15.0 | `6bebbb9` | MIT (fontlar OFL) | Çekirdek offline. Kardeş skill'ler `~/.claude/.env` dosyasından anahtar okuyup dış API'lere gönderiyor; `stack/` klasörü tüm MCP'leri açıyor. |

ECC hakkında ek bulgular:

- Hook'ları editör MCP çağrılarını ve dosyaların ilk düzenlemesini bloke ediyor.
- "Instinct" öğrenmesi tekrar sıklığını doğruluk sayıyor; doğrulama alanı yok.

## 3. Ne yapıldı

Native plugin, hook ya da kurucu **kurulmadı**. Gerekçe ADR 0005'te: çakışan kurallar, makine genelinde hook, yanlış öğrenmeyi kalıcılaştırma riski ve her turda 40'tan fazla gereksiz açıklama. Güçlü yöntemler SPHIRUS'a uyarlanıp tek canonical kaynakta toplandı.

| Yeni / değişen | İçerik | Kaynak |
|---|---|---|
| `sphirus-engineering-quality` (yeni) | 14 adımlı SPHIRUS Engineering Quality Framework; aşağıda ayrıntılı | Superpowers, Karpathy, ECC |
| `sphirus-root-cause-debugging` (yeni) | Hata ayıklama sırası; aşağıda ayrıntılı | Superpowers systematic-debugging, Pocock diagnosing-bugs |
| `sphirus-system-architecture` (yeni) | Mimari ve bağımlılık kuralları; aşağıda ayrıntılı | Pocock codebase-design, domain-modeling |
| `sphirus-knowledge-memory` (yeni) | Kalıcı öğrenme sistemi; aşağıda ayrıntılı | ECC save-session, learn-eval, unified-memory kuralları, strategic-compact |
| `sphirus-ui-ux-accessibility` (genişletildi) | Oyun UI tasarımı; aşağıda ayrıntılı | UI UX Pro Max (web kuralları oyuna çevrildi) |
| `sphirus-game-dev-director` | Yeni rotalar ve disiplin bölümü | — |
| `sphirus-claude-orchestration` | Uygulayıcı/gözden geçirici döngüsü, paralel dağıtım | Superpowers |
| `Docs/Architecture/` (yeni) | README, sözlük, ADR 0001–0005 | — |
| `Tools/AgentKnowledge/` (yeni) | `kb.cmd recall / add / check / test` | — |
| `Tools/AgentEval/` (yeni) | 4 test görevi, önceden yazılmış puanlama, Codex koşucusu, kör değerlendirme paketi | — |
| `CLAUDE.md`, `AGENTS.md` | Sona birer kısa blok eklendi; üzerine yazılmadı | — |

**`sphirus-engineering-quality`**

- 14 adımlı döngü.
- Başarı kriterleri işten önce yazılır; değişiklik amaçla sınırlı tutulur.
- Kanıt kapısı: taze kanıt olmadan "tamam" denmez.
- TEKNİK, RUNTIME, GÖRSEL ve KULLANICI kararları ayrı tutulur.
- Planlama ve dilimleme, inceleme protokolü ve skill yazımı ayrı referanslarda.
- Sadelik ilkesi "orantılı tasarım" olarak yazıldı: AAA hedefleri ve doğası gereği karmaşık sistemler basitleştirilmez.

**`sphirus-root-cause-debugging`**

- Önce kırmızıya dönebilen bir geri besleme döngüsü kurulur.
- Hareket hattında ilk yanlış aşama aranır. Sıra: kaynak → kapsül → seçim → klip → sürücü → retarget → temas planı → IK → tick → kamera.
- 3–5 yanlışlanabilir hipotez kurulur.
- Parametreyle semptom gizlenmez.
- Üç başarısız düzeltmeden sonra durulur ve mimari sorgulanır.

**`sphirus-system-architecture`**

- Sahip, arayüz, seam ve tüketici kavramları; "silme testi".
- Güncel sistem haritası: lokomosyon, retarget, fizik, traversal, kamera, dünya, hikâye/maske/kayıt, UI, karakter üretimi.
- Bağımlılık yönü kuralı.
- ADR ölçütü.

**`sphirus-knowledge-memory`**

- Mevcut sistem genişletildi; ikinci bir hafıza kurulmadı.
- Kategoriler: FACT, SOLUTION, FAILED, HYPOTHESIS, PREFERENCE, REFERENCE, DECISION, SUPERSEDED. Durumlar: VERIFIED, CANDIDATE, REJECTED, SUPERSEDED.
- Başarısız bir deneme asla doğru bilgi olarak kaydedilmez; sıklık güven sayılmaz.
- Devir formatı: işe yarayan / yaramayan (nedeniyle) / denenmeyen / sonraki adım.

**`sphirus-ui-ux-accessibility`**

- Oyun UI kuralları öncelik sırasıyla.
- Ekran kalıpları: ana menü, duraklatma, envanter, maske seçimi, yetenek ağacı, etkileşim, görev, HUD, diegetic UI.
- Gamepad odak kuralları, hareket süreleri, teslim öncesi kontrol listesi.
- Hiçbir oyun arayüzü değiştirilmedi.

## 4. Claude ve Codex durumu

| | Claude | Codex |
|---|---|---|
| Ortak canonical skill | 94/94 wrapper; `sync --check` 0 hata | `skills/list`: 108 keşif, eksik 0 |
| Gerçek çağrı | Isolated subagent'lar yeni skill'leri açtı ve `kb_recall` çalıştırdı. Headless `claude -p` giriş yapılmadığı için yerel olarak test edilemedi. | `codex exec -s read-only` ile 4/4 görevde ilgili yeni skill'ler kendiliğinden açıldı |
| Plugin / hook | Değişmedi; hook sayısı 0 | Değişmedi; config SHA-256 aynı |
| Ortak bilgi | `Docs/AgentKnowledge`, `Docs/Architecture`, `kb.cmd` | aynı dosyalar |

## 5. Gerçek yetenek doğrulaması

| Test | Sonuç | Kanıt |
|---|---|---|
| Karmaşık animasyon hatasında kök neden (P1) | PASS. Önce/sonra her cevap ilk yanlış aşamayı aradı ve sertlik/alpha artırmayı reddetti. Sonraki cevaplar aşama numaralı sıra, n/N tekrar ve 1 kare gecikme hesabı ekledi. | `eval/` |
| Çalışan sistemi koruyan plan, birden fazla sistem (P4) | PASS. Tek sahip, seam, "yapılmayacaklar", dilimler, regresyon, ADR adayları. Sonraki Claude cevabı ADR 0001/0002'yi bağlayıcı sayıp sıradaki numarayı (0006) verdi. | `eval/` |
| Önceki oturum bilgisini geri çağırma (P2) | PASS. LaunchCharacter → Falling → iniş çukuru (V552) ve bağlı ragdoll mesh'inin kaçması doğru kaynaklarla anıldı. Kör değerlendirici sayıları dosyalarda doğruladı. | `eval/blind/grades.json` |
| Aynı hatayı tekrar etmeme mekanizması | PASS (araç düzeyi). Aşağıda ayrıntılı. | `tools/AgentKnowledge/test_kb.py` |
| Unreal'a uygun UI tasarım analizi (P3) | PASS / KISMİ. Aşağıda ayrıntılı. | `eval/` |
| Ortak skill erişimi | PASS (ikisi de) | `eval/discovery_final.json` |
| Hook ve ajan çakışması | PASS. Kullanıcı ve proje ayarları, `.mcp.json` ve Codex config yedekle aynı; yeni hook ya da ajan yok. | — |

**Tekrar etmeme mekanizması:**

- `kb.cmd add` şu kayıtları reddediyor: sebepsiz FAILED, "şunu kullan" diyen FAILED, VERIFIED HYPOTHESIS, kanıtsız VERIFIED FACT, kullanıcı sözü olmayan PREFERENCE.
- `recall`, reddedilmiş ve başarısız bilgiyi uyarıyla gösteriyor.
- Self-test 11/11.

**UI tasarım analizi:**

- Codex'in puanı 14'ten 16'ya çıktı.
- Claude'un puanı 15'ten 13'e düştü. Sebebi: yeni metindeki "CommonUI benimsemek ayrı karar" ifadesi ajanı CommonUI'yi ertelemeye itti. İfade düzeltildi ("CommonUI ile tasarla, ADR öner"); tekrar koşulmadı.

**Gerçek testin yakaladığı hata:**

- Codex, `python Tools/AgentKnowledge/kb_recall.py` komutunu 4 görevde de denedi ve 4'ünde de başarısız oldu: bu makinede PATH'te `python` yok.
- Düzeltme: motor Python'unu kendisi bulan `Tools/AgentKnowledge/kb.cmd` ve güncellenen talimatlar.
- Yeniden test: Codex 2/2 görevde `kb.cmd recall`'ı başarıyla çalıştırdı (`eval/after2`).

## 6. Önce / sonra karşılaştırması (kör puan, her ajan için 54 üzerinden)

| | P1 | P2 | P3 | P4 | Toplam |
|---|---|---|---|---|---|
| Claude önce → sonra | 14 → 14 | 10 → 10 | 15 → 13 | 13 → 14 | **52 → 51** |
| Codex önce → sonra | 12 → 13 | 10 → 10 | 14 → 16 | 12 → 12 | **48 → 51** |

**Dürüst yorum**

- Her görev bir kez koşuldu (n=1). 1–2 puanlık farklar gürültü içinde.
- Mevcut ledger ve skill'ler zaten güçlü olduğu için bu görevler tavana yakın. Puanla kanıtlanmış büyük bir davranış artışı **yok**.
- Kanıtlanan değişiklik süreçte:
  - Codex yeni skill'leri doğru görevde açıyor.
  - İki ajan da bilgi geri çağırma aracını kullanıyor.
  - Cevaplar aşama numaralı kök neden, n/N tekrar ve ADR numaralandırması getirdi.
- Gelecek adım: daha ayırt edici görevler, en az 3 tekrar ve kayıtlı UI tekrar testi.
- Sınırlar:
  - Değerlendirme tam kör değil: cevaplar skill adlarını anabiliyor.
  - Claude tarafı yerel değil, simüle oturum.
  - "Sonra" Claude istemi `kb_recall`'ı çalıştırmaya izin verdi; bu araç önceden yoktu.

## 7. Bağlam ve performans etkisi

- **Her turda yüklenen bağlam:** ajan başına yaklaşık 860 token arttı.
  - Skill açıklamaları: 30.949 → 33.474 karakter.
  - `CLAUDE.md` +928, `AGENTS.md` +854 karakter.
- **Skill gövdeleri** yalnız kullanılınca yükleniyor; her biri yaklaşık 1,1–1,4k token.
- **`kb_recall` süresi:** 4.734 paragrafta yaklaşık 0,3 saniye.
- **Codex görev süresi ve token'ı:** benzer (68–129 s önce, 70–102 s sonra). Ayrıntı: `eval/*/codex_summary.json`.

## 8. Dışarıda bırakılanlar

**Superpowers:**
- SessionStart hook'u.
- brainstorming.
- git worktree / branch skill'leri (projede git yok).

**Pocock:**
- TypeScript, PR, issue tracker ve pre-commit skill'leri.
- Pluginin kendisi.

**ECC:**
- Kurucu.
- Tüm hook'lar: gateguard, mcp-health, config-protection, observe, LLM özetleri.
- continuous-learning-v2 / observer.
- 72 ajan, 122 kural, web güvenlik listesi.

**UI UX Pro Max:**
- BM25/CSV motoru ve CLI.
- `.env` anahtarı okuyan kardeş skill'ler.
- `stack/` klasörü.
- Web paletleri ve fontlar.

## 9. Çözülemeyen ve manuel müdahale gerekenler

- **Headless Claude CLI'ya giriş:** masaüstüyle gelen `claude.exe` için kullanıcının `/login` yapması gerekiyor. Ondan sonra Claude testleri yerel Skill aracıyla koşulabilir.
- **UE CoPilot MCP:** bu oturumda 401 (bearer token). Yeni token gerekiyor; bu görevde kullanılmadı.
- **İstenen ek çalışma:**
  - Daha ayırt edici test görevleri ve k≥3 tekrar.
  - P3'ün düzeltilmiş UI ifadesiyle yeniden koşulması.
- **Kullanıcı kabulü:** hiçbir madde için yok.

## 10. Yeni ortak çalışma standartları

Her karmaşık görev şu sırayla ilerler:

1. Hedefi ve canlı durumu anla.
2. `kb.cmd recall` çalıştır, ledger ve ADR'leri oku.
3. Kayıtlı yetenekleri kontrol et.
4. İlgili skill'leri yükle.
5. Kök nedeni bul.
6. Başarı kriterlerini yaz.
7. Dilimli plan yap.
8. Amaçla sınırlı uygula.
9. Teknik kanıt topla.
10. Runtime/oynanış testi yap.
11. Görsel kontrol yap (kare kare, tam hız).
12. Regresyonu kontrol et.
13. Eksik varsa kök nedene geri dön.
14. Yapılanları ve öğrenilenleri kategorili kaydet.

TEKNİK, RUNTIME, GÖRSEL ve KULLANICI kararları birbirinden ayrıdır. Derlemek gerçekçi hareket demek değildir; iyi asset de AAA atmosfer demek değildir.

## 11. Geri dönüş ve bakım

**Geri dönüş:**
1. `Saved/Checkpoints/AgentIntelligence_20261205/before.tar` dosyasını açın (SHA-256 yanında). Bu dosya `.agents/skills`, `.claude/skills`, `Docs/AgentKnowledge`, `CLAUDE.md`, `AGENTS.md`, `.codex/config.toml` ve `.mcp.json`'u geri yükler.
2. `Docs/Architecture/`, `Tools/AgentKnowledge/` ve `Tools/AgentEval/` klasörlerini silin.
3. Registry, CHANGELOG ve capability-map için `*.pre_20261205_agent_skills` yedeklerini geri koyun.

**Bakım:**
1. Yeni upstream commit'i karantinaya alın ve kayıtlı commit'le diff'leyin.
2. Değişen scriptleri ve hook'ları yeniden okuyun.
3. Değişen yöntemleri sahip skill'e uyarlayın.
4. Sırayla çalıştırın: `sync_claude_skills.py`, `discovery_check.py`, `kb.cmd test`, `Tools/AgentEval` (önce/sonra).
5. `knowledge/third-party-agent-skills.md` dosyasını ve ADR 0005'i güncelleyin.

Bu klasörde yalnız yazılmış dokümantasyon, araçlar ve test cevapları var. Üçüncü taraf kaynak kodu, satın alınmış asset, gizli bilgi ya da özel yapılandırma yok.
