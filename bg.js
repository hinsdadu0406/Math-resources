(function () {
  "use strict";

  var FRAG = [
    "precision highp float;",
    "uniform vec2  uRes;",
    "uniform float uTime;",
    "float hash(vec3 p){",
    "  p = fract(p * 0.3183099 + vec3(0.71, 0.113, 0.419));",
    "  p *= 17.0;",
    "  return fract(p.x * p.y * p.z * (p.x + p.y + p.z));",
    "}",
    "float noise(vec3 x){",
    "  vec3 i = floor(x); vec3 f = fract(x);",
    "  f = f * f * (3.0 - 2.0 * f);",
    "  return mix(",
    "    mix(mix(hash(i + vec3(0,0,0)), hash(i + vec3(1,0,0)), f.x),",
    "        mix(hash(i + vec3(0,1,0)), hash(i + vec3(1,1,0)), f.x), f.y),",
    "    mix(mix(hash(i + vec3(0,0,1)), hash(i + vec3(1,0,1)), f.x),",
    "        mix(hash(i + vec3(0,1,1)), hash(i + vec3(1,1,1)), f.x), f.y), f.z);",
    "}",
    "float fbm(vec3 p){",
    "  float s = 0.0; float a = 0.5;",
    "  mat2 m = mat2(0.8, 0.6, -0.6, 0.8);",
    "  for (int k = 0; k < 5; k++) {",
    "    s += a * noise(p);",
    "    p.xy = m * p.xy * 2.02;",
    "    p.z += 1.7;",
    "    a *= 0.55;",
    "  }",
    "  return s;",
    "}",
    "vec3 fluid(vec2 uv){",
    "  float aspect = uRes.x / uRes.y;",
    "  vec2 p = uv * vec2(aspect, 1.0) * 2.6;",
    "  float t1 = uTime * 0.095;",
    "  float t2 = uTime * 0.063 + 13.7;",
    "  float t3 = uTime * 0.036 + 31.1;",
    "  float q = fbm(vec3(p * 1.00 + vec2( t1 * 0.35, -t1 * 0.22), t1));",
    "  float r = fbm(vec3(p * 1.35 + q * 1.9 + vec2(-t2 * 0.30,  t2 * 0.41), t2));",
    "  float f = fbm(vec3(p * 0.90 + r * 2.2 + vec2( t3 * 0.50,  t3 * 0.31), t3));",
    "  return vec3(f, q, r);",
    "}",
    "vec3 shade(vec2 uv, vec3 fl){",
    "  float f = fl.x, q = fl.y, r = fl.z;",
    "  float bias = uv.x * 0.68 + uv.y * 0.42;",
    "  vec3 cBase  = vec3(0.961, 0.945, 0.910);",
    "  vec3 cSoft  = vec3(0.910, 0.949, 0.925);",
    "  vec3 cGreen = vec3(0.176, 0.416, 0.310);",
    "  vec3 cWhite = vec3(1.000, 1.000, 1.000);",
    "  vec3 col = mix(cBase, cSoft, smoothstep(0.20, 0.75, f + bias * 0.15));",
    "  col = mix(col, cGreen, smoothstep(0.48, 0.88, r * 0.70 + q * 0.25) * 0.38);",
    "  col = mix(col, cWhite, pow(clamp(f * 0.45 + bias * 0.55 - 0.45, 0.0, 1.0), 1.5) * 0.70);",
    "  col *= mix(0.97, 1.03, smoothstep(0.0, 1.0, bias));",
    "  return col;",
    "}",
    "void main(){",
    "  vec2 uv = gl_FragCoord.xy / uRes;",
    "  vec3 bg = shade(uv, fluid(uv));",
    "  float N  = 12.0;",
    "  float sx = uv.x * N;",
    "  float id = floor(sx);",
    "  float lx = fract(sx);",
    "  float off = 0.052 * sin(id * 2.399963 + uv.y * 1.4)",
    "            + 0.024 * sin(id * 5.1 + 2.4 + uv.y * 0.6);",
    "  vec3  gs = shade(uv + vec2(off, 0.0), fluid(vec2(uv.x + off, uv.y)));",
    "  float dome  = sin(lx * 3.14159265);",
    "  float shadeK = 0.94 + 0.07 * dome * dome + 0.02 * sin(id * 1.7);",
    "  gs *= shadeK;",
    "  float hiL = pow(1.0 - lx, 14.0);",
    "  float hiR = pow(lx, 16.0) * 0.45;",
    "  gs += vec3(1.0) * (hiL * 0.10 + hiR * 0.05);",
    "  float mixK = 0.62 + 0.20 * dome;",
    "  vec3 col = mix(bg, gs, mixK);",
    "  float d = length((uv - vec2(0.15, 0.85)) * vec2(1.0, 1.35));",
    "  col = mix(col, vec3(0.961, 0.945, 0.910), 0.30 * (1.0 - smoothstep(0.10, 0.45, d)));",
    "  float bottom = 1.0 - smoothstep(0.0, 0.30, uv.y);",
    "  col = mix(col, vec3(0.961, 0.945, 0.910), 0.35 * bottom);",
    "  col = clamp(col, 0.0, 1.0);",
    "  col = pow(col, vec3(0.98));",
    "  gl_FragColor = vec4(col, 1.0);",
    "}"
  ].join("\n");

  var VERT = "attribute vec2 aPos; void main(){ gl_Position = vec4(aPos, 0.0, 1.0); }";

  var canvas = document.getElementById('bg');
  var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!canvas) return;

  var gl = canvas.getContext('webgl', {
    antialias: false, alpha: false, depth: false,
    powerPreference: 'low-power', preserveDrawingBuffer: false
  });
  if (!gl) return;

  function compile(type, src) {
    var sh = gl.createShader(type);
    gl.shaderSource(sh, src); gl.compileShader(sh);
    if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) return null;
    return sh;
  }
  var vs = compile(gl.VERTEX_SHADER, VERT);
  var fs = compile(gl.FRAGMENT_SHADER, FRAG);
  if (!vs || !fs) return;

  var prog = gl.createProgram();
  gl.attachShader(prog, vs); gl.attachShader(prog, fs); gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return;
  gl.useProgram(prog);

  var buf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1, 3,-1, -1,3]), gl.STATIC_DRAW);
  var loc = gl.getAttribLocation(prog, 'aPos');
  gl.enableVertexAttribArray(loc);
  gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);

  var uRes = gl.getUniformLocation(prog, 'uRes');
  var uTime = gl.getUniformLocation(prog, 'uTime');
  var dpr = Math.min(window.devicePixelRatio || 1, 1.5);

  function resize() {
    var w = Math.max(1, Math.round(canvas.clientWidth * dpr));
    var h = Math.max(1, Math.round(canvas.clientHeight * dpr));
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w; canvas.height = h;
      gl.viewport(0, 0, w, h);
    }
  }
  resize();
  window.addEventListener('resize', resize);

  function draw(tSec) {
    resize();
    gl.uniform2f(uRes, canvas.width, canvas.height);
    gl.uniform1f(uTime, tSec);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }

  var FRAME_MS = 1000 / 30;
  var start = performance.now();
  var last = -1e9;
  var raf = 0;
  var running = false;

  function loop(now) {
    if (!running) return;
    if (now - last >= FRAME_MS) {
      last = now;
      draw((now - start) / 1000);
    }
    raf = requestAnimationFrame(loop);
  }

  function play() {
    if (running || reduced) return;
    running = true;
    last = -1e9;
    raf = requestAnimationFrame(loop);
  }
  function pause() {
    running = false;
    cancelAnimationFrame(raf);
  }

  document.addEventListener('visibilitychange', function () {
    if (document.hidden) pause();
    else {
      draw((performance.now() - start) / 1000);
      play();
    }
  });

  if (reduced) draw(9.7);
  else play();

  window.addEventListener('pagehide', function () {
    pause();
    window.removeEventListener('resize', resize);
    gl.deleteProgram(prog); gl.deleteShader(vs); gl.deleteShader(fs); gl.deleteBuffer(buf);
  });
})();
