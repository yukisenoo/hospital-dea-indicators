# 病院別の出典と集計方法

[研究概要](../README.md) · [観測値](../data/hospitals.json)

## どのデータを使ったか

対象は関東の特定機能病院のうち、この分析に収録した23病院です。関東の全病院を代表する標本ではありません。各病院について、人員と病床の3指標、入院・外来の2指標、救急関連の6指標を収録しています。基本分析は入院・外来の2指標を使い、追加分析では救急関連を含む8指標から1〜5個を選びます。

- 人員・病床・患者数の主な出典は、厚生労働省の[医療情報ネット（ナビイ）](https://www.iryou.teikyouseido.mhlw.go.jp/)です。各病院が報告した情報を掲載する[医療機能情報提供制度](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/iryou/teikyouseido/index.html)のサイトです。東京大学医学部附属病院の患者数には病院の公式統計を使用しています。
- 施設の特定には、厚生労働省の[オープンデータ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/iryou/newpage_43373.html)の2025年12月1日時点の病院施設情報を使い、施設名とIDから個別ページを照合しました。この日付は施設一覧の基準日です。
- 患者数は各病院の公表資料と[関東信越厚生局の特定機能病院業務報告書](https://kouseikyoku.mhlw.go.jp/kantoshinetsu/shinsei/tokuteikino/tatiiri_kensa.html)でも照合しました。令和7年度業務報告書の「前年度の平均の入院患者、外来患者及び調剤の数」は2024年度の実績です。下表には、年次資料で入院・外来の両方が収録値と表示精度の範囲で対応する場合に、その資料と年度を示しています。

## 23病院の施設情報と患者数

病院名を選ぶと厚生労働省の施設ページが開きます。更新日は照合時にページに表示された日付です。患者数の対象年度や職員数の基準日は、更新日からは決まりません。入院・外来の列はプログラムで使用した1日平均患者数（人／日）です。

| 医療情報ネットの施設ページ | ページ更新日 | 入院 | 外来 | 患者数の照合先 |
| --- | --- | ---: | ---: | --- |
| [順天堂大学医学部附属順天堂医院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1131200600&kikanKbn=1&prefCd=13) | 2026/3/18 | 965.7 | 3,745.8 | 医療情報ネット |
| [日本医科大学付属病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1131200730&kikanKbn=1&prefCd=13) | 2026/3/31 | 750.0 | 1,708.6 | [2024年度・業務報告書](https://kouseikyoku.mhlw.go.jp/kantoshinetsu/13_R7nihonika.pdf#page=3) |
| [日本大学医学部附属板橋病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1134301090&kikanKbn=1&prefCd=13) | 2026/9/8 | 650.2 | 1,857.5 | 医療情報ネットの旧掲載値。下記参照 |
| [東邦大学医療センター大森病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1132301100&kikanKbn=1&prefCd=13) | 2026/4/1 | 653.5 | 2,060.5 | 医療情報ネット |
| [北里大学病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1410724400&kikanKbn=1&prefCd=14) | 2026/3/2 | 884.4 | 2,414.2 | 医療情報ネット |
| [聖マリアンナ医科大学病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1408856800&kikanKbn=1&prefCd=14) | 2026/3/3 | 865.0 | 1,982.8 | 医療情報ネット |
| [東海大学医学部付属病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1402004100&kikanKbn=1&prefCd=14) | 2026/3/24 | 789.0 | 2,399.0 | 医療情報ネット |
| [自治医科大学附属病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1090007051&kikanKbn=1&prefCd=09) | 2025/6/27 | 816.7 | 2,516.9 | 医療情報ネット |
| [東京慈恵会医科大学附属病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1130501010&kikanKbn=1&prefCd=13) | 2026/3/31 | 774.0 | 2,662.0 | 医療情報ネット |
| [慶應義塾大学病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1130900280&kikanKbn=1&prefCd=13) | 2026/9/3 | 850.6 | 3,182.6 | 医療情報ネット |
| [獨協医科大学病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1090007052&kikanKbn=1&prefCd=09) | 2025/6/30 | 932.0 | 2,069.0 | [2025年度・病院概要](https://www.dokkyomed.ac.jp/hosp-m/hospital/overview/) |
| [埼玉医科大学病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1110041900&kikanKbn=1&prefCd=11) | 2026/3/24 | 695.4 | 1,713.4 | 医療情報ネット |
| [昭和医科大学病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1132000230&kikanKbn=1&prefCd=13) | 2026/3/31 | 663.0 | 1,488.6 | 医療情報ネット |
| [杏林大学医学部付属病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1138100770&kikanKbn=1&prefCd=13) | 2026/7/16 | 794.0 | 1,945.0 | [2025年度・病院概要](https://www.kyorin-u.ac.jp/hospital/introduction/hospital_summary/) |
| [帝京大学医学部附属病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1134301120&kikanKbn=1&prefCd=13) | 2026/4/1 | 686.9 | 1,469.3 | 医療情報ネット |
| [東京科学大学病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1131200280&kikanKbn=1&prefCd=13) | 2026/3/27 | 667.0 | 2,068.7 | [2024年度・医科](https://www.tmd.ac.jp/medhospital/about/document/database.pdf#page=1) |
| [千葉大学医学部附属病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1205424000&kikanKbn=1&prefCd=12) | 2026/3/18 | 631.4 | 2,034.2 | [2024年度・業務報告書](https://kouseikyoku.mhlw.go.jp/kantoshinetsu/08_R7chiba.pdf#page=3) |
| [筑波大学附属病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=108610019&kikanKbn=1&prefCd=08) | 2026/3/13 | 706.0 | 1,781.1 | 医療情報ネット |
| [東京大学医学部附属病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1131200150&kikanKbn=1&prefCd=13) | 2026/3/23 | 898.0 | 2,592.0 | [2024年度・病院概要](https://www.h.u-tokyo.ac.jp/about/houkou/pdf/th_outline_2025-2026_202507.pdf#page=7) |
| [防衛医科大学校病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1108678500&kikanKbn=1&prefCd=11) | 2026/3/16 | 310.8 | 1,102.5 | 医療情報ネット |
| [横浜市立大学附属病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1405511200&kikanKbn=1&prefCd=14) | 2026/3/6 | 537.5 | 1,859.6 | 医療情報ネット |
| [東京医科大学病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1131000640&kikanKbn=1&prefCd=13) | 2026/3/31 | 798.6 | 2,553.3 | [2024年度・業務報告書](https://kouseikyoku.mhlw.go.jp/kantoshinetsu/11_R7tokyoika.pdf#page=3) |
| [群馬大学医学部附属病院](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1100000001&kikanKbn=1&prefCd=10) | 2026/3/31 | 615.3 | 1,855.7 | 医療情報ネット |

患者数の照合先が「医療情報ネット」の15病院では、病床種別ごとに集計した入院患者数と外来患者数が収録値に一致します。日本大学医学部附属板橋病院を含む計16病院については、実績年度を特定できていません。年次資料との一致も、当初の取得日や全指標の基準日が一致することまでは保証しません。各病院のページは更新されるため、計算の再現にはリポジトリに保存した観測値を使用します。

## 人員・病床・患者数の集計方法

| 役割 | コードの列 | 公表値との対応 |
| --- | --- | --- |
| 入力 | `doctors` | 人員配置の医師総数（常勤換算）。歯科医師は別項目 |
| 入力 | `beds` | 届出・許可病床の計。病床種別の内数を二重に加えない |
| 入力 | `nursing_plus_assistant` | 看護師と准看護師の常勤換算数の合計。助産師は含めない |
| 出力 | `inpatient_day_avg` | 1日平均入院患者数。病床種別に分かれる場合は内数を除いて合計 |
| 出力 | `outpatient_day_avg` | 1日平均外来患者数。在宅患者の欄は加えない |

例えば順天堂医院の入院患者数は、一般病床954.8人と精神病床10.9人を足して965.7人です。埼玉医科大学病院では、[人員配置の公表値](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1110041900&kikanKbn=1&prefCd=11)の看護師838.13人と准看護師12.42人を足すと850.55人です。合計を小数第1位に丸めた850.6人を使います。

## 救急関連の6指標

厚生労働省の[令和6年度病床機能報告](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/open_data_00018.html)から、2023年4月〜2024年3月の年間実績を使いました。救急医療入院患者数は病棟票から病院単位に集計し、ほかの5項目は施設票の値を使いました。

| コードの列 | 年間実績 | 単位 |
| --- | --- | --- |
| `emergency_inpatients` | 救急医療入院患者数 | 人 |
| `ambulance_acceptances` | 救急車受入件数 | 件 |
| `holiday_patients` | 休日に受診した患者数 | 人 |
| `holiday_immediate_admissions` | 休日に受診し、直ちに入院した患者数 | 人 |
| `night_out_of_hours_patients` | 夜間・時間外に受診した患者数 | 人 |
| `night_out_of_hours_immediate_admissions` | 夜間・時間外に受診し、直ちに入院した患者数 | 人 |

休日と夜間・時間外の即入院患者数は、それぞれの受診患者数の内数です。各指標は個別の出力として扱い、人数を合算していません。

## 比較するときの注意点

- 東京科学大学病院の入院667.0人は、[業務報告書の歯科等以外の欄](https://kouseikyoku.mhlw.go.jp/kantoshinetsu/23_R7kagaku.pdf#page=3)の666.97人を小数第1位に丸めた値と一致します。外来2,068.7人は[病院の2024年度医科統計](https://www.tmd.ac.jp/medhospital/about/document/database.pdf#page=1)と一致します。業務報告書の外来は2,068.64人で、末尾に差があります。患者数は医科に限りますが、病床や看護職員が医科だけを対象にしているかは確認できません。
- 東京大学医学部附属病院の外来2,592人は[病院概要の2024年度実績](https://www.h.u-tokyo.ac.jp/about/houkou/pdf/th_outline_2025-2026_202507.pdf#page=7)で、人間ドックを含みます。[同じ年度の統計資料](https://www.h.u-tokyo.ac.jp/participants/annai/__icsFiles/afieldfile/2025/08/22/youran_2025-2026_all.pdf#page=18)では外来と検診を別に集計しており、外来のみでは2,572人です。杏林大学医学部付属病院の外来は救命センターを含みます。
- 日本大学医学部附属板橋病院は、2025年7月11日更新分の記録にある990床、入院650.2人、外来1,857.5人を使いました。[2026年9月8日更新の施設ページ](https://www.iryou.teikyouseido.mhlw.go.jp/znk-web/juminkanja/S2430/initialize?kikanCd=1134301090&kikanKbn=1&prefCd=13)では988床、入院665.6人（636.6＋29.0）、外来1,761人です。過去の分析を再現できるよう、保存した値を維持しています。

救急関連の実績と入院・外来の患者数には年度のずれがあります。ここでは23病院の観測値を固定し、効率評価にどの指標を使うかで結果がどの程度変わるかを比較しています。
