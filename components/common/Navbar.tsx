"use client";

import { useState, useEffect } from "react";
import Link from "next/link";

export default function Navbar() {
  const [isOpen, setIsOpen] = useState(false);
  const [isScrolled, setIsScrolled] = useState(false);

  useEffect(() => {
    const handleScroll = () => setIsScrolled(window.scrollY > 20);
    window.addEventListener("scroll", handleScroll);
    return () => window.removeEventListener("scroll", handleScroll);
  }, []);

  const navLinks = [
    { name: "Home", href: "/" },
    { name: "Products", href: "/#products" },
    { name: "About Us", href: "/about" },
    { name: "Sustainability", href: "/sustainability" },
  ];

  return (
    <nav className={`fixed top-0 w-full z-[100] transition-all duration-300 ${
      isScrolled ? "bg-industry-black/90 backdrop-blur-md py-4 border-b border-white/10" : "bg-transparent py-8"
    }`}>
      <div className="max-w-7xl mx-auto px-6 md:px-12 flex items-center justify-between">
        {/* Logo */}
        <Link href="/" className="group">
          <span className="text-xl font-bold tracking-[0.3em] uppercase">
            JD <span className="text-industry-gold group-hover:text-industry-gold-light transition-colors">PACKAGING</span>
          </span>
        </Link>

        {/* Desktop Links */}
        <div className="hidden md:flex items-center space-x-12">
          {navLinks.map((link) => (
            <Link 
              key={link.name} 
              href={link.href}
              className="text-[11px] uppercase tracking-[0.2em] text-gray-400 hover:text-industry-gold transition-colors"
            >
              {link.name}
            </Link>
          ))}
          <Link 
            href="/#quote"
            className="px-6 py-3 bg-industry-gold text-black text-[10px] font-bold uppercase tracking-widest hover:bg-white transition-colors"
          >
            Request a Quote
          </Link>
        </div>

        {/* Mobile Toggle */}
        <button className="md:hidden text-white" onClick={() => setIsOpen(!isOpen)}>
          <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="1.5" d={isOpen ? "M6 18L18 6M6 6l12 12" : "M4 8h16M4 16h16"} />
          </svg>
        </button>
      </div>

      {/* Mobile Menu */}
      {isOpen && (
        <div className="md:hidden absolute top-full left-0 w-full bg-industry-black border-t border-white/10 py-8 px-6 space-y-6 animate-in slide-in-from-top duration-300">
          {navLinks.map((link) => (
            <Link 
              key={link.name} 
              href={link.href}
              onClick={() => setIsOpen(false)}
              className="block text-sm uppercase tracking-widest text-gray-300"
            >
              {link.name}
            </Link>
          ))}
          <Link 
            href="/#quote"
            onClick={() => setIsOpen(false)}
            className="block py-4 bg-industry-gold text-black text-center text-xs font-bold uppercase tracking-widest"
          >
            Request a Quote
          </Link>
        </div>
      )}
    </nav>
  );
}
