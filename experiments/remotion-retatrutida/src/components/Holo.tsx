import { Interactive, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { BRAND } from '../brand';
import { backOut, expoOut, yoyo } from '../easing';

/**
 * Flicker do painel: 5 trechos de 0,05 s alternando entre 0,35 e 1.
 * Fora da janela devolve 1, que é onde o GSAP para.
 */
const FLICKER_STEP = 0.05;
const FLICKER_SEGMENTS = 5;

const flickerAt = (elapsed: number): number => {
  if (elapsed < 0 || elapsed >= FLICKER_STEP * FLICKER_SEGMENTS) return 1;
  const segment = Math.floor(elapsed / FLICKER_STEP);
  const progress = (elapsed % FLICKER_STEP) / FLICKER_STEP;
  const value = segment % 2 === 0 ? progress : 1 - progress;
  return 0.35 + value * 0.65;
};

/** Cantos em colchete do painel. Estático. */
const Corners: React.FC = () => (
  <>
    {(
      [
        { left: 12, top: 12, borderWidth: '4px 0 0 4px' },
        { right: 12, top: 12, borderWidth: '4px 4px 0 0' },
        { left: 12, bottom: 12, borderWidth: '0 0 4px 4px' },
        { right: 12, bottom: 12, borderWidth: '0 4px 4px 0' },
      ] as const
    ).map((pos, i) => (
      <i
        key={i}
        style={{
          position: 'absolute',
          width: 34,
          height: 34,
          borderColor: BRAND.holo,
          borderStyle: 'solid',
          ...pos,
        }}
      />
    ))}
  </>
);

/**
 * Scanlines. Original:
 *   tl.fromTo(".scan",{y:-20},{y:20,duration:1.2,repeat:3,yoyo:true,ease:"none"}, t)
 * repeat:3 + yoyo = 2 ciclos completos de ida-e-volta.
 */
const Scanlines: React.FC<{ readonly startSeconds: number }> = ({ startSeconds }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const elapsed = frame / fps - startSeconds;
  const y = -20 + yoyo(elapsed, 1.2, 2) * 40;

  return (
    <div
      style={{
        position: 'absolute',
        inset: 0,
        transform: `translateY(${y}px)`,
        background:
          'repeating-linear-gradient(0deg, rgba(95,246,255,.05) 0 2px, rgba(0,0,0,0) 2px 6px)',
        pointerEvents: 'none',
      }}
    />
  );
};

/**
 * Triângulo GLP-1 / GIP / GLUCAGON, desenhado traço a traço.
 * Original: strokeDasharray 400 → strokeDashoffset 400→0, 0.6 s, stagger 0.15, a partir de 0.1 s.
 */
const Triangle: React.FC<{ readonly startSeconds: number }> = ({ startSeconds }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const elapsed = frame / fps - startSeconds;

  const sides = ['M210 40 L60 290', 'M210 40 L360 290', 'M60 290 L360 290'];

  return (
    <Interactive.Svg
      name="Triângulo dos 3 hormônios"
      width={420}
      height={330}
      viewBox="0 0 420 330"
      style={{ position: 'absolute', left: 240, top: 40, overflow: 'visible' }}
    >
      {sides.map((d, i) => (
        <path
          key={d}
          d={d}
          fill="none"
          stroke={BRAND.holo}
          strokeWidth={5}
          strokeLinecap="round"
          strokeDasharray={400}
          strokeDashoffset={interpolate(elapsed - i * 0.15, [0, 0.6], [400, 0], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
          })}
          style={{ filter: `drop-shadow(0 0 6px ${BRAND.holo})` }}
        />
      ))}
    </Interactive.Svg>
  );
};

/**
 * Etiqueta de hormônio. Entra com back.out(2.5) e pulsa aos 4,1 s.
 */
const Node: React.FC<{
  readonly label: string;
  readonly left: number;
  readonly top: number;
  readonly inAt: number;
  readonly pulseAt: number;
}> = ({ label, left, top, inAt, pulseAt }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const seconds = frame / fps;

  const enter = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: backOut(2.5) } as const;
  const opacity = interpolate(seconds - inAt, [0, 0.25], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const scaleIn = interpolate(seconds - inAt, [0, 0.25], [0.3, 1], enter);
  const pulse = 1 + yoyo(seconds - pulseAt, 0.2, 1) * 0.12;

  return (
    <Interactive.Div
      name={`Nó ${label}`}
      style={{
        position: 'absolute',
        left,
        top,
        fontWeight: 800,
        fontSize: 34,
        letterSpacing: 3,
        padding: '10px 18px',
        border: `3px solid ${BRAND.holo}`,
        borderRadius: 14,
        background: 'rgba(0,30,40,.9)',
        boxShadow: '0 0 24px rgba(95,246,255,.6)',
        opacity,
        transform: `scale(${scaleIn * pulse})`,
      }}
    >
      {label}
    </Interactive.Div>
  );
};

/**
 * Painel holográfico. Entrada em "varredura de CRT" (scaleY 0.04 → 1, expo.out),
 * seguida de um flicker de 4 repetições.
 */
export const Holo: React.FC<{ readonly fontFamily: string; readonly startSeconds: number }> = ({
  fontFamily,
  startSeconds,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const elapsed = frame / fps - startSeconds;

  const open = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: expoOut } as const;
  const scaleY = interpolate(elapsed, [0, 0.28], [0.04, 1], open);
  const openOpacity = interpolate(elapsed, [0, 0.28], [0, 1], open);
  // flicker: opacity 0.35→1, 0.05 s, repeat:4 + yoyo = 5 trechos alternados.
  // Como o número de trechos é ímpar, o último sobe e termina em 1 — por isso
  // o valor fora da janela é 1, e não o 0.35 inicial.
  const flicker = flickerAt(elapsed - 0.3);

  return (
    <Interactive.Div
      name="Painel holográfico"
      style={{
        position: 'absolute',
        left: 90,
        width: 900,
        top: 1130,
        height: 380,
        zIndex: 5,
        border: '2px solid rgba(95,246,255,.75)',
        borderRadius: 22,
        background:
          'radial-gradient(ellipse at 50% 100%, rgba(95,246,255,.30), rgba(0,14,22,.93) 70%)',
        boxShadow: '0 0 40px rgba(95,246,255,.45), inset 0 0 50px rgba(95,246,255,.25)',
        overflow: 'hidden',
        fontFamily,
      }}
    >
      <div
        style={{
          position: 'absolute',
          inset: 0,
          color: BRAND.holoText,
          textShadow: `0 0 10px ${BRAND.holo}, 0 0 24px rgba(95,246,255,.5)`,
          opacity: openOpacity * flicker,
          transform: `scaleY(${scaleY})`,
        }}
      >
        <Triangle startSeconds={startSeconds + 0.1} />
        <Node label="GLP-1" left={380} top={20} inAt={0.2} pulseAt={4.1} />
        <Node label="GIP" left={200} top={300} inAt={0.45} pulseAt={4.35} />
        <Node label="GLUCAGON" left={520} top={300} inAt={0.7} pulseAt={4.6} />
      </div>
      <Scanlines startSeconds={startSeconds} />
      <Corners />
    </Interactive.Div>
  );
};
