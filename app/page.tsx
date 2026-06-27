"use client";

import { useState, useMemo } from "react";
import BoxViewer from "@/components/3d/BoxViewer";
import { calculatePrice, PriceTier } from "@/lib/pricing";

const TIERS: PriceTier[] = [
  { minQuantity: 500, discount: 0.1 },  // 10% off
  { minQuantity: 1000, discount: 0.2 }, // 20% off
  { minQuantity: 5000, discount: 0.35 }, // 35% off
];

const BASE_PRICE = 5.50; // 基础单价 $5.50

export default function Home() {
  const [quantity, setQuantity] = useState(500);

  const priceResult = useMemo(() => {
    return calculatePrice(BASE_PRICE, quantity, TIERS);
  }, [quantity]);

  return (
    <main className="min-h-screen bg-industry-black text-white selection:bg-industry-gold selection:text-black font-sans">
      {/* Hero Section */}
      <section className="relative min-h-screen flex flex-col md:flex-row items-center justify-between px-6 md:px-20 overflow-hidden">
        
        {/* 左侧文字区 */}
        <div className="z-10 w-full md:w-1/2 mt-20 md:mt-0">
          <div className="inline-block px-3 py-1 mb-6 border border-industry-gold/30 rounded-full">
            <span className="text-xs uppercase tracking-[0.2em] text-industry-gold font-mono">
              Premium Packaging Solutions
            </span>
          </div>
          
          <h1 className="text-5xl md:text-8xl font-bold leading-tight mb-8">
            LUXURY <br />
            <span className="text-transparent bg-clip-text bg-gold-gradient">
              MAGNETIC
            </span> <br />
            BOXES
          </h1>
          
          <p className="max-w-md text-gray-400 text-lg mb-10 font-light leading-relaxed">
            Elevate your brand with custom-engineered packaging. High-end magnetic closures meeting industrial-grade precision.
          </p>
          
          <div className="flex flex-wrap gap-4">
            <button className="px-8 py-4 bg-industry-gold text-black font-semibold hover:bg-industry-gold-light transition-all">
              START CUSTOMIZING
            </button>
            <button className="px-8 py-4 border border-white/20 hover:border-industry-gold transition-all text-white font-semibold">
              VIEW CATALOG
            </button>
          </div>
        </div>

        {/* 右侧 3D 展示区 */}
        <div className="w-full md:w-1/2 h-[600px] md:h-full relative right-0 top-0 mt-10 md:mt-0">
          <BoxViewer />
        </div>

        {/* 背景装饰 */}
        <div className="absolute inset-0 pointer-events-none opacity-[0.03]"
             style={{ backgroundImage: "radial-gradient(circle, #fff 1px, transparent 1px)", backgroundSize: "40px 40px" }} />
      </section>

      {/* 价格模拟器模块 (Price Simulator) */}
      <section className="py-24 bg-industry-slate px-6 md:px-20 border-y border-white/5 relative">
        <div className="max-w-6xl mx-auto">
          <div className="flex flex-col md:flex-row gap-16 items-center">
            <div className="w-full md:w-1/2">
              <h2 className="text-3xl font-bold mb-4">B2B Tiered Pricing</h2>
              <p className="text-gray-400 mb-12 font-light">Experience our dynamic pricing model. The more you order, the more you save on luxury craftsmanship.</p>
              
              <div className="space-y-8">
                <div>
                  <div className="flex justify-between mb-4 font-mono text-sm">
                    <span className="text-gray-400">ORDER QUANTITY</span>
                    <span className="text-industry-gold font-bold">{quantity} UNITS</span>
                  </div>
                  <input 
                    type="range" 
                    min="100" 
                    max="10000" 
                    step="100"
                    value={quantity}
                    onChange={(e) => setQuantity(parseInt(e.target.value))}
                    className="w-full h-1 bg-white/10 appearance-none rounded-full accent-industry-gold cursor-pointer"
                  />
                </div>

                <div className="grid grid-cols-3 gap-4 font-mono text-xs">
                  {TIERS.map((tier) => (
                    <div key={tier.minQuantity} className={`p-3 border transition-colors ${quantity >= tier.minQuantity ? 'border-industry-gold bg-industry-gold/5' : 'border-white/5 text-gray-500'}`}>
                      <p>{tier.minQuantity}+</p>
                      <p className="text-industry-gold">{(tier.discount * 100)}% OFF</p>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            <div className="w-full md:w-1/2 bg-industry-black p-10 border border-white/5 shadow-2xl relative overflow-hidden group">
              <div className="absolute top-0 right-0 p-4 opacity-10">
                <svg width="120" height="120" viewBox="0 0 100 100"><path d="M10 10h80v80h-80z" fill="none" stroke="currentColor" strokeWidth="0.5"/></svg>
              </div>
              
              <div className="relative z-10">
                <p className="font-mono text-xs text-gray-500 uppercase tracking-widest mb-2">Estimated Unit Price</p>
                <div className="flex items-baseline gap-2 mb-8">
                  <span className="text-5xl font-bold text-industry-gold">${priceResult.unitPrice}</span>
                  <span className="text-gray-500 line-through text-lg">${BASE_PRICE.toFixed(2)}</span>
                </div>

                <div className="space-y-4 pt-6 border-t border-white/5 font-mono mb-10">
                  <div className="flex justify-between">
                    <span className="text-gray-500">Discount Applied:</span>
                    <span className="text-industry-gold">{priceResult.discountApplied}</span>
                  </div>
                  <div className="flex justify-between text-xl pt-2">
                    <span className="text-white">Total Estimate:</span>
                    <span className="text-white font-bold">${priceResult.totalPrice.toLocaleString()}</span>
                  </div>
                </div>

                <InquiryForm quantity={quantity} unitPrice={priceResult.unitPrice} />
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Feature Grid */}
      <section className="py-24 bg-industry-black px-6 md:px-20">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-12">
          {[
            { title: "MOQ 500+", desc: "Competitive wholesale pricing for luxury startups." },
            { title: "Global Delivery", desc: "Reliable shipping to North America, Europe & Middle East." },
            { title: "Fast Prototyping", desc: "Digital 3D mockup to physical sample in 7 days." }
          ].map((item, i) => (
            <div key={i} className="group p-8 border border-white/5 hover:border-industry-gold/20 transition-all">
              <div className="w-12 h-[1px] bg-industry-gold mb-6 group-hover:w-20 transition-all" />
              <h3 className="text-xl font-bold mb-4 text-industry-gold uppercase tracking-wider">{item.title}</h3>
              <p className="text-gray-400 font-light leading-relaxed">{item.desc}</p>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}
     <p className="text-gray-400 font-light leading-relaxed">{item.desc}</p>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}
