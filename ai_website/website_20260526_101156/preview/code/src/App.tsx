
import React from 'react';
import { motion } from 'framer-motion';
import { ArrowRight, Award, Factory, ShieldCheck, Zap } from 'lucide-react';

const App: React.FC = () => {
  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: {
        staggerChildren: 0.2,
        delayChildren: 0.3,
      },
    },
  };

  const itemVariants = {
    hidden: { opacity: 0, y: 20 },
    visible: { opacity: 1, y: 0, transition: { duration: 0.8, ease: [0.16, 1, 0.3, 1] } },
  };

  return (
    <div className="min-h-screen bg-white selection:bg-gold selection:text-white">
      {/* Hero Section - Style Preview */}
      <section className="relative min-h-screen flex flex-col lg:flex-row items-stretch overflow-hidden">
        
        {/* Left Content Area */}
        <div className="flex-1 flex flex-col justify-center px-6 py-20 lg:px-16 xl:px-24 z-10 bg-white">
          <motion.div
            variants={containerVariants}
            initial="hidden"
            animate="visible"
            className="max-w-2xl"
          >
            <motion.div variants={itemVariants} className="flex items-center gap-3 mb-8">
              <span className="h-[1px] w-12 bg-gold" />
              <span className="text-gold font-medium tracking-[0.2em] text-xs uppercase">
                Premium Custom Packaging
              </span>
            </motion.div>

            <motion.h1 
              variants={itemVariants}
              className="font-serif text-5xl md:text-7xl lg:text-8xl leading-[1.1] mb-8 text-foreground"
            >
              The Art of <br />
              <span className="italic text-gold-dark">First Impressions</span>
            </motion.h1>

            <motion.p 
              variants={itemVariants}
              className="text-lg text-gray-600 mb-10 leading-relaxed max-w-lg"
            >
              JD Packaging crafts bespoke luxury paper boxes for global brands. 
              From perfume to high-end cosmetics, we transform your vision into 
              tangible excellence with factory-direct precision.
            </motion.p>

            <motion.div variants={itemVariants} className="flex flex-wrap gap-4 mb-12">
              <a 
                href="https://alibaba.com" 
                className="group relative px-8 py-4 bg-foreground text-white overflow-hidden transition-all duration-300"
              >
                <span className="relative z-10 flex items-center gap-2 font-medium tracking-wide">
                  Start Your Project <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
                </span>
                <div className="absolute inset-0 bg-gold translate-y-full group-hover:translate-y-0 transition-transform duration-500 ease-in-out" />
              </a>
              <a 
                href="https://alibaba.com" 
                className="px-8 py-4 border border-border hover:border-gold transition-colors duration-300 font-medium tracking-wide"
              >
                View Catalog
              </a>
            </motion.div>

            {/* Trust Badges */}
            <motion.div 
              variants={itemVariants}
              className="grid grid-cols-2 sm:grid-cols-4 gap-6 pt-10 border-t border-gray-100"
            >
              <div className="flex flex-col gap-1">
                <span className="text-gold font-semibold text-xl">200+</span>
                <span className="text-xs text-gray-500 uppercase tracking-wider">Minimum Order</span>
              </div>
              <div className="flex flex-col gap-1">
                <span className="text-gold font-semibold text-xl">OEM/ODM</span>
                <span className="text-xs text-gray-500 uppercase tracking-wider">Custom Service</span>
              </div>
              <div className="flex flex-col gap-1">
                <span className="text-gold font-semibold text-xl">7 Days</span>
                <span className="text-xs text-gray-500 uppercase tracking-wider">Sample Time</span>
              </div>
              <div className="flex flex-col gap-1">
                <span className="text-gold font-semibold text-xl">Global</span>
                <span className="text-xs text-gray-500 uppercase tracking-wider">Shipping</span>
              </div>
            </motion.div>
          </motion.div>
        </div>

        {/* Right Visual Area */}
        <div className="flex-1 relative min-h-[500px] lg:min-h-screen bg-gray-50">
          <motion.div 
            initial={{ opacity: 0, scale: 1.05 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 1.5, ease: "easeOut" }}
            className="absolute inset-0"
          >
            <img 
              src="https://skill.accio.com/web-app/d0b43d99608040eb_processed_images_e907a657-226b-4837-86af-7eb0faba4615_2c2b7cc4f9484399.jpg" 
              alt="Luxury Packaging Box" 
              className="w-full h-full object-cover"
            />
            {/* Overlay for depth */}
            <div className="absolute inset-0 bg-gradient-to-r from-white/20 to-transparent lg:from-white/40" />
          </motion.div>

          {/* Floating Detail Card (Integrated in flow via relative positioning in a container) */}
          <div className="absolute bottom-12 left-12 right-12 lg:right-auto lg:w-80">
            <motion.div 
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 1, duration: 0.8 }}
              className="bg-white/90 backdrop-blur-md p-6 border-l-4 border-gold shadow-2xl"
            >
              <div className="flex items-center gap-3 mb-3">
                <div className="p-2 bg-gold/10 rounded-full">
                  <Award className="w-5 h-5 text-gold" />
                </div>
                <h3 className="font-semibold text-foreground">Premium Finish</h3>
              </div>
              <p className="text-sm text-gray-600 leading-relaxed">
                Specializing in Foil Stamping, Embossing, and UV Printing for that unmistakable luxury feel.
              </p>
            </motion.div>
          </div>
        </div>

        {/* Decorative Background Element */}
        <div className="absolute top-0 right-0 w-1/3 h-full bg-gold/5 -skew-x-12 translate-x-1/2 pointer-events-none" />
      </section>

      {/* Quick Feature Bar (Still part of the Hero experience) */}
      <div className="bg-foreground py-8 px-6 lg:px-16">
        <div className="max-w-7xl mx-auto flex flex-wrap justify-between items-center gap-8">
          <div className="flex items-center gap-4 text-white/80">
            <Factory className="w-6 h-6 text-gold" />
            <span className="text-sm font-medium tracking-wide">Factory Direct Manufacturing</span>
          </div>
          <div className="flex items-center gap-4 text-white/80">
            <ShieldCheck className="w-6 h-6 text-gold" />
            <span className="text-sm font-medium tracking-wide">100% Quality Inspection</span>
          </div>
          <div className="flex items-center gap-4 text-white/80">
            <Zap className="w-6 h-6 text-gold" />
            <span className="text-sm font-medium tracking-wide">Fast Communication Response</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default App;
  