---
title: "2026 后黑五与网一收官期 VPS 补货观察：102 条全量数据拆解真实在售格局与性价比指数"
date: 2026-12-02
slug: "2026-12-02-post-black-friday-vps-restock-and-value-index"
url: "/article-2026-12-02-post-black-friday-vps-restock-and-value-index.html"
description: "基于 2026 年 12 月 1 日 02:20 UTC 收录的 102 条 LET/LEB 实时促销数据，系统统计后黑五窗口期的在售/售罄分化、价格带分布、循环折扣占比与高频厂商实测选购建议。"
categories: ["行情观察"]
---
随着黑五周末与网一（Cyber Monday）主波促销逐步收官，海外特价 VPS 市场正式进入「余量补货、部分售罄、长效常规款接棒」的后黑五窗口期。根据本站 **2026 年 12 月 1 日 02:20 UTC** 最新一轮汇总的 **102 条有效促销记录**（其中 LowEndTalk 83 条、LowEndBox 19 条），我们对全量在档套餐的库存分化、价格区间、处理器平台与代表厂商进行了交叉统计，帮助你在促销退潮期避开失效旧帖，精准锁定仍有真实库存的循环折扣机型。

## 一、 全量 102 条样本大盘：循环款接近半数，明确在售仅 13 条

在后黑五阶段，只看首帖标题的「黑五特价」极易踩空。将 102 条记录按活动性质、库存状态与年化价格带拆解后，市场真实供需格局非常清晰：

| 统计维度 | 真实统计结果 | 占比 / 选型解读 |
| :--- | :--- | :--- |
| 数据源构成 | LET 83 条 / LEB 19 条 | LET 仍为主力放量池，LEB 偏重专题长效款 |
| 活动性质分布 | `black_friday` 73 条、`sale` 12 条、`regular` 9 条、`launch` 4 条、`restock` 2 条 | 黑五主题仍占 71.6%，但新品与补货帖开始接棒 |
| 明确库存状态 | `ON_SALE` 13 条、`PARTIAL` 2 条、`SOLD_OUT` 18 条、`LIKELY_SOLD_OUT` 2 条 | 明确售罄/疑似售罄已达 20 条，抢购期高热度机型大面积断货 |
| 待确认状态 | `UNVERIFIED` 55 条、`UNVERIFIED_STALE` 12 条 | 商家未在末页回帖明示库存，下单前需在官网购物车实测 |
| 循环折扣（`Recurring`） | 47 / 102 条（46.1%） | 接近半数明确支持续费同价，长期业务应优先锁定这 47 条 |
| 首档折算年化价格带 | `<= $15/年` 40 条、`$15–$30/年` 15 条、`$30–$60/年` 14 条、`> $60/年` 21 条（12 条未标价） | $15/年以内入门档供给最拥挤，竞争最激烈 |

> 关键观察：本轮 **40 条年化 $15 以内的低价款** 中，既有适合长跑的循环 KVM，也混杂了大量仅首年优惠或已售罄的引流款。筛选时建议在[实时促销雷达](/article-deals-radar.html)同时开启「在售」或「大力度」过滤，并点开详情核对商家回帖证据。

## 二、 地区与处理器格局：Ryzen 9 9950X 领跑高频阵营，欧美热门机房稳居前列

从 102 条记录的标签频次来看，硬件与机房分布呈现两个明确趋势：

1. **高频桌面旗舰 CPU 持续下放**：在可识别 CPU 型号的记录中，**Ryzen 9 9950X** 以 10 次上榜位居第一，其次为 **Ryzen 9 7950X**（7 次）与 **Ryzen 9 5950X**（5 次），企业级 **EPYC**（7663 / 7742 / 4344P / 4565P 等）稳定承担高并发与大内存线，而经典 **Xeon E5-2690 / 2650 / 2699**（各 4 次）则继续守住超低价与大盘存储市场（不同平台负载选型可参考[EPYC vs Ryzen vs Xeon E5 指南](article-epyc-vs-ryzen-vs-xeon-e5-vps-workload-guide.html)）。
2. **核心节点集中度极高**：欧美地区由 **Los Angeles（10 次）**、**Frankfurt（9 次）**、**New York（8 次）** 与 **Amsterdam（8 次）** 领跑，亚太则集中在 **Hong Kong（6 次）** 与 **Singapore（6 次）**，南欧 **Milan（6 次）** 与美中 **Dallas（6 次）** 成为近两周补货黑马。

## 三、 代表厂商实测格局：谁还有货、谁已售罄、谁值得买？

结合本轮 `data/deals.json` 中真实收录的代表性厂商记录，我们按「明确在售 / 待核验新品 / 售罄与旧帖提醒」三类整理对比如下：

| 厂商 | 当前状态 | 起步/参考报价 | 核心硬件与区域特征 | 循环折扣 / 实操建议 |
| :--- | :--- | :--- | :--- | :--- |
| **Gullo's Hosting** | `ON_SALE`（3 天内） | `$1.00 / $8.00 / $12.00/年` | NAT/轻量系列，高配线至 32G/360G SSD | **循环**（最高 40% off，码 `LET10OFF` / `LET20OFF` / `LET40OFF`），适合极低成本监控与 IPv6/NAT 实践 |
| **RAVNIX** | `ON_SALE`（当日） | `$10.00 / $16.00 / $49.00/年` | 4C / 8G / 50G / 10TB 档，Xeon E5-2699，Atlanta / Milan | **循环**，美东与米兰少见 10 美元档循环大内存补充 |
| **natvps.cc** | `ON_SALE`（1 天内） | `$7.50 / $14.00 / $24.00/年` | 2C / 4G / 35G NVMe，EPYC 7742 / Ryzen 9 5950X，立陶宛 / 芬兰 | 非循环（最高 30% off，码 `CM30`），适合北欧/东欧 NAT 练手，注意端口映射限制 |
| **SmokyHosts** | `ON_SALE` / `UNVERIFIED` | `$11.11/年`（黑五 HDD 线）或 `$100/年` 商业线 | 印度节点，含 3TB HDD 大盘线与常规 SSD 线 | **循环**，优惠码 `PREM50OFF` / `PROMO50VPS` / `STORVPS1`（赠 3 个月与双倍 SSD） |
| **RackNerd** | `UNVERIFIED`（当日/11 天） | `$9.49 / $15.98 / $21.99/年` | 达拉斯等节点，新线含 Ryzen 7 250 + NVMe | 11 天前主力黑五帖标注**循环 + 双倍流量**，当日新帖需在结账页复核循环条款 |
| **Infrawire** | `UNVERIFIED`（1 天内） | `$7.31 / $9.14 / $12.82/月` | Ryzen 9 9950X + NVMe SSD，香港 / 巴黎 / 伦敦 / 法兰克福 / 阿姆斯特丹 | **循环**（最高 20% off，码 `LOWENDBOX` / `NEWCUSTOMER`），早先 9 天前 Launch 帖已标 `SOLD_OUT`，认准最新黑五帖 |
| **HostSailor** | `UNVERIFIED`（当日） | `$17.96 / $18.00 / $32.36/年` | AMD EPYC 9534 + NVMe（8GB RAM 档起跳） | 非循环（最高 70% off，码 `BFCM`），首年算力性价比极高但第二年须按原价评估 |
| **Netfront** | `UNVERIFIED`（当日） | `$28.00/年` | 1C / 1G / 20G SSD，香港节点 | 非循环（最高 40% off，码 `LET2026BF40OFF` / `LET2026BFFLASH`），港线低门槛试水 |
| **DeluxHost** | 部分 `SOLD_OUT` / 部分 `ON_SALE` | `€5.00/年` 或 `€6.00/年` 起 | Ryzen 9 7950X / EPYC 7551P / Xeon E5-2699，NVMe SSD | 0 天前 `€5/年` 闪电款已 `SOLD_OUT`，55 天前补货线仍 `ON_SALE`，需盯紧官方补货公告 |
| **CloudServer** | `SOLD_OUT`（当日）/ `UNVERIFIED`（2 天） | `$9.00/年` 或 `$11.99/年` 起 | 洛杉矶 / 纽约，1C/1G/20G SSD/5TB 流量 | 当日 Dollar-a-Month 主帖已标 `SOLD_OUT`，下单前务必核对购物车库存 |
| **DartNode** | `LIKELY_SOLD_OUT`（3 天） | `$2.00 / $10.00/年` 起 | 犹他（Utah），Ryzen 9 9950X / Xeon E5-2650 | **循环**，Warehouse 特价抢手且 66 天前旧帖已标 `UNVERIFIED_STALE`，捡漏需看官网实时余量 |
| **Servitro / EthernetServers** | `UNVERIFIED_STALE`（31 / 72 天） | `$12.00/年`（Servitro）/ `$2.25/月`（EthernetServers） | 法兰克福 EPYC/9950X；美欧多城免费升级 | 已进入陈旧待核验区间，下单前先确认优惠码 `BFJH1873LA` 等是否仍有效 |

## 四、 后黑五窗口期的三条实战采购法则

1. **先筛「循环折扣 + 近期活跃」，再看绝对低价**：本轮样本中有 12 条处于 `UNVERIFIED_STALE`（超过 30 天未更新）且 20 条已明确售罄。对于长期建站与 Docker 业务，优先从 47 条标注 `Recurring` 的记录中筛选近 7 天内更新的条目（如 RackNerd、RAVNIX、Infrawire、Gullo's Hosting），比盲目抢非循环的 70% 首年折扣更省心。
2. **区分「多档位母鸡参数」与「最低价入门档」**：部分帖子（如 CloudServer、Infrawire、PureVoltage）同时列出 `$9–$12` 入门价与 `128GB–512GB RAM` 母鸡/高配线。点击下单前务必确认所选 `pid` 对应的是 `1C/1G` 还是 `4C/8G`，避免预期落差。
3. **NAT / 仅 IPv6 低价款先查网络边界，新机必做验收**：对 Gullo's Hosting、natvps.cc 等 `$1–$8/年` 的超低价 NAT 机型，务必提前规划好端口转发或 Cloudflare 回源策略（可参照[NAT IPv4 vs 独立 IPv4 避坑指南](article-nat-ipv4-vs-dedicated-ipv4-vps-port-forwarding-guide.html)）；独立 IP 机型开通后，建议立即对照[新购 VPS 验收测速指南](guide-benchmark.html)完成 CPU Steal、4K 随机读写与回程路由测试，并参考[低成本 VPS 备份与迁移 SOP](article-low-cost-vps-backup-and-migration-sop.html)接入 Restic 异地备份。
