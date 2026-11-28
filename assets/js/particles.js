// Particle fields (adapted from technopek-front index-v5).
// Cover: a scattered cloud that gathers into a sphere as the cover slides away.
// Contact: the cloud closes into a ring as the slide arrives.
(() => {
if (typeof THREE === 'undefined') return;

const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const mobile = innerWidth < 768;
const rand = (a, b) => a + Math.random() * (b - a);
const clamp01 = v => Math.min(1, Math.max(0, v));

function field(canvas, { count, colorA, colorB, alpha, from, to, progress }) {
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: false, powerPreference: 'high-performance' });
  } catch (e) {
    canvas.remove(); // no WebGL: the slide stays readable without the field
    return;
  }
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 100);
  camera.position.set(0, 0, 11);

  const p0 = new Float32Array(count * 3), p1 = new Float32Array(count * 3), seeds = new Float32Array(count);
  for (let i = 0; i < count; i++) {
    seeds[i] = Math.random();
    p0.set(from(i, count), i * 3);
    p1.set(to(i, count), i * 3);
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(p0, 3));
  geo.setAttribute('p0', new THREE.BufferAttribute(p0, 3));
  geo.setAttribute('p1', new THREE.BufferAttribute(p1, 3));
  geo.setAttribute('seed', new THREE.BufferAttribute(seeds, 1));

  const uniforms = {
    uMorph: { value: 0 }, uTime: { value: 0 },
    uSize: { value: mobile ? 3.4 : 3.0 }, uPixel: { value: renderer.getPixelRatio() },
    uA: { value: new THREE.Color(colorA) }, uB: { value: new THREE.Color(colorB) }, uAlpha: { value: alpha },
  };
  const mat = new THREE.ShaderMaterial({
    uniforms, transparent: true, depthWrite: false,
    vertexShader: `
      attribute vec3 p0; attribute vec3 p1; attribute float seed;
      uniform float uMorph; uniform float uTime; uniform float uSize; uniform float uPixel;
      varying float vMix; varying float vAlpha;
      void main() {
        float d = seed * 0.35;
        vec3 pos = mix(p0, p1, smoothstep(d, d + 0.65, uMorph));
        pos += 0.07 * vec3(sin(uTime * 0.6 + seed * 6.28), cos(uTime * 0.5 + seed * 12.0), sin(uTime * 0.4 + seed * 3.0));
        vec4 mv = modelViewMatrix * vec4(pos, 1.0);
        gl_Position = projectionMatrix * mv;
        gl_PointSize = uSize * uPixel * (0.55 + seed * 0.9) * (10.0 / -mv.z);
        vMix = clamp((pos.x + pos.y * 0.5 + 6.0) / 12.0, 0.0, 1.0);
        vAlpha = 0.45 + 0.5 * seed;
      }`,
    fragmentShader: `
      uniform vec3 uA; uniform vec3 uB; uniform float uAlpha;
      varying float vMix; varying float vAlpha;
      void main() {
        float d = length(gl_PointCoord - 0.5);
        if (d > 0.5) discard;
        gl_FragColor = vec4(mix(uA, uB, vMix), uAlpha * vAlpha * smoothstep(0.5, 0.15, d));
      }`,
  });
  const points = new THREE.Points(geo, mat);
  scene.add(points);
  requestAnimationFrame(() => canvas.classList.add('on'));

  const resize = () => {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.position.z = w < 768 ? 15 : 11;
    camera.updateProjectionMatrix();
  };
  resize();
  addEventListener('resize', resize);

  const pointer = { x: 0, y: 0 };
  addEventListener('pointermove', e => { pointer.x = e.clientX / innerWidth - 0.5; pointer.y = e.clientY / innerHeight - 0.5; });

  const render = () => {
    points.rotation.y += (pointer.x * 0.5 - points.rotation.y) * 0.04;
    points.rotation.x += (pointer.y * 0.3 - points.rotation.x) * 0.04;
    renderer.render(scene, camera);
  };

  // Only animate while the canvas is on screen.
  let visible = false;
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(canvas);

  if (reduced) {
    const still = () => { uniforms.uMorph.value = progress(); render(); };
    addEventListener('scroll', still, { passive: true });
    still();
    return;
  }
  const clock = new THREE.Clock();
  const loop = () => {
    requestAnimationFrame(loop);
    if (document.hidden || !visible) return;
    uniforms.uTime.value = clock.getElapsedTime();
    uniforms.uMorph.value += (progress() - uniforms.uMorph.value) * 0.08;
    points.rotation.z = uniforms.uTime.value * 0.03;
    render();
  };
  loop();
}

// Shapes
const cloud = () => { const r = rand(3.2, 9), a = rand(0, Math.PI * 2); return [Math.cos(a) * r * 1.3, Math.sin(a) * r * 0.6, rand(-4, 3)]; };
const golden = Math.PI * (3 - Math.sqrt(5));
const sphere = (i, n) => { const y = 1 - (i / (n - 1)) * 2, rr = Math.sqrt(1 - y * y), t = golden * i; return [Math.cos(t) * rr * 3 + 3.2, y * 3, Math.sin(t) * rr * 3]; };
const ring = () => { const a = rand(0, Math.PI * 2), tube = rand(0, Math.PI * 2), tr = 0.35 * Math.sqrt(Math.random()); return [(2.4 + tr * Math.cos(tube)) * Math.cos(a) + 3.6, (2.4 + tr * Math.cos(tube)) * Math.sin(a), tr * Math.sin(tube)]; };

// Cover: cloud while reading, sphere (to the right of the headline) as the next slide comes up.
const cover = document.querySelector('[data-particles="cover"]');
if (cover) field(cover, {
  count: mobile ? 3500 : 9000, colorA: '#371777', colorB: '#6a737b', alpha: 0.5,
  from: cloud, to: sphere,
  progress: () => clamp01(scrollY / innerHeight * 1.4),
});

// Contact: white cloud closes into a ring as the slide arrives.
const contact = document.querySelector('[data-particles="contact"]');
if (contact) field(contact, {
  count: mobile ? 2500 : 6000, colorA: '#ffffff', colorB: '#ffffff', alpha: 0.55,
  from: cloud, to: ring,
  progress: () => { const s = contact.closest('section'); const top = s.getBoundingClientRect().top; return clamp01(1 - top / innerHeight); },
});
})();
