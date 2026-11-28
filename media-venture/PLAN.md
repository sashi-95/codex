# 独立系専門メディア事業計画書
## Zendesk × Microsoft Power Platform × Enterprise AI Automation

作成日: 2026-11-28 ／ 版: v0.1(創業者レビュー用ドラフト)

> **データの扱い**: 本書の事実情報はすべて出典URL付きです(末尾「出典」)。各数値には信頼度ラベルを付けています: **[公式]** 企業自身の発表やページ、**[第三者]** 第三者の推計や記事、**[要確認]** 検索結果の要約のみで原文未確認。収益予測はすべて**計画上の仮定**であり、実績ではありません。

---

## 1. エグゼクティブサマリー

**ポジショニング**: 「AIエージェントでサポート業務を自動化する、Zendesk と Microsoft スタックの実務者のための独立系メディア」。英語圏の CX Ops / Support Ops 担当者、Power Platform メーカー、自動化 CoE(Center of Excellence)を対象とします。

**空白地帯**: Power Platform 側には強い個人メディアがあります(Reza Dorrani、Matthew Devaney、Pragmatic Works、Collab365)。一方 Zendesk 側の独立系は少数(Internal Note など)で、検索上位の多くは eesel.ai のような **SaaS ベンダーの販促ブログ**です。**両者の交差点**(Zendesk のチケット × Power Automate / Copilot Studio / Azure OpenAI)と、**AIエージェント導入の経済性**(例: Zendesk の解決件数課金)を中立的に扱う媒体は見当たりません。ただし「存在しない」とまでは断定できないため、M1 で再調査します。

**収益の構造**: 無料コンテンツ(SEO、GitHub、LinkedIn)→ ニュースレター(自社リスト)→ 有料テンプレート → 企業研修 → SaaS、の段階型にします。初年度のキャッシュフローは**企業研修**が担い、**SaaS** は M7 以降の検証扱いとします。

**12カ月の目標(仮定)**:
- ニュースレター購読者 3,000〜6,000人
- 累計売上 $40k〜$90k(内訳は §6)
- 法人研修 4〜8件
- SaaS の有料顧客 10〜30社

---

## 2. 市場機会(根拠)

| シグナル | 内容 | 信頼度 |
|---|---|---|
| Zendesk の成果報酬型 AI 課金 | 2024年8月、AIエージェントが自律的に解決した件数のみ課金するモデルを発表。追加の解決は1件 $1.50〜(プランによる)。→ **「AI解決のROIを測る」需要**が生まれる | [公式]+[第三者] |
| Copilot Studio の急拡大 | 約3カ月でカスタムエージェント100万超(2025年5月、Microsoft 発表)。利用組織23万超との報道 | [公式]/[要確認](報道は見出しのみ確認) |
| エージェント構築の民主化 | Microsoft 自身が「2025年に技術的な障壁が下がった」と記述 → 非エンジニアのメーカー層が拡大 | [公式] |
| 公式トレーニングの価格帯 | Zendesk 公式の有料プライベート研修は日本語版の管理者バンドルページで $2,800。無料の公式コースも多数 | [公式]/[要確認] |
| 個人メディアの収益化実績 | Power Platform 系 YouTube で Reza Dorrani が約19.1万人、首位は Pragmatic Works(2026年9月のディレクトリ) | [第三者] |

**示唆**:
- 公式の無料教材(Microsoft Learn、Zendesk Training)と同じ「機能の使い方」で勝負しても勝てません。
- 勝ち筋は **(a)複数製品にまたがる統合**、**(b)ベンダー中立な比較・コスト分析**、**(c)本番で使えるテンプレートやコード**の3点です。

---

## 3. 実在の成功事例(ベンチマーク)

| 事例 | モデル | 学べる点 | 信頼度 |
|---|---|---|---|
| **PowerApps911**(Shane Young) | YouTube → 研修・受託開発。4日間のプライベート研修を Microsoft Marketplace で販売。前身は SharePoint911 | 「無料動画 → 法人研修」の導線。Marketplace への掲載は信頼の源泉になる | [公式] |
| **Pragmatic Works** | 無料コミュニティプラン(50以上のコース)→ 有料オンデマンド、ブートキャンプ、プライベート研修、資格対策、アフィリエイト | フリーミアムの学習ライブラリと法人向けの多段構成 | [公式](コース数はページにより異なる) |
| **Collab365 Academy** | M365 / Power Platform の学習サブスク。Platinum 年額 $350(通常 $420)、7日間の無料トライアル、Teams プランあり | 年額サブスクとチームライセンス | [公式](価格は時期により変動) |
| **Matthew Devaney** | MVP の個人ブログ(2020年6月開始)。「No Ads, No Fluff」。Power Apps / Power Automate の標準規約や ALM ガイドを公開 | **「標準・規約」系の長文ガイドが資産になる**。広告なしで信頼を築く | [公式] |
| **SweetHawk** | Zendesk Marketplace のアプリ群。外部資金なしで成長 | **Zendesk アプリは小規模でも事業になる**(SaaS 段階の参考) | [公式] |
| **The Pragmatic Engineer** | ブログ(2007年〜)→ 有料ニュースレター(2021年、現在は月 $15 / 年 $150)。開始6週間で有料1,000人、2021年末に有料2,700人 / 無料30,000人 | **ブログが有料転換の最大チャネル**。ニッチな B2B は経費精算されやすい | [公式](著者本人の発言) |
| **Ben's Bites** | ニュースレター → AI 教育(個人・チーム向けの買い切り)。「経費で落とせる」と明示 | 法人のチームプランと、経費精算を前提にした価格設計 | [第三者](価格の日付は不明) |
| **The Rundown AI** | 大規模な無料ニュースレターと広告(スポンサー)、加えて有料の University | スポンサー収益は規模が必要。**初年度の柱にはしない** | [第三者](購読者数は自社発表、収益は推計) |

---

## 4. 競合マップ

| 領域 | 主な競合 | 強み | 当社の差別化 |
|---|---|---|---|
| Power Platform 教育 | Reza Dorrani(YouTube)、Pragmatic Works、Collab365、PowerApps911、Matthew Devaney | 規模、MVP の権威、動画の量 | 正面からは戦わない。**CX/サポート業務**の文脈に特化する |
| Zendesk の独立系情報 | Internal Note(Thomas Verschoren、Zendesk / Sunshine 特化ブログ)、Zendesk Community | 深い実装知識 | **Microsoft 連携と AI の経済性**を扱う |
| ベンダーの SEO ブログ | eesel.ai(Zendesk の AI 価格、Copilot、Guide の SEO などを大量に公開) | 記事量、多言語化 | **ベンダー中立**(自社 AI 製品を売り込まない)、再現可能なコードと検証データ |
| Zendesk の公式研修 | training.zendesk.com、Zendesk Academy、Udemy、Edstellar | 公式資格、価格の安さ(無料〜) | 公式がやらない **他社製品との統合研修**(Zendesk × M365) |
| AI ニュースレター | The Rundown AI、Ben's Bites ほか | 規模 | 一般的な AI ニュースではなく、**業務自動化の実装**に絞る |
| Zendesk アプリ | SweetHawk、Knots(Studio by Knots) | 導入実績 | 機能で競わず、**AI解決コストの分析**というニッチを取る |

---

## 5. 媒体設計

### 5.1 ブランド案(仮)
- **ResolveOps**、"The Resolution Layer"、"AgentOps Desk" の3案。
- **独立性の表明**: 「Zendesk / Microsoft とは提携していない独立メディア」と全ページに明記します。商標ガイドラインに従い、ロゴを使わず、ドメインに "zendesk" や "microsoft" を含めません。

### 5.2 対象読者
1. **Support Ops / CX Ops マネージャー**(Zendesk 管理者): AI エージェント導入とコスト最適化に関心がある。予算は持たず、上申する立場。
2. **Power Platform メーカー / CoE リード**: Zendesk などの外部 SaaS との連携、ガバナンス、ALM に関心がある。
3. **CX / IT の意思決定者**(Director / VP): ROI、ベンダー比較、リスクに関心がある → 研修と SaaS の購買者。

### 5.3 コンテンツの柱(英語)
| 柱 | 例 | 目的 |
|---|---|---|
| **統合レシピ** | "Zendesk → Power Automate: auto-triage tickets with Azure OpenAI"、"Copilot Studio agent that reads Zendesk Help Center" | SEO、GitHub |
| **AI の経済性** | "Zendesk AI agent resolution cost calculator"、"Copilot Studio vs Zendesk AI agents: cost per resolution" | 意思決定者、SaaS への導線 |
| **標準・ガバナンス** | "Power Platform DLP policies for support teams"、"Zendesk trigger naming standards" | 長期の SEO 資産、テンプレート販売 |
| **月次の変更点** | Zendesk / Copilot Studio / Power Automate のリリースノートを実務への影響で解説 | ニュースレターの定番枠 |
| **ケーススタディ** | 実際の導入(顧客の許可を得たものだけ)。架空の事例は作らない | 信頼、研修販売 |

---

## 6. 統合収益モデル

### 6.1 チャネルの役割(フライホイール)

```
SEO記事 ─┬─> GitHubリポジトリ(無料サンプル) ─┐
LinkedIn ─┤                                   ├─> ニュースレター登録 ─> 有料テンプレート ─> 企業研修 ─> SaaS
技術記事  ┘  (dev.to / Medium / 寄稿)          ┘      (自社リスト)       ($29–$299)        ($3k–$12k)  ($49–$299/月)
                                                         └──────── スポンサー(M9以降、購読者3,000人超から) ──┘
```

| チャネル | 役割 | 収益化 | 主な KPI |
|---|---|---|---|
| 英語 SEO | 恒常的な新規流入 | 間接 | 自然検索セッション、登録率 |
| ニュースレター(週1回) | 自社資産、信頼構築 | M9以降のスポンサー、有料版は任意 | 購読者数、開封率、CTR |
| GitHub | 技術的な信頼、被リンク獲得 | 無料版 → Pro テンプレートへの導線 | スター数、リポジトリ経由の登録 |
| LinkedIn | 意思決定者へのリーチ | 研修のリード獲得 | フォロワー、DM・問い合わせ数 |
| 技術記事(寄稿) | 権威、被リンク | 間接 | 被リンク数、紹介流入 |
| 有料テンプレート | 最初の売上、需要検証 | 買い切り $29〜$299 | 販売数、返金率 |
| 企業研修 | **初年度の主な収益源** | $3k〜$12k / 件 | 商談数、成約率 |
| SaaS | 経常収益(MRR) | $49〜$299 / 月 | 有料顧客数、解約率 |

### 6.2 商品ラインナップ(初期案)
| 商品 | 価格(仮) | 内容 |
|---|---|---|
| Zendesk × Power Automate Starter Pack | $49 | フロー5本、エラー処理、セットアップガイド |
| Support AI Agent Playbook | $149 | Copilot Studio / Zendesk AI の設計テンプレート、評価シート、ROI 計算表 |
| Governance Kit(CoE 向け) | $299 / チームライセンス | DLP、命名規約、ALM パイプラインのテンプレート |
| 半日ワークショップ(リモート) | $3,000(定員15名) | 自社の Zendesk データで AI 自動化を設計する |
| 2日間ブートキャンプ | $8,000〜$12,000 | 実装と CoE 立ち上げ。研修後30日の Q&A 付き |
| SaaS「Resolution Analytics」(仮) | $49〜$299 / 月 | Zendesk の AI 解決件数、コスト、エスカレーション率を可視化し、人手対応と比較 |

> 参考価格: Zendesk 公式の有料管理者研修 $2,800 [要確認]、Collab365 年額 $350 [公式]、The Pragmatic Engineer 年額 $150 [公式]。

### 6.3 12カ月の収益シナリオ(**仮定であり予測ではない**)
| 収益源 | 保守 | 基準 | 主な仮定 |
|---|---|---|---|
| テンプレート | $4,000 | $10,000 | 平均 $80 × 50〜125個(M3以降) |
| 企業研修 | $24,000 | $54,000 | 保守: 半日4件と2日1件、基準: 半日8件と2日3件 |
| SaaS | $3,000 | $12,000 | M8に開始。M12時点で MRR $1k〜$3k |
| スポンサー | $2,000 | $8,000 | M9以降、1号 $250〜$600 |
| アフィリエイト等 | $500 | $2,000 | 実際に使うツールのみ紹介。開示を徹底 |
| **合計** | **約$33,500** | **約$86,000** | |

**コストの目安**(月額、仮定):
- ドメイン、ホスティング、ニュースレター配信: $50〜$150
- 開発用の Microsoft / Zendesk 環境: 下記参照、$100〜$300
- SEO ツール: $0〜$130
- 年間キャッシュ支出の上限案: **$6,000**(創業者の労働時間は別途記録する)

開発環境について: Microsoft 365 Developer Program や Zendesk のトライアル / 開発者用サンドボックスが使えるかどうかは、M1 に確認します。

---

## 7. 12カ月実行計画

| 月 | テーマ | 主要成果物 | 完了条件(検証可能なもの) |
|---|---|---|---|
| **M1** | 検証と基盤 | 再調査で空白地帯を確認(競合30件の一覧)。ブランド・ドメインの商標調査。サイト(静的生成)、ニュースレター、GitHub org。**読者インタビュー10件** | インタビュー議事録10件。キーワード調査100語(検索量の出典付き) |
| **M2** | コア資産 | 柱記事8本、GitHub リポジトリ2本(Zendesk × Power Automate、AI コスト計算機)、LinkedIn 週3投稿 | 記事が公開されインデックスされる。リポジトリにテストと README がある |
| **M3** | 初売上 | Starter Pack($49)を販売開始。ニュースレター週1回開始 | **初の有料販売1件以上**。購読者300人 |
| **M4** | 研修の検証 | 半日ワークショップの提案書と無料ウェビナー1回 → 有料パイロット(割引価格) | **研修1件の受注**、または断られた理由10件の記録 |
| **M5** | 権威の獲得 | 寄稿2本(dev.to、コミュニティ、カンファレンスの CFP)。コスト比較レポート | 被リンク10件。購読者800人 |
| **M6** | 半期レビュー | Playbook($149)。KPI レビューで撤退・方向転換の判断 | KPI 表。**継続 / 方向転換の判断を記録** |
| **M7** | SaaS の検証 | Resolution Analytics のモック、WTP(支払意思)インタビュー15件、事前予約ページ | 事前予約5件、または中止の判断 |
| **M8** | SaaS の MVP | Zendesk アプリとして非公開ベータ(OAuth、読み取り専用)。セキュリティレビュー | ベータ5社。データ処理方針を文書化 |
| **M9** | スポンサー開始 | 媒体資料(購読者数、開封率は実数のみ) | 購読者2,000人以上、スポンサー1社 |
| **M10** | 研修の拡大 | 2日間ブートキャンプ、Governance Kit、パートナー(SI)への紹介制度 | ブートキャンプ1件受注 |
| **M11** | SaaS の公開 | Zendesk Marketplace へ申請(審査期間を考慮)、料金ページ | 有料顧客10社(保守シナリオ) |
| **M12** | 年次レビュー | 年次レポート(実データ)。2年目計画(有料会員制、日本語版の検討) | 損益表、KPI の実績と目標の比較 |

### 週次の運用リズム(1〜2名体制を想定)
| 曜日 | 作業 |
|---|---|
| 月 | キーワード・ニュースの選定 |
| 火〜水 | 記事1本とコード |
| 木 | ニュースレター |
| 金 | LinkedIn 3投稿の作成、商談・研修 |
| 月末 | KPI レビュー |

---

## 8. KPI ダッシュボード(毎月測定)
- **流入**: 自然検索セッション、上位10位のキーワード数、被リンク数
- **資産**: 購読者数、開封率(目安40%以上)、GitHub スター数
- **収益**: テンプレート売上、研修の商談数・成約数、MRR、解約率
- **効率**: 記事1本あたりの作成時間、チャネル別の売上 / 時間

---

## 9. リスクと対策
| リスク | 対策 |
|---|---|
| **AI 検索による SEO クリックの減少**(AI Overviews など) | 自社リスト(ニュースレター)、GitHub、LinkedIn に分散する。計算機など**ツール型コンテンツ**を重視する |
| 公式の無料教材との競合 | 製品横断・ベンダー中立・本番品質のコードに特化する |
| 商標・提携の誤認 | 独立性を明記する。ロゴを使わない。商品名にベンダー名を冠しない |
| SaaS の顧客データ処理 | 最小権限、読み取り専用。M8にセキュリティレビュー。必要に応じて DPA を整備 |
| プラットフォーム変更(API、価格) | 月次の変更点解説をコンテンツ化し、リスクを商機に変える |
| 創業者の時間不足 | M6で撤退・方向転換の判断をする。チャネルを減らす優先順位: スポンサー → SaaS → 寄稿 |
| ベンダー系 SEO ブログの物量(eesel.ai など) | 量で競わない。検証データと再現可能なコードで差別化する |

---

## 10. 創業者の承認が必要な事項
1. ブランド名とドメインの決定(商標調査の後)
2. 年間支出上限 $6,000 の承認とツール選定(ニュースレター配信基盤など)
3. 外部発信(LinkedIn、寄稿、インタビュー依頼)の開始承認
4. 研修価格の決定
5. SaaS を M7 に検証するか、2年目に延期するか

---

## 出典(2026-11-28 検索)
- PowerApps911: https://powerapps.microsoft.com/en-cy/partners/powerapps911/ ・ https://marketplace.microsoft.com/fr-fr/product/powerapps911_5152967.privatepowerappsandflowclass?country=US ・ https://sessionize.com/shane-young/
- Matthew Devaney: https://www.matthewdevaney.com/page/31/ ・ https://collab365.com/?p=64308
- Collab365 Academy 価格: https://academy.collab365.com/pricing ・ https://collab365.com/your-account
- Internal Note: https://www.producthunt.com/products/internal-note
- SweetHawk / Knots: https://sweethawk.com/about ・ https://supportapps.org/zendesk/compare/studio-by-knots/vs/sweethawk-suite
- The Rundown AI: https://www.rundown.ai/advertise-with-us ・ https://www.builtbyfoundry.io/blog/rowan-cheung-the-rundown-1-7m-readers-29-plan-70-percent-expensed ・ https://www.creativeainews.com/articles/ai-newsletter-landscape-2026/
- Pragmatic Works: https://pragmaticworks.com/power-bi ・ https://success.pragmaticworks.com/power-bi-on-demand-training
- The Pragmatic Engineer: https://newsletter.pragmaticengineer.com/p/the-pragmatic-engineer-five-years ・ https://newsletter.pragmaticengineer.com/p/one-million?open=false ・ https://www.lennysnewsletter.com/p/leaving-big-tech-to-build-the-1-technology
- Ben's Bites: https://bensbites.com/ ・ https://emailbreakdown.beehiiv.com/p/inside-2-ai-newsletter-playbooks ・ https://creatoreconomy.so/p/how-i-built-a-7-figure-business-with-ai-ben-tossell
- eesel.ai: https://www.eesel.ai/blog/zendesk-guide-seo-meta-titles-descriptions
- Reza Dorrani: https://developereducators.com/channel/rezadorrani/ ・ https://sponsorradar.com/channels/rezadorrani ・ https://vidiq.com/youtube-stats/channel/UCvBYTqRx-n_8KzFO0MJlUVw
- Zendesk の成果報酬型課金: https://zendesk.com/newsroom/articles/zendesk-outcome-based-pricing ・ https://www.cxtoday.com/crm/zendesk-outlines-its-unique-pricing-strategy-for-ai-agents/ ・ https://futurumgroup.com/insights/zendesk-announces-outcome-based-pricing-model-for-ai-agents
- Copilot Studio の普及: https://www.microsoft.com/en-us/microsoft-copilot/blog/?p=5263 ・ https://www.cxtoday.com/contact-center/microsoft-hits-1mn-custom-ai-agent-milestone-with-230000-organizations-using-copilot-studio/ ・ https://www.microsoft.com/en-us/microsoft-copilot/blog/?p=6845
- Zendesk 研修: https://support.zendesk.com/hc/en-us/articles/4408843500058-Start-here-Zendesk-Training-Offerings-Overview ・ https://training.zendesk.com/custom-training-zendesk-essentials-admin-overview-remote ・ https://www.edstellar.com/corporate-training/customer-experience-service/zendesk-administration-support-operations-course

**未確認事項(M1で確認)**: Power Automate の Zendesk コネクタの現行仕様とライセンス区分、Zendesk Marketplace の審査期間と手数料、Zendesk 公式研修の現行価格、競合の網羅性。
