export default function SustainabilityPage() {
  return (
    <main className="bg-industry-black text-white min-h-screen pt-32">
      {/* Hero Section */}
      <section className="px-6 md:px-20 py-20 max-w-7xl mx-auto text-center">
        <h1 className="text-xs font-mono text-industry-gold uppercase tracking-[0.5em] mb-10">Circular Economy 2026</h1>
        <h2 className="text-5xl md:text-8xl font-bold uppercase tracking-tighter mb-12">
          RESPONSIBLE <br />
          <span className="text-transparent bg-clip-text bg-gold-gradient">CRAFTSMANSHIP</span>
        </h2>
        <p className="max-w-3xl mx-auto text-gray-400 text-lg font-light leading-relaxed">
          Sustainability is no longer an option—it is the foundation of modern luxury. At JD PACKAGING, we are redefining the lifecycle of premium magnetic boxes through 2026's most advanced circular design principles.
        </p>
      </section>

      {/* Three Pillars */}
      <section className="px-6 md:px-20 py-32 max-w-7xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {[
            { 
              title: "Material Innovation", 
              tag: "E-100",
              desc: "Switching to 100% post-consumer recycled (PCR) paper and biodegradable glues without compromising structural integrity." 
            },
            { 
              title: "Data Transparency", 
              tag: "LCA",
              desc: "Full Life Cycle Assessment for every box model. We provide real-time carbon footprint data for your annual ESG reporting." 
            },
            { 
              title: "Circular Design", 
              tag: "RE-USE",
              desc: "Engineering magnetic boxes intended for a second life. We design for modularity, allowing easy removal of magnets for recycling." 
            }
          ].map((pillar, i) => (
            <div key={i} className="bg-industry-slate p-12 border border-white/5 hover:border-industry-gold/40 transition-all group">
              <span className="text-[10px] font-mono text-industry-gold border border-industry-gold/30 px-2 py-1 mb-10 inline-block">{pillar.tag}</span>
              <h3 className="text-2xl font-bold mb-6 uppercase tracking-wide group-hover:text-industry-gold transition-colors">{pillar.title}</h3>
              <p className="text-gray-500 font-light leading-relaxed">{pillar.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Certifications */}
      <section className="py-32 px-6 md:px-20 border-t border-white/5 bg-industry-black">
        <div className="max-w-7xl mx-auto flex flex-col md:flex-row items-center justify-between gap-20">
          <div className="md:w-1/3">
            <h3 className="text-3xl font-bold uppercase mb-6">Certified <br />Excellence</h3>
            <p className="text-gray-500 font-light">Global compliance isn't just a checkbox—it's our promise of ethical production.</p>
          </div>
          <div className="md:w-2/3 grid grid-cols-2 md:grid-cols-4 gap-12 items-center opacity-40 grayscale hover:grayscale-0 transition-all">
             <div className="text-center font-bold tracking-widest text-xl">FSC</div>
             <div className="text-center font-bold tracking-widest text-xl">RoHS</div>
             <div className="text-center font-bold tracking-widest text-xl">REACH</div>
             <div className="text-center font-bold tracking-widest text-xl">ISO14001</div>
          </div>
        </div>
      </section>
    </main>
  );
}
