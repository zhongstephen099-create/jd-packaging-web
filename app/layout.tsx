import type { Metadata } from "next";
import { Inter, Space_Mono } from "next/font/google";
import "./globals.css";
import Navbar from "@/components/common/Navbar";
import WhatsAppButton from "@/components/common/WhatsAppButton";

const inter = Inter({ subsets: ["latin"], variable: "--font-inter" });
const spaceMono = Space_Mono({ 
  subsets: ["latin"], 
  weight: ["400", "700"],
  variable: "--font-space-mono" 
});

export const metadata: Metadata = {
  title: "JD PACKAGING | Luxury Industrial & Sustainable Rigid Box Manufacturer",
  description: "Factory-direct premium magnetic rigid boxes & sustainable packaging solutions. 20+ years of excellence, FSC-certified, and low MOQ. Precision engineering for global high-end brands.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className="scroll-smooth">
      <body className={`${inter.variable} ${spaceMono.variable} antialiased bg-industry-black text-white`}>
        <Navbar />
        {children}
        <WhatsAppButton />
      </body>
    </html>
  );
}
