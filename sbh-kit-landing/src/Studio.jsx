// Product-photo studio: renders 3D mockup scenes of the Cold Reply Kit on a
// transparent canvas. Open /?studio=<scene> (vault | walls | prints | flatlay | cover).
import { Canvas } from "@react-three/fiber";
import { ContactShadows, Environment, Lightformer, RoundedBox, useTexture } from "@react-three/drei";
import * as THREE from "three";

const K = "./img/kit/";

function useTex(src) {
  const t = useTexture(src);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 16;
  return t;
}

export function Phone({ src, position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, body = "#2b1d1f", frame = "#c9a7a3" }) {
  const tex = useTex(src);
  const W = 1.0, H = 2.16;
  // cover-fit: crop the image sides instead of stretching it to the screen
  const img = tex.image;
  if (img && img.width && /\/ai\d/.test(src)) {
    const rx = (W / H) / (img.width / img.height);
    if (rx < 1) { tex.repeat.set(rx, 1); tex.offset.set((1 - rx) / 2, 0); }
  }
  return (
    <group position={position} rotation={rotation} scale={scale}>
      {/* metal frame */}
      <RoundedBox args={[W + 0.12, H + 0.12, 0.13]} radius={0.15} smoothness={8} castShadow>
        <meshPhysicalMaterial color={frame} metalness={0.9} roughness={0.22} clearcoat={1} />
      </RoundedBox>
      {/* glass front */}
      <RoundedBox args={[W + 0.1, H + 0.1, 0.132]} radius={0.14} smoothness={8}>
        <meshPhysicalMaterial color={body} metalness={0.2} roughness={0.08} clearcoat={1} clearcoatRoughness={0.05} />
      </RoundedBox>
      <mesh position={[0, 0, 0.0675]}>
        <planeGeometry args={[W, H]} />
        <meshBasicMaterial map={tex} toneMapped={false} />
      </mesh>
      <mesh position={[0, H / 2 - 0.085, 0.069]} rotation={[0, 0, Math.PI / 2]}>
        <capsuleGeometry args={[0.032, 0.16, 6, 16]} />
        <meshBasicMaterial color="#0b0909" />
      </mesh>
      {/* side buttons */}
      <mesh position={[W / 2 + 0.065, 0.45, 0]}><boxGeometry args={[0.02, 0.28, 0.05]} /><meshStandardMaterial color={frame} metalness={0.9} roughness={0.25} /></mesh>
      <mesh position={[-W / 2 - 0.065, 0.6, 0]}><boxGeometry args={[0.02, 0.16, 0.05]} /><meshStandardMaterial color={frame} metalness={0.9} roughness={0.25} /></mesh>
      <mesh position={[-W / 2 - 0.065, 0.32, 0]}><boxGeometry args={[0.02, 0.16, 0.05]} /><meshStandardMaterial color={frame} metalness={0.9} roughness={0.25} /></mesh>
    </group>
  );
}

export function Sheet({ src, position = [0, 0, 0], rotation = [0, 0, 0], w = 1.7 }) {
  const tex = useTex(src);
  return (
    <mesh position={position} rotation={rotation} castShadow receiveShadow>
      <boxGeometry args={[w, w * 1.294, 0.01]} />
      {[0, 1, 2, 3].map((i) => <meshStandardMaterial key={i} attach={`material-${i}`} color="#f7f1ee" />)}
      <meshStandardMaterial attach="material-4" map={tex} emissiveMap={tex} emissive="#ffffff" emissiveIntensity={0.62} roughness={0.85} />
      <meshStandardMaterial attach="material-5" color="#efe6e2" />
    </mesh>
  );
}

function Podium({ position = [0, -1.38, 0], r = 1.7, color = "#efc9cd" }) {
  return (
    <group position={position}>
      <mesh receiveShadow castShadow>
        <cylinderGeometry args={[r, r, 0.22, 96]} />
        <meshPhysicalMaterial color={color} roughness={0.5} clearcoat={0.4} />
      </mesh>
      <mesh position={[0, -0.2, 0]} receiveShadow>
        <cylinderGeometry args={[r * 1.18, r * 1.18, 0.18, 96]} />
        <meshPhysicalMaterial color="#f6e3e2" roughness={0.6} />
      </mesh>
    </group>
  );
}

function Mug({ position, rotation = [0, 0, 0] }) {
  return (
    <group position={position} rotation={rotation}>
      <mesh castShadow><cylinderGeometry args={[0.34, 0.3, 0.72, 64, 1, true]} /><meshPhysicalMaterial color="#fbf7f4" roughness={0.3} clearcoat={1} side={THREE.DoubleSide} /></mesh>
      <mesh position={[0, 0.25, 0]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[0.32, 64]} /><meshStandardMaterial color="#6b4436" roughness={0.2} /></mesh>
      <mesh position={[0, -0.36, 0]} rotation={[Math.PI / 2, 0, 0]}><circleGeometry args={[0.3, 64]} /><meshStandardMaterial color="#fbf7f4" /></mesh>
      <mesh position={[0.36, 0, 0]} rotation={[0, 0, 0]} castShadow><torusGeometry args={[0.15, 0.04, 16, 48, Math.PI * 1.2]} /><meshPhysicalMaterial color="#fbf7f4" roughness={0.3} clearcoat={1} /></mesh>
    </group>
  );
}

function Lights({ flat }) {
  return (
    <>
      <ambientLight intensity={0.55} />
      <directionalLight position={flat ? [-3, 8, 4] : [3, 6, 5]} intensity={1.6} castShadow shadow-mapSize={[2048, 2048]} shadow-bias={-0.0004}
        shadow-camera-left={-6} shadow-camera-right={6} shadow-camera-top={6} shadow-camera-bottom={-6} shadow-radius={8} />
      <Environment resolution={256}>
        <Lightformer form="rect" intensity={3} color="#fff1f1" position={[0, 4, 4]} scale={[8, 3, 1]} />
        <Lightformer form="rect" intensity={2} color="#ffffff" position={[-5, 1, 2]} rotation-y={Math.PI / 2} scale={[5, 4, 1]} />
        <Lightformer form="rect" intensity={1.6} color="#f3b9c1" position={[5, 0, 1]} rotation-y={-Math.PI / 2} scale={[4, 4, 1]} />
      </Environment>
    </>
  );
}

const SCENES = {
  // hero product shot: two phones on a podium
  vault: { cam: [0, 0.35, 7.4], fov: 30, el: () => (<>
    <Phone src={K + "vault_cover.jpg"} position={[-0.72, -0.17, -0.5]} rotation={[0, 0.32, 0.03]} scale={0.95} />
    <Phone src={K + "vault_ch1.jpg"} position={[0.55, -0.1, 0.25]} rotation={[0, -0.28, -0.02]} scale={1.02} />
    <Podium />
  </>) },
  // the three lock-screen wallpapers fanned out
  walls: { cam: [0, 0.3, 7.6], fov: 30, el: () => (<>
    <Phone src={K + "ai2.jpg"} position={[-1.25, -0.2, -0.4]} rotation={[0, 0.42, 0.1]} scale={0.9} frame="#d9c3bd" />
    <Phone src={K + "ai5.jpg"} position={[1.25, -0.2, -0.4]} rotation={[0, -0.42, -0.1]} scale={0.9} frame="#d9c3bd" />
    <Phone src={K + "ai1.jpg"} position={[0, -0.12, 0.3]} rotation={[0, 0, 0]} scale={0.98} />
    <Podium r={2.1} />
  </>) },
  // printables fanned with a phone leaning in front
  prints: { cam: [0, 0.4, 7.6], fov: 31, el: () => (<>
    <Sheet src={K + "print_plan.jpg"} position={[-1.15, 0.15, -0.9]} rotation={[0, 0.35, 0.1]} />
    <Sheet src={K + "print_check.jpg"} position={[1.15, 0.15, -0.9]} rotation={[0, -0.35, -0.1]} />
    <Sheet src={K + "print_tracker.jpg"} position={[0, 0.3, -0.5]} rotation={[0, 0, 0]} w={1.85} />
    <Phone src={K + "vault_check.jpg"} position={[0.95, -0.25, 0.7]} rotation={[0, -0.25, -0.06]} scale={0.78} />
  </>) },
  // everything laid on a table, seen from above
  flatlay: { cam: [0.2, 8.2, 1.4], fov: 36, flat: true, el: () => (<>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.01, 0]} receiveShadow><planeGeometry args={[40, 40]} /><shadowMaterial opacity={0.18} /></mesh>
    <Sheet src={K + "print_tracker.jpg"} position={[-1.3, 0.01, -0.35]} rotation={[-Math.PI / 2, 0, 0.12]} w={2.2} />
    <Sheet src={K + "print_check.jpg"} position={[-1.75, 0.0, 0.75]} rotation={[-Math.PI / 2, 0, -0.18]} w={2.1} />
    <Phone src={K + "vault_ch1.jpg"} position={[0.35, 0.08, 0.05]} rotation={[-Math.PI / 2, 0, -0.08]} scale={1.15} />
    <Phone src={K + "ai5.jpg"} position={[1.85, 0.08, -0.55]} rotation={[-Math.PI / 2, 0, 0.16]} scale={1.0} frame="#d9c3bd" />
    <Mug position={[1.9, 0.36, 1.75]} rotation={[0, 0.6, 0]} />
  </>) },
  // tall cover: vault cover phone front, plan phone behind, tracker sheet
  cover: { cam: [0, 0.25, 7.2], fov: 30, el: () => (<>
    <Sheet src={K + "print_tracker.jpg"} position={[-1.05, 0.35, -1.2]} rotation={[0.04, 0.4, -0.1]} w={1.7} />
    <Phone src={K + "vault_plan.jpg"} position={[0.95, 0, -0.55]} rotation={[0, -0.45, 0.05]} scale={0.9} />
    <Phone src={K + "vault_cover.jpg"} position={[0, -0.05, 0.25]} rotation={[0, -0.1, 0]} scale={1.05} />
    <ContactShadows position={[0, -1.4, 0]} opacity={0.35} scale={9} blur={2.4} far={3} color="#5b2f35" />
  </>) },
};

export default function Studio({ name }) {
  const s = SCENES[name] || SCENES.vault;
  return (
    <Canvas shadows dpr={2} camera={{ position: s.cam, fov: s.fov }} gl={{ antialias: true, alpha: true, preserveDrawingBuffer: true }}
      onCreated={({ camera }) => camera.lookAt(0, 0, 0)}>
      <Lights flat={s.flat} />
      {s.el()}
    </Canvas>
  );
}
