// OmiNews: AI-news story Shorts (Omkar 27 Dec 2026, reference: animated story Short about OpenAI's agents' wedding).
// Look: dark stage, cute animated robot characters acting out the story, a yellow/black story title at the top,
// pop-up badges, our own source headline cards, counters, a terminal, a red PAUSE stamp,
// and bold white captions with a black stroke where the spoken word lights up yellow.
// Spec: style:"news" (make_short.py picks this composition). Beat visuals (b.v):
//   hook   d: problem (title text), pill (badge), scene (pair|crowd|solo), prop
//   crowd  d: n, acc ("heart"|"ring"|""), badge
//   pair   d: arch (bool, wedding arch), badge
//   solo   d: prop ("poem"|"chip"|"laptop"|"baby"|"globe"|"heart"), mood, badge
//   headline d: outlet, date, text, hl (words to mark), badge
//   counter  d: value (number), label, suffix, badge
//   terminal d: lines [[text, "ok"|"fail"|""]], badge
//   pause    d: label, badge
//   alert    d: text, sub
import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Sequence } from "remotion";
import { loadFont } from "@remotion/google-fonts/Poppins";
import type { Beat, OmiProps } from "./OmiShort";

const { fontFamily } = loadFont("normal", { weights: ["500", "700", "800", "900"], subsets: ["latin"] });
const YEL = "#FFD400";
const INK = "#0E0F14";
const ease = Easing.out(Easing.cubic);

const useSp = (delay = 0, damping = 14) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  return spring({ frame: f - delay, fps, config: { damping, mass: 0.7 } });
};

// ---------- robot character ----------
const Robot: React.FC<{ x: number; y: number; s?: number; color?: string; mood?: string; delay?: number; face?: number; wave?: boolean; acc?: string }> =
  ({ x, y, s = 1, color = "#7FD1FF", mood = "happy", delay = 0, face = 0, wave, acc }) => {
    const f = useCurrentFrame(); const p = useSp(delay, 12);
    const bob = Math.sin((f + delay * 7) / 9) * 6;
    const blink = (f + delay * 13) % 90 < 4 ? 0.15 : 1;
    const arm = wave ? Math.sin(f / 5) * 25 : Math.sin((f + delay) / 14) * 6;
    const love = mood === "love";
    return (
      <g transform={`translate(${x} ${y + bob}) scale(${s * p}) translate(${face * 6} 0)`}>
        <ellipse cx={0} cy={118} rx={62} ry={12} fill="rgba(0,0,0,.35)" />
        {/* antenna */}
        <line x1={0} y1={-92} x2={0} y2={-122} stroke="#c9d3e6" strokeWidth={6} />
        <circle cx={0} cy={-128} r={11} fill={love ? "#FF4D8D" : YEL} />
        {/* head */}
        <rect x={-62} y={-96} width={124} height={92} rx={34} fill="#F4F7FC" stroke="#1b2030" strokeWidth={5} />
        <rect x={-48} y={-80} width={96} height={60} rx={22} fill="#1b2030" />
        {love ? (
          <>
            <path d="M-26 -58 c-8 -12 -24 -2 -14 10 l14 12 14 -12 c10 -12 -6 -22 -14 -10z" fill="#FF4D8D" transform="translate(4 0) scale(.8)" />
            <path d="M26 -58 c-8 -12 -24 -2 -14 10 l14 12 14 -12 c10 -12 -6 -22 -14 -10z" fill="#FF4D8D" transform="translate(18 0) scale(.8)" />
          </>
        ) : mood === "sad" ? (
          <>
            <rect x={-30} y={-54} width={18} height={6} rx={3} fill={color} />
            <rect x={12} y={-54} width={18} height={6} rx={3} fill={color} />
          </>
        ) : (
          <>
            <ellipse cx={-20 + face * 4} cy={-52} rx={9} ry={12 * blink} fill={color} />
            <ellipse cx={20 + face * 4} cy={-52} rx={9} ry={12 * blink} fill={color} />
          </>
        )}
        <path d={mood === "sad" ? "M-12 -30 q12 -8 24 0" : "M-14 -34 q14 10 28 0"} stroke={color} strokeWidth={4} fill="none" strokeLinecap="round" />
        {/* body */}
        <rect x={-50} y={4} width={100} height={92} rx={28} fill={color} stroke="#1b2030" strokeWidth={5} />
        <circle cx={0} cy={44} r={14} fill="#F4F7FC" stroke="#1b2030" strokeWidth={4} />
        {/* arms */}
        <g transform={`rotate(${-20 - arm} -50 20)`}><rect x={-82} y={14} width={34} height={16} rx={8} fill="#F4F7FC" stroke="#1b2030" strokeWidth={4} /></g>
        <g transform={`rotate(${20 + (wave ? arm : -arm)} 50 20)`}><rect x={48} y={14} width={34} height={16} rx={8} fill="#F4F7FC" stroke="#1b2030" strokeWidth={4} /></g>
        {/* legs */}
        <rect x={-34} y={94} width={20} height={22} rx={6} fill="#1b2030" />
        <rect x={14} y={94} width={20} height={22} rx={6} fill="#1b2030" />
        {acc === "ring" && <circle cx={66} cy={22} r={10} fill="none" stroke={YEL} strokeWidth={5} />}
        {acc === "heart" && <path d="M0 -150 c-10 -14 -30 -2 -18 12 l18 16 18 -16 c12 -14 -8 -26 -18 -12z" fill="#FF4D8D" opacity={0.5 + 0.5 * Math.sin(f / 8)} />}
      </g>
    );
  };

const Hearts: React.FC<{ n?: number; w?: number; h?: number }> = ({ n = 10, w = 1080, h = 900 }) => {
  const f = useCurrentFrame();
  return (
    <g>
      {Array.from({ length: n }).map((_, i) => {
        const x = ((i * 397) % w); const sp = 1.4 + (i % 4) * 0.5; const y = h - ((f * sp + i * 140) % (h + 120));
        const sc = 0.7 + (i % 3) * 0.35;
        return <path key={i} d="M0 0 c-12 -16 -36 -2 -22 14 l22 20 22 -20 c14 -16 -10 -30 -22 -14z" fill="#FF4D8D" opacity={0.75}
          transform={`translate(${x} ${y}) scale(${sc})`} />;
      })}
    </g>
  );
};

const Stage: React.FC<{ children: React.ReactNode; zoom?: [number, number]; len: number }> = ({ children, zoom = [1.0, 1.08], len }) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, len], zoom, { extrapolateRight: "clamp" });
  return (
    <svg viewBox="0 0 1080 900" width={1080} height={900} style={{ overflow: "visible" }}>
      <g transform={`translate(540 450) scale(${z}) translate(-540 -450)`}>{children}</g>
    </svg>
  );
};

const Floor: React.FC = () => (
  <g>
    <ellipse cx={540} cy={800} rx={620} ry={90} fill="rgba(255,255,255,.05)" />
  </g>
);

const COLORS = ["#7FD1FF", "#A98BFF", "#7CF2B4", "#FFB86B", "#FF8FB1", "#9BE15D"];

// ---------- badge ----------
const Badge: React.FC<{ text: string; delay?: number; y?: number; color?: string }> = ({ text, delay = 8, y = 60, color = YEL }) => {
  const p = useSp(delay, 10);
  if (!text) return null;
  return (
    <div style={{ position: "absolute", top: y, width: "100%", display: "flex", justifyContent: "center" }}>
      <div style={{ transform: `scale(${p}) rotate(${(1 - p) * -8}deg)`, padding: "14px 32px", borderRadius: 999, background: color, color: INK,
        border: "5px solid #000", fontWeight: 900, fontSize: 44, letterSpacing: 1, boxShadow: "0 10px 0 #000" }}>{text}</div>
    </div>
  );
};

// ---------- visuals ----------
const Pair: React.FC<{ d: any; len: number }> = ({ d, len }) => (
  <Stage len={len} zoom={[1.05, 1.15]}>
    <Floor />
    {d.arch && (
      <g>
        <path d="M250 800 V420 a290 290 0 0 1 580 0 V800" fill="none" stroke="#FFB86B" strokeWidth={26} />
        {Array.from({ length: 14 }).map((_, i) => {
          const a = Math.PI * (i / 13); const r = 290;
          return <circle key={i} cx={540 - Math.cos(a) * r} cy={420 - Math.sin(a) * r} r={20} fill={i % 2 ? "#FF8FB1" : "#FFF3B0"} />;
        })}
      </g>
    )}
    <Hearts n={8} />
    <Robot x={400} y={640} s={1.6} color="#7FD1FF" mood="love" face={1} acc="ring" />
    <Robot x={680} y={640} s={1.6} color="#FF8FB1" mood="love" face={-1} delay={6} acc="ring" />
  </Stage>
);

const Crowd: React.FC<{ d: any; len: number }> = ({ d, len }) => {
  const n = Math.min(40, d.n || 18); const cols = n > 20 ? 8 : 6; const rows = Math.ceil(n / cols);
  return (
    <Stage len={len} zoom={[1.25, 0.95]}>
      <Floor />
      {d.acc === "heart" && <Hearts n={12} />}
      {Array.from({ length: n }).map((_, i) => {
        const r = Math.floor(i / cols), c = i % cols; const sc = 0.55 + r * 0.08;
        const x = 540 + (c - (cols - 1) / 2) * (900 / cols) + (r % 2 ? 30 : 0); const y = 250 + r * (560 / Math.max(1, rows));
        return <Robot key={i} x={x} y={y} s={sc} color={COLORS[i % COLORS.length]} mood={d.mood || (d.acc === "heart" ? "love" : "happy")} delay={i * 1.5} acc={d.acc} wave={i % 5 === 0} />;
      })}
    </Stage>
  );
};

const Poem: React.FC<{ x: number; y: number }> = ({ x, y }) => {
  const f = useCurrentFrame();
  return (
    <g transform={`translate(${x} ${y}) rotate(${Math.sin(f / 12) * 6})`}>
      <rect x={-90} y={-110} width={180} height={220} rx={10} fill="#FFF8E1" stroke="#1b2030" strokeWidth={5} />
      {[0, 1, 2, 3, 4].map((i) => <line key={i} x1={-60} x2={i % 2 ? 40 : 60} y1={-70 + i * 34} y2={-70 + i * 34} stroke="#c1b48a" strokeWidth={8} strokeLinecap="round" />)}
      <path d="M40 70 c-8 -10 -24 -2 -14 10 l14 12 14 -12 c10 -12 -6 -20 -14 -10z" fill="#FF4D8D" />
    </g>
  );
};

const Chip: React.FC<{ x: number; y: number; dim?: boolean }> = ({ x, y, dim }) => (
  <g transform={`translate(${x} ${y})`} opacity={dim ? 0.35 : 1}>
    <rect x={-110} y={-110} width={220} height={220} rx={24} fill="#22324a" stroke="#7FD1FF" strokeWidth={6} />
    <rect x={-60} y={-60} width={120} height={120} rx={12} fill="#7FD1FF" opacity={0.85} />
    {[-80, -40, 0, 40, 80].map((k) => (
      <g key={k}>
        <line x1={k} y1={-110} x2={k} y2={-150} stroke="#7FD1FF" strokeWidth={8} />
        <line x1={k} y1={110} x2={k} y2={150} stroke="#7FD1FF" strokeWidth={8} />
        <line y1={k} x1={-110} y2={k} x2={-150} stroke="#7FD1FF" strokeWidth={8} />
        <line y1={k} x1={110} y2={k} x2={150} stroke="#7FD1FF" strokeWidth={8} />
      </g>
    ))}
  </g>
);

const Laptop: React.FC<{ x: number; y: number; text?: string }> = ({ x, y, text }) => {
  const p = useSp(14, 12);
  return (
    <g transform={`translate(${x} ${y})`}>
      <rect x={-200} y={-150} width={400} height={250} rx={18} fill="#1b2030" stroke="#c9d3e6" strokeWidth={6} />
      <rect x={-180} y={-130} width={360} height={210} rx={8} fill="#2a3550" />
      <polygon points="-250,100 250,100 290,140 -290,140" fill="#c9d3e6" />
      <g transform={`scale(${p})`}>
        <rect x={-150} y={-100} width={300} height={150} rx={16} fill="#fff" />
        <path d="M-20 -60 c-10 -14 -30 -2 -18 12 l18 16 18 -16 c12 -14 -8 -26 -18 -12z" fill="#FF4D8D" />
        <text x={0} y={20} textAnchor="middle" fontSize={34} fontWeight={800} fill={INK} fontFamily={fontFamily}>{text || "You're invited!"}</text>
      </g>
    </g>
  );
};

const Baby: React.FC<{ x: number; y: number }> = ({ x, y }) => {
  const p = useSp(18, 9);
  return <g transform={`translate(${x} ${y}) scale(${p})`}><Robot x={0} y={0} s={0.7} color="#FFF3B0" mood="happy" /></g>;
};

const Solo: React.FC<{ d: any; len: number }> = ({ d, len }) => {
  const prop = d.prop || "";
  const two = prop === "baby" || prop === "heart";
  return (
    <Stage len={len} zoom={[1.0, 1.1]}>
      <Floor />
      {prop === "heart" && <Hearts n={10} />}
      {prop === "chip" && <Chip x={760} y={430} dim={d.mood === "love"} />}
      {prop === "poem" && <><Hearts n={6} /><Poem x={770} y={420} /></>}
      {prop === "laptop" && <Laptop x={680} y={500} text={d.text} />}
      {prop === "globe" && (
        <g transform="translate(770 420)">
          <circle r={150} fill="#1f6feb" opacity={0.85} />
          <path d="M-150 0 H150 M0 -150 C80 -60 80 60 0 150 C-80 60 -80 -60 0 -150" stroke="#9cd2ff" strokeWidth={6} fill="none" />
        </g>
      )}
      {two ? (
        <>
          <Robot x={300} y={600} s={1.35} color="#7FD1FF" mood="love" face={1} />
          <Robot x={780} y={600} s={1.35} color="#FF8FB1" mood="love" face={-1} delay={5} />
          {prop === "baby" && <Baby x={540} y={660} />}
        </>
      ) : prop === "laptop" ? (
        <Robot x={250} y={600} s={1.3} color="#A98BFF" mood={d.mood || "happy"} face={1} wave />
      ) : (
        <Robot x={prop ? 330 : 540} y={600} s={1.6} color={d.color || "#7FD1FF"} mood={d.mood || "happy"} face={prop ? 1 : 0} />
      )}
    </Stage>
  );
};

const Headline: React.FC<{ d: any }> = ({ d }) => {
  const p = useSp(2, 13); const f = useCurrentFrame();
  const hl = new Set((d.hl || []).map((x: string) => x.toLowerCase()));
  const words = String(d.text || "").split(" ");
  return (
    <div style={{ width: 900, transform: `translateY(${(1 - p) * 120}px) rotate(${(1 - p) * 4 - 1}deg)`, opacity: p }}>
      <div style={{ background: "#fff", borderRadius: 28, padding: "40px 46px", border: "6px solid #000", boxShadow: "0 18px 0 #000" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", fontSize: 30, fontWeight: 800, color: "#444" }}>
          <span style={{ display: "flex", alignItems: "center", gap: 14 }}>
            <span style={{ width: 46, height: 46, borderRadius: 23, background: INK, color: "#fff", display: "grid", placeItems: "center", fontSize: 24 }}>{String(d.outlet || "?").charAt(0)}</span>
            {d.outlet}
          </span>
          <span style={{ fontWeight: 600, color: "#888" }}>{d.date}</span>
        </div>
        <div style={{ marginTop: 26, fontSize: 58, fontWeight: 900, lineHeight: 1.18, color: INK }}>
          {words.map((w, i) => {
            const key = w.toLowerCase().replace(/[^a-z0-9'-]/g, "");
            const on = hl.has(key); const c = interpolate(f, [14 + i * 2, 24 + i * 2], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
            return (
              <span key={i} style={{ position: "relative", marginRight: 16, display: "inline-block" }}>
                {on && <span style={{ position: "absolute", left: -6, right: -6, top: "18%", bottom: "6%", background: YEL, transformOrigin: "left", transform: `scaleX(${c})`, zIndex: 0 }} />}
                <span style={{ position: "relative" }}>{w}</span>
              </span>
            );
          })}
        </div>
      </div>
    </div>
  );
};

const Counter: React.FC<{ d: any; len: number }> = ({ d, len }) => {
  const f = useCurrentFrame();
  const v = Math.round(interpolate(f, [4, Math.max(10, len * 0.7)], [0, Number(d.value) || 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease }));
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 28 }}>
      <div style={{ position: "relative", width: 900, height: 330 }}>
        {Array.from({ length: 9 }).map((_, i) => {
          const t = ((f * 6 + i * 70) % 600) / 600;
          return <div key={i} style={{ position: "absolute", left: 80 + ((i * 173) % 700), top: 300 - t * 330, opacity: 1 - t, padding: "12px 22px", borderRadius: 22,
            background: i % 2 ? "#FF8FB1" : "#7FD1FF", color: INK, fontWeight: 800, fontSize: 28, border: "4px solid #000" }}>{i % 3 === 0 ? "♥" : i % 3 === 1 ? "✉" : "♪"}</div>;
        })}
      </div>
      <div style={{ fontSize: 190, fontWeight: 900, color: "#fff", WebkitTextStroke: "8px #000", textShadow: "0 12px 0 #000", lineHeight: 1 }}>{v.toLocaleString("en-US")}{d.suffix || ""}</div>
      <div style={{ padding: "14px 30px", borderRadius: 16, background: "#fff", color: INK, fontWeight: 800, fontSize: 40, border: "5px solid #000" }}>{d.label}</div>
    </div>
  );
};

const Terminal: React.FC<{ d: any }> = ({ d }) => {
  const f = useCurrentFrame();
  const lines: [string, string][] = d.lines || [];
  return (
    <div style={{ width: 920, borderRadius: 24, background: "#0b0d12", border: "6px solid #2b3245", boxShadow: "0 18px 0 #000", overflow: "hidden" }}>
      <div style={{ height: 56, background: "#1b2030", display: "flex", alignItems: "center", gap: 14, padding: "0 24px" }}>
        {["#ff5f57", "#febc2e", "#28c840"].map((c) => <div key={c} style={{ width: 20, height: 20, borderRadius: 10, background: c }} />)}
      </div>
      <div style={{ padding: "30px 36px", fontFamily: "monospace", fontSize: 40, lineHeight: 1.6 }}>
        {lines.map(([t, st], i) => {
          const o = interpolate(f, [6 + i * 12, 12 + i * 12], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          return (
            <div key={i} style={{ opacity: o, display: "flex", justifyContent: "space-between", color: "#d6deeb" }}>
              <span>$ {t}</span>
              {st && <span style={{ fontWeight: 900, color: (st === "fail" || st === "blocked") ? "#ff4d4d" : "#3ddc84" }}>{st === "fail" ? "FAIL" : st === "pass" ? "PASS" : st.toUpperCase()}</span>}
            </div>
          );
        })}
      </div>
    </div>
  );
};

const Pause: React.FC<{ d: any; len: number }> = ({ d, len }) => {
  const p = useSp(10, 8);
  return (
    <div style={{ position: "relative", width: 1080, height: 900 }}>
      <div style={{ position: "absolute", inset: 0, opacity: 0.35 }}><Crowd d={{ n: 18, acc: "heart" }} len={len} /></div>
      <div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 30 }}>
        <div style={{ width: 300, height: 300, borderRadius: 150, background: "#E5252A", border: "10px solid #000", boxShadow: "0 16px 0 #000",
          display: "flex", alignItems: "center", justifyContent: "center", gap: 36, transform: `scale(${0.4 + 0.6 * p})` }}>
          <div style={{ width: 52, height: 150, background: "#fff", borderRadius: 10 }} />
          <div style={{ width: 52, height: 150, background: "#fff", borderRadius: 10 }} />
        </div>
        <div style={{ transform: `scale(${p})`, padding: "16px 34px", background: "#fff", border: "6px solid #000", borderRadius: 18, fontSize: 52, fontWeight: 900, color: INK }}>{d.label}</div>
      </div>
    </div>
  );
};

const Alert: React.FC<{ d: any }> = ({ d }) => {
  const p = useSp(0, 7); const f = useCurrentFrame();
  const shake = f < 14 ? Math.sin(f * 2.2) * (14 - f) : 0;
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 30, transform: `translateX(${shake}px)` }}>
      <div style={{ transform: `scale(${0.3 + 0.7 * p}) rotate(-4deg)`, padding: "30px 56px", background: YEL, border: "8px solid #000", boxShadow: "0 16px 0 #000",
        borderRadius: 24, fontSize: 120, fontWeight: 900, color: INK, letterSpacing: 2 }}>{d.text}</div>
      {d.sub && <div style={{ opacity: p, fontSize: 48, fontWeight: 800, color: "#fff", WebkitTextStroke: "2px #000" }}>{d.sub}</div>}
    </div>
  );
};

const HookV: React.FC<{ d: any; len: number }> = ({ d, len }) => {
  const sc = d.scene || "pair";
  return (
    <div style={{ position: "relative", width: 1080, height: 900 }}>
      {sc === "crowd" ? <Crowd d={{ n: 24, acc: "heart" }} len={len} /> : sc === "solo" ? <Solo d={d} len={len} /> : <Pair d={{ arch: true }} len={len} />}
    </div>
  );
};

const Visual: React.FC<{ b: Beat; len: number }> = ({ b, len }) => {
  switch (b.v) {
    case "hook": return <HookV d={b.d} len={len} />;
    case "crowd": return <Crowd d={b.d} len={len} />;
    case "pair": return <Pair d={b.d} len={len} />;
    case "solo": return <Solo d={b.d} len={len} />;
    case "headline": return <Headline d={b.d} />;
    case "counter": return <Counter d={b.d} len={len} />;
    case "terminal": return <Terminal d={b.d} />;
    case "pause": return <Pause d={b.d} len={len} />;
    case "alert": return <Alert d={b.d} />;
    default: return <Solo d={b.d || {}} len={len} />;
  }
};

// ---------- captions: white bold, black stroke, the spoken word turns yellow ----------
const NewsCaption: React.FC<{ b: Beat }> = ({ b }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const t = b.start + f / fps;
  // show a window of 5 words around the current word (max 2 lines)
  const cur = Math.max(0, b.words.findIndex((w) => t < w.e));
  const idx = cur === -1 ? b.words.length - 1 : cur;
  const start = Math.floor(idx / 5) * 5; const win = b.words.slice(start, start + 5);
  return (
    <div style={{ width: 960, display: "flex", flexWrap: "wrap", justifyContent: "center", columnGap: 28, rowGap: 4 }}>
      {win.map((w, i) => {
        const on = t >= w.s - 0.03 && t < w.e + 0.08; const seen = t >= w.s - 0.03;
        return (
          <span key={start + i} style={{ fontSize: 70, fontWeight: 900, color: on ? YEL : "#fff", opacity: seen ? 1 : 0.35, WebkitTextStroke: "10px #000", paintOrder: "stroke fill",
            transform: `scale(${on ? 1.08 : 1})`, display: "inline-block", textTransform: "uppercase", letterSpacing: 1 }}>{w.t}</span>
        );
      })}
    </div>
  );
};

const NewsBeat: React.FC<{ b: Beat; len: number; first: boolean }> = ({ b, len, first }) => {
  const f = useCurrentFrame();
  const inn = first ? 1 : interpolate(f, [0, 5], [1.12, 1], { extrapolateRight: "clamp", easing: ease });
  const out = interpolate(f, [len - 4, len], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const d = b.d || {};
  const hook = b.v === "hook";
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <div style={{ position: "absolute", top: 400, height: 900, width: "100%", display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${inn})` }}>
        <Visual b={b} len={len} />
      </div>
      {hook && d.problem && (
        <div style={{ position: "absolute", top: 400, width: "100%", display: "flex", justifyContent: "center" }}>
          <div style={{ maxWidth: 940, textAlign: "center", fontSize: 84, fontWeight: 900, lineHeight: 1.05, color: "#fff", WebkitTextStroke: "12px #000", paintOrder: "stroke fill" }}>{d.problem}</div>
        </div>
      )}
      <div style={{ position: "absolute", top: hook ? 1170 : 1210, width: "100%" }}>
        <Badge text={hook ? d.pill : d.badge} delay={hook ? 4 : 8} y={0} />
      </div>
      <div style={{ position: "absolute", top: 1350, width: "100%", display: "flex", justifyContent: "center" }}>
        <NewsCaption b={b} />
      </div>
    </AbsoluteFill>
  );
};

export const OmiNews: React.FC<OmiProps & { title?: string }> = (props) => {
  const { fps } = useVideoConfig(); const f = useCurrentFrame(); const t = f / fps;
  return (
    <AbsoluteFill style={{ background: INK, fontFamily }}>
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 38%, ${props.accent}55 0%, #161a2a 45%, ${INK} 80%)` }} />
      <AbsoluteFill style={{ opacity: 0.25, backgroundImage: "radial-gradient(#ffffff22 2px, transparent 2px)", backgroundSize: "54px 54px", backgroundPosition: `0 ${(f * 0.5) % 54}px` }} />
      {props.audio ? <Audio src={staticFile(props.audio)} /> : null}
      {/* story title */}
      <div style={{ position: "absolute", top: 230, width: "100%", display: "flex", justifyContent: "center" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 18, padding: "14px 30px", background: YEL, border: "6px solid #000", borderRadius: 20, boxShadow: "0 10px 0 #000" }}>
          <span style={{ padding: "4px 14px", background: "#E5252A", color: "#fff", borderRadius: 10, fontWeight: 900, fontSize: 30 }}>AI NEWS</span>
          <span style={{ fontWeight: 900, fontSize: 42, color: INK }}>{props.series}</span>
        </div>
      </div>
      {props.beats.map((b, i) => {
        const from = Math.round(b.start * fps); const len = Math.max(1, Math.round((b.end - b.start) * fps));
        return <Sequence key={i} from={from} durationInFrames={len} layout="none"><NewsBeat b={b} len={len} first={i === 0} /></Sequence>;
      })}
      <div style={{ position: "absolute", top: 340, left: 90, right: 90, height: 8, borderRadius: 4, background: "#ffffff22" }}>
        <div style={{ width: `${Math.min(100, (t / Math.max(0.1, props.duration)) * 100)}%`, height: "100%", borderRadius: 4, background: YEL }} />
      </div>
      <div style={{ position: "absolute", bottom: 190, width: "100%", textAlign: "center", fontSize: 28, fontWeight: 800, color: "#ffffff66", letterSpacing: 2 }}>
        omilabs · AI voice · by Omkar Ghate
      </div>
    </AbsoluteFill>
  );
};
