export default function AboutPage() {
  return (
    <main className="bg-industry-black text-white min-h-screen pt-32">
      {/* Hero Section */}
      <section className="px-6 md:px-20 py-20 max-w-7xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-20 items-center">
          <div>
            <div className="w-12 h-1 bg-industry-gold mb-8" />
            <h1 className="text-5xl md:text-7xl font-bold leading-tight mb-10 uppercase tracking-tighter">
              BEYOND THE <br />
              <span className="text-industry-gold">SURFACE</span>
            </h1>
            <p className="text-gray-400 text-lg leading-relaxed font-light mb-8">
              Founded on the principles of industrial precision and luxury aesthetics, JD PACKAGING has evolved from a boutique workshop to a global leader in high-end magnetic box manufacturing.
            </p>
            <p className="text-gray-400 text-lg leading-relaxed font-light">
              We don't just create boxes; we engineer first impressions. Every millimetre is calculated, every fold is precise, and every magnetic closure is tested for that perfect "snap."
            </p>
          </div>
          <div className="relative aspect-square bg-white/5 border border-white/10 flex items-center justify-center overflow-hidden">
             {/* Factory Image Placeholder */}
             <div className="absolute inset-0 bg-gradient-to-br from-industry-gold/10 to-transparent opacity-30" />
             <span className="text-xs uppercase tracking-[0.5em] text-gray-500">Factory Interior View</span>
          </div>
        </div>
      </section>

      {/* Core Competencies */}
      <section className="bg-industry-slate py-32 px-6 md:px-20 border-y border-white/5">
        <div className="max-w-7xl mx-auto">
          <div className="mb-20 text-center">
            <h2 className="text-xs font-mono text-industry-gold uppercase tracking-[0.4em] mb-4">Core Competencies</h2>
            <h3 className="text-3xl md:text-4xl font-bold uppercase tracking-tight">The JD PACKAGING Standard</h3>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-16">
            {[
              { 
                title: "In-House Manufacturing", 
                desc: "100% control over the production chain. From paper pulping to final QC, everything happens under our industrial roof." 
              },
              { 
                title: "Precision Engineering", 
                desc: "Using advanced CNC cutting and automated magnetic assembly to ensure a tolerance level of less than 0.2mm." 
              },
              { 
                title: "Global Partnership", 
                desc: "Supporting Fortune 500 brands across North America, Europe, and the Middle East with high-volume, high-quality output." 
              }
            ].map((item, i) => (
              <div key={i} className="group relative pt-12 border-t border-white/10 hover:border-industry-gold transition-colors">
                <span className="absolute top-0 left-0 text-[60px] font-bold text-white/[0.03] -translate-y-1/2 group-hover:text-industry-gold/10 transition-colors">0{i+1}</span>
                <h4 className="text-xl font-bold mb-6 text-white uppercase tracking-wider">{item.title}</h4>
                <p className="text-gray-500 leading-relaxed font-light group-hover:text-gray-300 transition-colors">{item.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Industrial Quote */}
      <section className="py-40 text-center px-6">
        <p className="text-2xl md:text-4xl font-light italic max-w-4xl mx-auto leading-snug">
          "In a world of mass production, <span className="text-industry-gold">precision</span> is the only form of luxury that truly matters."
        </p>
      </section>
    </main>
  );
}
