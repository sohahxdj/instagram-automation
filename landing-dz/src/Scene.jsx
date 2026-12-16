import { useRef, useMemo } from "react";
import { Canvas, useFrame, useThree } from "@react-three/fiber";
import { useTexture, RoundedBox, ContactShadows, Environment, Lightformer, Float } from "@react-three/drei";
import * as THREE from "three";

function pagesTexture() {
  const c = document.createElement("canvas");
  c.width = 64; c.height = 512;
  const g = c.getContext("2d");
  g.fillStyle = "#f4efe6"; g.fillRect(0, 0, 64, 512);
  for (let x = 0; x < 64; x += 2) { g.fillStyle = x % 4 ? "#e8e1d4" : "#fbf8f2"; g.fillRect(x, 0, 1, 512); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

function Book({ scroll }) {
  const ref = useRef();
  const [cover, spine] = useTexture(["cover.jpg", "spine.jpg"]);
  cover.colorSpace = spine.colorSpace = THREE.SRGBColorSpace;
  cover.anisotropy = 8;
  const mats = useMemo(() => {
    const pages = pagesTexture();
    const pageMat = new THREE.MeshStandardMaterial({ map: pages, roughness: 0.9 });
    return [
      pageMat,                                                                        // +x pages
      new THREE.MeshStandardMaterial({ map: spine, roughness: 0.45 }),               // -x spine
      new THREE.MeshStandardMaterial({ color: "#f4efe6", roughness: 0.9 }),         // top
      new THREE.MeshStandardMaterial({ color: "#f4efe6", roughness: 0.9 }),         // bottom
      new THREE.MeshStandardMaterial({ map: cover, roughness: 0.35, metalness: 0.05 }), // front
      new THREE.MeshStandardMaterial({ color: "#B0101A", roughness: 0.5 }),         // back
    ];
  }, [cover, spine]);

  useFrame((s) => {
    const p = scroll.current;
    const mx = s.pointer.x * 0.12, my = s.pointer.y * 0.08;
    ref.current.rotation.y = THREE.MathUtils.lerp(ref.current.rotation.y, 0.42 - p * 0.9 + mx, 0.08);
    ref.current.rotation.x = THREE.MathUtils.lerp(ref.current.rotation.x, -0.04 - my, 0.08);
    ref.current.position.x = THREE.MathUtils.lerp(ref.current.position.x, -0.42 - p * 0.25, 0.08);
  });

  return (
    <mesh ref={ref} material={mats} castShadow position={[-0.42, 0.05, 0]}>
      <boxGeometry args={[1.0, 1.5, 0.16]} />
    </mesh>
  );
}

function Phone({ scroll }) {
  const ref = useRef();
  const app = useTexture("app.png");
  app.colorSpace = THREE.SRGBColorSpace; app.anisotropy = 8;
  const H = 1.32, W = H * (1262 / 2624);
  useFrame((s) => {
    const p = scroll.current;
    ref.current.rotation.y = THREE.MathUtils.lerp(ref.current.rotation.y, -0.32 + p * 0.6 + s.pointer.x * 0.15, 0.08);
    ref.current.position.x = THREE.MathUtils.lerp(ref.current.position.x, 0.55 + p * 0.2, 0.08);
  });
  return (
    <group ref={ref} position={[0.55, -0.04, 0.32]}>
      <RoundedBox args={[W * 0.97, H * 0.985, 0.05]} radius={0.06} smoothness={4} position={[0, 0, -0.03]}>
        <meshStandardMaterial color="#111" roughness={0.3} metalness={0.6} />
      </RoundedBox>
      <mesh>
        <planeGeometry args={[W, H]} />
        <meshBasicMaterial map={app} transparent toneMapped={false} />
      </mesh>
    </group>
  );
}

function Rig() {
  const { camera, size } = useThree();
  const a = size.width / size.height;
  camera.position.z = a < 1 ? 3.6 / Math.max(a, 0.55) * 0.62 + 1.3 : 3.6;
  camera.updateProjectionMatrix();
  return null;
}

export default function Scene({ scroll }) {
  return (
    <Canvas dpr={[1, 2]} camera={{ position: [0, 0, 3.6], fov: 35 }} gl={{ antialias: true, alpha: true }}>
      <Rig />
      <ambientLight intensity={0.6} />
      <directionalLight position={[2, 3, 4]} intensity={1.6} />
      <pointLight position={[-3, 1, 2]} intensity={6} color="#ff3040" />
      <Float speed={1.6} rotationIntensity={0.15} floatIntensity={0.35}>
        <Book scroll={scroll} />
        <Phone scroll={scroll} />
      </Float>
      <ContactShadows position={[0, -0.95, 0]} opacity={0.35} scale={5} blur={2.6} far={2} color="#5a0008" />
      <Environment resolution={128}>
        <Lightformer intensity={2} position={[0, 2, 3]} scale={[6, 2, 1]} />
        <Lightformer intensity={1.5} color="#ff2a3a" position={[-4, 0, 1]} scale={[2, 4, 1]} />
      </Environment>
    </Canvas>
  );
}
