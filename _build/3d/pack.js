// Fewer draw calls: glues every mesh that moves as one piece into a single mesh per kind of
// material. Colors move into the vertices, so pieces with different colors can share a draw.
import * as T from 'three';

const shared = new Map();
const kind = m => [m.type, m.roughness, m.metalness, m.side, m.transparent, m.opacity, m.depthWrite, m.emissive.getHex(), m.emissiveIntensity, m.clearcoat, m.clearcoatRoughness, m.flatShading].join();

// movers: every object the animation touches. keep: materials the animation touches.
export function pack(root, movers, keep) {
  root.updateMatrixWorld(true);
  for (const unit of [root, ...movers]) {
    const inv = unit.matrixWorld.clone().invert(), bins = new Map();
    const walk = o => o.children.forEach(c => {
      if (movers.has(c)) return;
      const m = c.material;
      if (c.isMesh && !c.isInstancedMesh && m.isMeshStandardMaterial && !m.map && !c.children.length) {
        const own = keep.has(m), k = (own ? m.uuid : kind(m)) + c.castShadow + c.receiveShadow;
        if (!bins.has(k)) bins.set(k, { m, own, cast: c.castShadow, receive: c.receiveShadow, parts: [] });
        bins.get(k).parts.push(c);
      }
      walk(c);
    });
    walk(unit);
    for (const { m, own, cast, receive, parts } of bins.values()) {
      if (parts.length < 2) continue;
      const pos = [], nor = [], col = [], idx = [], mat = new T.Matrix4();
      for (const c of parts) {
        const g = c.geometry.clone().applyMatrix4(mat.multiplyMatrices(inv, c.matrixWorld)), P = g.attributes.position, N = g.attributes.normal, base = pos.length / 3, flip = mat.determinant() < 0, n = g.index ? g.index.count : P.count, at = i => base + (g.index ? g.index.getX(i) : i);
        for (let i = 0; i < P.count; i++) { pos.push(P.getX(i), P.getY(i), P.getZ(i)); nor.push(N.getX(i), N.getY(i), N.getZ(i)); col.push(c.material.color.r, c.material.color.g, c.material.color.b); }
        for (let i = 0; i < n; i += 3) idx.push(at(i), at(i + (flip ? 2 : 1)), at(i + (flip ? 1 : 2)));
        c.removeFromParent(); g.dispose();
      }
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(nor, 3)); g.setIndex(idx);
      let paint = m;
      if (!own) { g.setAttribute('color', new T.Float32BufferAttribute(col, 3)); const k = kind(m); if (!shared.has(k)) { const x = m.clone(); x.color.set(0xffffff); x.vertexColors = true; shared.set(k, x); } paint = shared.get(k); }
      const one = new T.Mesh(g, paint); one.castShadow = cast; one.receiveShadow = receive; unit.add(one);
    }
  }
}
