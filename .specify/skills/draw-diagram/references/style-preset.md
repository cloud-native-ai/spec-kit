# 默认样式预设（CSS 式单点默认值）

> 本文件是**所有图元默认样式值的唯一事实源**。类比 CSS：图元出生即带这套默认值，
> 不需要逐条从各规则分别推导。任何引擎实现都先套本预设，再按需局部覆盖。
> 修改默认值只改这里，不在别处复述。

## 1. 为什么需要预设

样式规则原本散在四处（线宽在 [visual-layering](./visual-layering.md)、间距在 [routing-space](./routing-space.md)、
尺寸在 [grid-and-size](./grid-and-size.md)、类型在 [semantic-model](./semantic-model.md)），
每张图都要把四份规则各自推一遍。**漏推一条，图就不一致**——这是"同一张图里图元风格参差"的常见来源。

预设把这些默认值收敛成一张表：**默认即一致**，偏离才是显式决策。

## 2. 默认值清单（单位：pt，除注明外）

### 2.1 间距（间隙）

| 键 | 默认值 | 说明 |
|---|---|---|
| `gap.min` | **4pt** | **任意两个相邻图元之间的最小间隙**，任何条件下不得小于此值 |
| `gap.sibling` | 10pt | 同层并排兄弟的常规间隙 |
| `gap.group` | 16pt | 分组/容器内边距 |
| `gap.zone` | 24pt | 分区之间的基本间隙（与线无关） |
| `gap.margin` | 24pt | 画布外边留白 |

- `gap.min = 4pt` 是**底线**：即使为了对齐而压缩其他间距，也不得让两个图元贴在一起。
  依据：图元首尾相接会让读者无法分辨边界（实测反例：多个容器内图元间隙为 0，视觉上糊成一片）。

### 2.2 线

| 键 | 默认值 | 说明 |
|---|---|---|
| `line.width` | **1pt** | 默认线宽；强调用 2pt |
| `line.width.max` | **2pt** | 线宽上限，禁止更粗 |
| `line.style` | solid | 自定义架构图的边框与连线默认同为实线；只按全图共享的 `stroke_axis` 改虚实。异步、授权、技术分区、图例便签均不自动触发虚线；标准 UML 原生记号不受本预设覆盖 |
| `line.dash` | `6 4` | 虚线段长 |
| `line.arrow` | block | 默认箭头形状 |
| `line.labelFill` | **none** | 边标签背景：**无填充**，不得用不透明白底 |
| `line.minGap` | **1pt** | 任意两条线之间的最小间距（含平行与共线） |

**`line.labelFill = none` 的理由**：边标签若铺不透明白底，会把它下方穿过的线"截断"，
读者看到的是"线到这里断了"。标签只需要文字本身可读，背景应交给底色。
引擎若不支持真透明，用 `labelBackgroundColor=none`；再不行宁可不加背景，
也不要用白色实心底盖线。

**`line.minGap = 1pt` 的理由**：两条线贴在一起会被看成一粗一细或一条线，
导致关系读错。平行线与共线的重合段都必须留出这条缝。

**扇入例外**：多条线汇聚到**同一目标的同一入口**时，最后一段在物理上必须重合
（入口只有一个）。这不算违规，但聚集长度应尽量短——从目标入口处才合流，
不要在远处就并入同一通道。校验报告用 `fan_in_overlap` 区分这类与真正的平行重叠。

### 2.3 尺寸

| 键 | 默认值 | 说明 |
|---|---|---|
| `size.leaf.h` | 24pt | 叶子统一行高 |
| `size.leaf.w` | 140pt | 叶子默认宽度（M 档） |
| `size.radius` | 0pt | 默认直角；圆角需显式声明 |
| `size.title.h` | 24pt | 容器标题栏高度 |

### 2.4 文字

| 键 | 默认值 | 说明 |
|---|---|---|
| `font.leaf` | 11pt | 叶子标签字号 |
| `font.container` | 12pt | 容器标题字号 |
| `font.min` | 10pt | 最小可读字号，不得更小 |
| `font.weight` | normal | 常规；标题/关键项 bold |

### 2.5 填充与描边

| 键 | 默认值 | 说明 |
|---|---|---|
| `fill.default` | none | 默认不填充 |
| `fill.semantic.max` | 5 | 语义色上限（一色一义） |
| `stroke.default` | 1pt | 默认描边粗细 |
| `stroke.neutral` | 灰 | 无业务含义的边框用中性灰 |

## 3. 使用方式

```yaml
style_preset:
  base: default                 # 套用本表全部默认值
  overrides:                    # 只写偏离项，其余继承
    gap.zone: 40
    font.container: 13
```

**规则**：

1. **默认套用，无需声明**。不写 `style_preset` 即等于 `base: default`。
2. **覆盖必须显式**，且只写偏离项。整表重写视为未套用预设，校验会报。
3. **`gap.min` 与 `line.width.max` 不可覆盖**——它们是硬底线，覆盖即失败。
4. 复刻场景（`fidelity_intent=reproduction`）可整体偏离，但须在 Deviation Declaration 量化声明。

## 4. 与其他规则的关系

| 关系 | 说明 |
|---|---|
| 与 `visual-layering.md` | 自定义架构图全图只用一个虚实判别维度，也可全实线。宽度只强调；独立的颜色、线宽均不能抵消框/边虚实与图例不符 |
| 与 `routing-space.md` | 预设给 `gap.zone` 基本值；routing-space 按横移需求在其上加宽 |
| 与 `grid-and-size.md` | 预设给叶子默认尺寸；grid-and-size 管同层等宽/等高与槽位 |
| 优先级 | 预设默认 < 本图 `overrides` < 阶段 2 的局部风格决策 |

## 5. 校验

```bash
python3 "${SKILL_HOME}/scripts/check-preset.py" <artifact.drawio> \
  --report <preset-report.json> [--format drawio|mxjson] [--preset <yaml>]
```

退出码：`0` 通过 · `1` 存在越界（间隙过小/线宽超限/字号过小等）· `2` 参数/IO 错误。

检查项：
- **P1 最小间隙**：任意相邻图元间距 ≥ `gap.min`
- **P2 线宽上限**：所有边 `strokeWidth` ≤ `line.width.max`
- **P3 字号下限**：所有标签 `fontSize` ≥ `font.min`
- **P4 尺寸一致**：同容器叶子行高统一（与 grid-and-size 的 G2 呼应）
- **P5 语义色数**：填充色种类 ≤ `fill.semantic.max`
- **P6 边标签无填充**：所有边 `labelBackgroundColor` 必须是 `none`（不得白色实心底）

线线重叠与贴线另由 `scripts/check-edge-overlap.py` 校验（`line.minGap` 默认 1pt）：

```bash
python3 "${SKILL_HOME}/scripts/check-edge-overlap.py" <artifact> \
  --report <overlap-report.json> [--min-gap 1]
```

检测 O1 共线重叠 / O2 平行过近 / O3 交叉（O3 只统计不失败）。

**退出码 `1` = 存在重叠，门禁必须按失败处理。** 历史上曾出现"校验器报 overlapping
但流程照常交付"——校验器有判据、流程没拦住，等于没有门禁。任何 `check-*` 脚本
退出码非 0 即不得进入宿主写入步骤。

### 共线车道拆分（布线之后必做）

A* 布线器按"最省成本"选路，多条边会落到同一条 y（**横段共线**）或同一条 x
（**竖段共线**）上。**横段共线是最常被漏掉的一类**——早期实现只处理竖段、
且限定画布左缘固定 x 范围，实测漏掉 e2t1 与 e41 在 y=852 上重叠 208px。

```bash
python3 "${SKILL_HOME}/scripts/split-collinear-lanes.py" <in.drawio> <out.drawio> \
  --report <lane-report.json> [--min-overlap 40] [--lane-step 16]
```

做法：拆出所有横段/竖段 → 同类同坐标算重叠 → 对每对的后一条沿**垂直方向**
偏移一个小量，只改落在共线坐标上的点，绕开已被占用的车道。可迭代执行至收敛。

**必须配对检查**：偏移会让线穿过容器标题带。脚本内部会试多个候选车道，
优先选"不新引入穿框"的；若全部候选都撞，则放弃该条（记入 `skipped`），
不要把问题从"共线"换成"穿框"。

实测：共线 1134pt → 18pt（8 处 → 1 处），穿框从 2 增至 4 → 修车道后回到 2。

### 共线车道自动拆分（布线器之后）

A* 布线器会把多条跨区长边都贴到"最省成本"的同一条 x 上（通常是画布左缘），
造成完全共线。检测到共线后按车道平移竖段即可消除：

```bash
python3 "${SKILL_HOME}/scripts/split-collinear-lanes.py" <in.drawio> <out.drawio> \
  --report <lane-report.json> [--min-overlap 40] [--lane-min 40 --lane-max 300]
```

只平移**竖段**、不动横段，因此不改变拓扑与穿框关系。`--lane-min/--lane-max` 要落在
分区左侧的真实空白通道内（先查该分区成员的最小 x，把车道限制在它左侧），
否则平移后的车道会落到图元上，反而制造新的穿框。

实测效果：58 条边共线 7621pt → 456pt（-94%），错误 16 → 3。