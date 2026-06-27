"use client";

import { Canvas } from "@react-three/fiber";
import { OrbitControls, Stage, MeshReflectorMaterial, PerspectiveCamera, Environment } from "@react-three/drei";
import { Suspense, useRef, useState, useEffect } from "react";
import * as THREE from "three";
import gsap from "gsap";

// 磁吸盒子内部组件
function MagneticBox({ isOpen }: { isOpen: boolean }) {
  const lidRef = useRef<THREE.Group>(null);
  
  useEffect(() => {
    if (!lidRef.current) return;

    if (isOpen) {
      // 开启：优雅平滑
      gsap.to(lidRef.current.rotation, {
        x: -Math.PI * 0.65, // 开启角度
        duration: 1.2,
        ease: "power3.out",
      });
    } else {
      // 闭合：模拟磁吸加速感
      const tl = gsap.timeline();
      tl.to(lidRef.current.rotation, {
        x: -0.2, // 先慢速落到临界点
        duration: 0.8,
        ease: "power1.in",
      })
      .to(lidRef.current.rotation, {
        x: 0, // 触发“吸附”，极速闭合
        duration: 0.15,
        ease: "power4.in",
      });
    }
  }, [isOpen]);

  return (
    <group position={[0, 0, 0]}>
      {/* 底座 (Base) */}
      <mesh position={[0, -0.15, 0]} castShadow receiveShadow>
        <boxGeometry args={[1, 0.3, 0.7]} />
        <meshStandardMaterial color="#1A1A1A" roughness={0.3} metalness={0.8} />
      </mesh>

      {/* 盖片 (Lid) - 容器 group 用于设置铰链轴点 */}
      <group ref={lidRef} position={[0, 0, -0.35]}> 
        {/* 将网格向 Z 轴正方向偏移一半深度，使旋转中心位于后边缘 */}
        <mesh position={[0, 0.05, 0.35]} castShadow>
          <boxGeometry args={[1, 0.1, 0.7]} />
          <meshStandardMaterial color="#1A1A1A" roughness={0.2} metalness={0.9} />
          
          {/* 内部丝绒衬里材质 (可选细节) */}
          <mesh position={[0, -0.051, 0]} rotation={[Math.PI / 2, 0, 0]}>
            <planeGeometry args={[0.95, 0.65]} />
            <meshStandardMaterial color="#050505" roughness={1} />
          </mesh>
        </mesh>
      </group>
    </group>
  );
}

export default function BoxViewer() {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className="w-full h-[500px] bg-industry-black relative group overflow-hidden">
      {/* 交互按钮层 */}
      <div className="absolute bottom-10 left-1/2 -translate-x-1/2 z-20 flex gap-4">
        <button 
          onClick={() => setIsOpen(!isOpen)}
          className="px-6 py-2 bg-industry-gold text-black text-xs font-bold uppercase tracking-widest hover:scale-105 transition-transform"
        >
          {isOpen ? "Close Box" : "Open Box"}
        </button>
      </div>

      <Canvas shadows dpr={[1, 2]} gl={{ antialias: true }}>
        <Suspense fallback={null}>
          <PerspectiveCamera makeDefault position={[2, 2, 4]} fov={35} />
          <Environment preset="city" />
          
          <ambientLight intensity={0.2} />
          <spotLight position={[5, 10, 5]} angle={0.15} penumbra={1} intensity={2} castShadow />

          <group position={[0, -0.5, 0]}>
            <MagneticBox isOpen={isOpen} />
            
            {/* 地面反射 */}
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.3, 0]} receiveShadow>
              <planeGeometry args={[20, 20]} />
              <MeshReflectorMaterial
                blur={[300, 100]}
                resolution={1024}
                mixBlur={1}
                mixStrength={60}
                roughness={1}
                depthScale={1.2}
                minDepthThreshold={0.4}
                maxDepthThreshold={1.4}
                color="#101010"
                metalness={0.5}
                mirror={0}
              />
            </mesh>
          </group>

          <OrbitControls 
            enablePan={false} 
            enableZoom={false} 
            minPolarAngle={Math.PI / 4} 
            maxPolarAngle={Math.PI / 1.5} 
          />
        </Suspense>
      </Canvas>
    </div>
  );
}
