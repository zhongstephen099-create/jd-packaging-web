"use client";

import { useState, useRef } from "react";

interface InquiryFormProps {
  quantity: number;
  unitPrice: number;
}

export default function InquiryForm({ quantity, unitPrice }: InquiryFormProps) {
  const [status, setStatus] = useState<"idle" | "submitting" | "success">("idle");
  const [fileName, setFileName] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      if (file.size > 50 * 1024 * 1024) {
        alert("File size exceeds 50MB limit.");
        if (fileInputRef.current) fileInputRef.current.value = "";
        return;
      }
      setFileName(file.name);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setStatus("submitting");

    // 模拟 API 提交延迟
    await new Promise((resolve) => setTimeout(resolve, 2000));
    
    setStatus("success");
  };

  if (status === "success") {
    return (
      <div className="bg-industry-black p-10 border border-industry-gold/50 text-center animate-in fade-in zoom-in duration-500">
        <div className="w-20 h-20 border-2 border-industry-gold rounded-full flex items-center justify-center mx-auto mb-6">
          <svg className="w-10 h-10 text-industry-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M5 13l4 4L19 7" />
          </svg>
        </div>
        <h3 className="text-2xl font-bold text-white mb-2 uppercase tracking-widest">Inquiry Received</h3>
        <p className="text-gray-400 font-light mb-8">Our luxury packaging consultants will contact you within 24 hours.</p>
        <button 
          onClick={() => setStatus("idle")}
          className="text-industry-gold hover:text-white transition-colors text-sm underline tracking-widest"
        >
          SUBMIT ANOTHER REQUEST
        </button>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div>
          <label className="block text-xs font-mono text-gray-500 mb-2 uppercase">Full Name</label>
          <input required type="text" className="w-full bg-white/5 border border-white/10 p-4 text-white focus:border-industry-gold outline-none transition-all" />
        </div>
        <div>
          <label className="block text-xs font-mono text-gray-500 mb-2 uppercase">Work Email</label>
          <input required type="email" className="w-full bg-white/5 border border-white/10 p-4 text-white focus:border-industry-gold outline-none transition-all" />
        </div>
      </div>

      <div>
        <label className="block text-xs font-mono text-gray-500 mb-2 uppercase">Company Name</label>
        <input required type="text" className="w-full bg-white/5 border border-white/10 p-4 text-white focus:border-industry-gold outline-none transition-all" />
      </div>

      <div>
        <label className="block text-xs font-mono text-gray-500 mb-2 uppercase">Upload Artwork (PDF, AI, PNG, JPG - Max 50MB)</label>
        <div 
          onClick={() => fileInputRef.current?.click()}
          className="w-full border-2 border-dashed border-white/10 p-8 text-center cursor-pointer hover:border-industry-gold/50 transition-all bg-white/5"
        >
          {fileName ? (
            <p className="text-industry-gold font-mono text-sm">{fileName}</p>
          ) : (
            <p className="text-gray-500 text-sm">Drag & drop or <span className="text-industry-gold">browse</span> your files</p>
          )}
          <input 
            type="file" 
            ref={fileInputRef} 
            onChange={handleFileChange} 
            accept=".pdf,.ai,.png,.jpg,.jpeg" 
            className="hidden" 
          />
        </div>
      </div>

      <div className="bg-industry-gold/5 border border-industry-gold/20 p-4 mb-6">
        <p className="text-[10px] font-mono text-industry-gold uppercase tracking-tighter mb-1">Custom Quote Summary</p>
        <p className="text-sm text-gray-300">
          Qty: <span className="text-white font-bold">{quantity} units</span> @ 
          <span className="text-white font-bold ml-1">${unitPrice}/unit</span>
        </p>
      </div>

      <button 
        disabled={status === "submitting"}
        className="w-full py-5 bg-industry-gold text-black font-bold uppercase tracking-widest hover:bg-industry-gold-light transition-all disabled:opacity-50"
      >
        {status === "submitting" ? "Processing..." : "Submit Formal Inquiry"}
      </button>
    </form>
  );
}
