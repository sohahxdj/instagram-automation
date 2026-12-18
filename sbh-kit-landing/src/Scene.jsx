// Live 3D hero: floating phones + printable, following the pointer.
import { Canvas, useFrame } from "@react-three/fiber";
import { ContactShadows, Environment, Float, Lightformer } from "@react-three/drei";
import { useRef } from "react";
import * as THREE from "three";
import { Phone, Sheet } from "./Studio.jsx";

const K = "./img/kit/";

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
    <Canvas dpr={[1, 2]} camera={{ position: [0, 0, 7.2], fov: 32 }}
      gl={{ antialias: true, alpha: true, preserveDrawingBuffer: true }}
      onCreated={() => onReady && onReady()}>
      <ambientLight intensity={0.6} />
      <directionalLight position={[3, 5, 4]} intensity={1.5} />
      <Rig>
        <Float speed={1.4} rotationIntensity={0.25} floatIntensity={0.5}>
          <Sheet src={K + "print_tracker.jpg"} position={[-1.2, 0.4, -1.1]} rotation={[0.05, 0.45, -0.12]} w={1.5} />
        </Float>
        <Float speed={1.2} rotationIntensity={0.2} floatIntensity={0.4}>
          <Phone src={K + "wall2.jpg"} position={[1.1, -0.08, -0.6]} rotation={[0.04, -0.5, 0.06]} scale={0.86} frame="#d9c3bd" />
        </Float>
        <Float speed={1.6} rotationIntensity={0.18} floatIntensity={0.6}>
          <Phone src={K + "vault_ch1.jpg"} position={[0, 0, 0.2]} rotation={[0.02, -0.12, 0]} scale={1.0} />
        </Float>
      </Rig>
      <ContactShadows position={[0, -1.6, 0]} opacity={0.32} scale={8} blur={2.6} far={3} color="#5b2f35" />
      <Environment resolution={256}>
        <Lightformer form="rect" intensity={3} color="#ffe9ea" position={[0, 3, 3]} scale={[6, 2, 1]} />
        <Lightformer form="rect" intensity={2} color="#ffffff" position={[-4, 0, 2]} rotation-y={Math.PI / 2} scale={[4, 3, 1]} />
        <Lightformer form="ring" intensity={1.5} color="#f2b8c0" position={[4, 1, 1]} scale={2} />
      </Environment>
    </Canvas>
  );
}
