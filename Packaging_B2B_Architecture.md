# 包装盒 B2B 独立站技术架构方案白皮书

## 1. 业务背景与定位
本方案针对**高端礼品包装盒定制**业务，采用“奢华工业风 (Luxury Industrial)”视觉设计，通过纯代码自建站（Headless）实现极致性能与深度定制能力。核心技术目标是结合 3D 实时交互与 B2B 阶梯报价系统，提升询盘转化率。

---

## 2. 前端架构：性能与 SEO 的平衡
**推荐框架：Next.js + Tailwind CSS**

### 深度理由：
*   **极致 SEO (SSR/ISR)**：包装盒业务极度依赖搜索流量。Next.js 的服务器端渲染 (SSR) 和增量静态再生 (ISR) 能确保 3D 产品详情页的元数据、结构化数据 (JSON-LD) 实时被 Google 抓取。
*   **图像与性能优化**：`next/image` 自动处理 WebP/AVIF 转换，确保奢华高清图加载迅速且不卡顿。
*   **奢华工业风实现**：利用 Tailwind CSS 定制化主题，通过配置 `Slate-950`（工业深色基调）、`Amber-400`（金属金质感）及高对比度的 `Mono` 字体，实现沉浸式视觉。

---

## 3. 3D 交互引擎：深度视觉体验
**推荐方案：React Three Fiber (R3F) + Drei**

### 实现路径：
*   **模型加载**：使用 `useGLTF` 加载 Blender 处理过的 `.glb` 模型。采用 PBR（基于物理的渲染）确保材质质感。
*   **展开与折叠动画**：
    *   在 Blender 中设置好 **骨骼动画 (Bones)** 或 **形态键 (Shape Keys)**。
    *   在 R3F 中通过 `GSAP` 或 `React Spring` 绑定滚动条或点击事件，控制 `animationAction.time` 实现平滑的开启/折叠效果。
*   **实时材质预览**：
    *   利用 `MeshPhysicalMaterial` 模拟特种纸张、UV 局部光、烫金等效果。
    *   动态更新 `texture` 或 `color` 属性，让客户实时看到不同工艺下的成品效果。

---

## 4. 后端与数据库：稳定与灵活
**推荐选型：Node.js (Fastify) + PostgreSQL**

### 阶梯报价计算逻辑：
在后端实现一个 `PricingEngine` 服务。
1.  **数据获取**：根据产品 ID 获取所有 `PriceTiers`。
2.  **区间匹配**：
    ```typescript
    const currentTier = tiers
      .sort((a, b) => b.min_quantity - a.min_quantity)
      .find(tier => quantity >= tier.min_quantity);
    const unitPrice = currentTier ? currentTier.price : basePrice;
    ```
3.  **动态计算**：结合材质溢价、物流估算，实时返回总额给前端展示。

### 核心数据表设计 (Schema)：

#### 产品表 (products)
| 字段名 | 类型 | 说明 |
| :--- | :--- | :--- |
| id | UUID | 主键 |
| name | String | 产品名称 |
| slug | String | SEO 友好路径 |
| base_specs | JSONB | 基础规格 (长/宽/高/材质) |
| category | String | 分类 (礼盒/折叠盒/圆筒盒) |

#### 询盘表 (inquiries)
| 字段名 | 类型 | 说明 |
| :--- | :--- | :--- |
| id | UUID | 主键 |
| user_info | JSONB | 客户联系方式 (姓名/公司/邮箱) |
| product_id | UUID | 外键关联产品 |
| custom_specs | JSONB | 客户定制参数 (尺寸/工艺/数量) |
| artwork_url | String | 客户上传的 Logo/设计稿链接 |
| status | Enum | 状态 (待处理/已报价/已关闭) |

---

## 5. 部署方案：全球化与高可用
*   **前端部署 (Vercel)**：首选。其全球 Edge Network 确保海外（美欧）客户访问 3D 模型极速。
*   **后端部署 (AWS ECS/Fargate)**：确保 API 服务的弹性伸缩，配合 RDS (PostgreSQL) 处理高并发询盘。
*   **静态资源 (AWS S3 + CloudFront)**：3D 模型文件（通常较大）存放在 S3，通过 CDN 分发并开启 Gzip/Brotli 压缩。

---

## 6. 验证与闭环
该方案通过 **Next.js** 保证了外贸最核心的 SEO 能力，通过 **R3F** 解决了 3D 视觉溢价问题，并利用 **PostgreSQL** 的关系型能力支撑复杂的阶梯报价与定制询盘流转，形成完整的 B2B 闭环技术链路。
