import { Canvas, useFrame } from "@react-three/fiber";
import { ContactShadows, Environment, Float, Lightformer, RoundedBox, useTexture } from "@react-three/drei";
import { useRef } from "react";
import * as THREE from "three";

// A phone: rounded body, thin bezel, product page as the screen.
function Phone({ src, position, rotation, scale = 1, body = "#1d1718" }) {
  const tex = useTexture(src);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  const W = 1.0, H = 2.06;
  return (
    <group position={position} rotation={rotation} scale={scale}>
      <RoundedBox args={[W + 0.09, H + 0.09, 0.11]} radius={0.12} smoothness={6}>
        <meshPhysicalMaterial color={body} metalness={0.55} roughness={0.28} clearcoat={1} clearcoatRoughness={0.15} />
      </RoundedBox>
      <mesh position={[0, 0, 0.0565]}>
        <planeGeometry args={[W, H]} />
        <meshBasicMaterial map={tex} toneMapped={false} />
      </mesh>
      {/* dynamic island */}
      <mesh position={[0, H / 2 - 0.08, 0.058]} rotation={[0, 0, Math.PI / 2]}>
        <capsuleGeometry args={[0.028, 0.13, 6, 12]} />
        <meshBasicMaterial color="#0c0a0a" />
      </mesh>
    </group>
  );
}

// A printable sheet floating behind the phones.
function Sheet({ src, position, rotation, w = 1.5 }) {
  const tex = useTexture(src);
  tex.colorSpace = THREE.SRGBColorSpace;
  return (
    <mesh position={position} rotation={rotation} castShadow>
      <boxGeometry args={[w, w * 1.294, 0.012]} />
      <meshStandardMaterial attach="material-0" color="#f4ece7" />
      <meshStandardMaterial attach="material-1" color="#f4ece7" />
      <meshStandardMaterial attach="material-2" color="#f4ece7" />
      <meshStandardMaterial attach="material-3" color="#f4ece7" />
      <meshBasicMaterial attach="material-4" map={tex} toneMapped={false} />
      <meshStandardMaterial attach="material-5" color="#efe4de" />
    </mesh>
  );
}

function Rig({ children }) {
  const g = useRef();
  useFrame((state) => {
    const { x, y } = state.pointer;
    g.current.rotation.y = THREE.MathUtils.lerp(g.current.rotation.y, x * 0.28, 0.05);
    g.current.rotation.x = THREE.MathUtils.lerp(g.current.rotation.x, -y * 0.12, 0.05);
  });
  return <group ref={g}>{children}</group>;
}

export default function Scene({ onReady }) {
  return (
    <Canvas
      dpr={[1, 2]}
      camera={{ position: [0, 0, 7], fov: 32 }}
      gl={{ antialias: true, alpha: true, preserveDrawingBuffer: true }}
      onCreated={() => onReady && onReady()}
    >
      <ambientLight intensity={0.6} />
      <directionalLight position={[3, 5, 4]} intensity={1.4} />
      <Rig>
        <Float speed={1.4} rotationIntensity={0.25} floatIntensity={0.5}>
          <Sheet src="./img/tracker.jpg" position={[-1.15, 0.4, -1.1]} rotation={[0.05, 0.45, -0.12]} w={1.45} />
        </Float>
        <Float speed={1.2} rotationIntensity={0.2} floatIntensity={0.4}>
          <Phone src="./img/wall.jpg" position={[1.05, -0.08, -0.6]} rotation={[0.04, -0.5, 0.06]} scale={0.88} />
        </Float>
        <Float speed={1.6} rotationIntensity={0.18} floatIntensity={0.6}>
          <Phone src="./img/screen.jpg" position={[0, 0, 0.2]} rotation={[0.02, -0.12, 0]} scale={1.05} body="#2b1d1f" />
        </Float>
      </Rig>
      <ContactShadows position={[0, -1.55, 0]} opacity={0.32} scale={8} blur={2.6} far={3} color="#5b2f35" />
      <Environment resolution={256}>
        <Lightformer form="rect" intensity={3} color="#ffe9ea" position={[0, 3, 3]} scale={[6, 2, 1]} />
        <Lightformer form="rect" intensity={2} color="#ffffff" position={[-4, 0, 2]} rotation-y={Math.PI / 2} scale={[4, 3, 1]} />
        <Lightformer form="ring" intensity={1.5} color="#f2b8c0" position={[4, 1, 1]} scale={2} />
      </Environment>
    </Canvas>
  );
}
