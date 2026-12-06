import { Interactive, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { BRAND } from '../brand';
import { power3Out } from '../easing';

/**
 * Título da cena. Reproduz, no original:
 *   tl.fromTo("#h0 .m", {y:30, opacity:0, scale:1.15},
 *                       {y:0, opacity:1, scale:1, duration:0.3, ease:"power3.out"}, 0)
 * power3.out é reimplementado em easing.ts, não aproximado por bezier.
 */
export const Headline: React.FC<{
  readonly fontFamily: string;
  readonly startSeconds?: number;
}> = ({ fontFamily, startSeconds = 0 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const t = frame - startSeconds * fps;
  const range: [number, number] = [0, 0.3 * fps];
  const eased = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: power3Out } as const;

  const opacity = interpolate(t, range, [0, 1], eased);
  const y = interpolate(t, range, [30, 0], eased);
  const scale = interpolate(t, range, [1.15, 1], eased);

  return (
    <Interactive.Div
      name="Título da cena"
      style={{
        position: 'absolute',
        left: 40,
        right: 40,
        top: 150,
        height: 260,
        zIndex: 6,
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        textAlign: 'center',
        fontFamily,
      }}
    >
      <div
        style={{
          fontWeight: 800,
          fontSize: 78,
          lineHeight: 1,
          letterSpacing: -2,
          opacity,
          transform: `translateY(${y}px) scale(${scale})`,
        }}
      >
        1 peptídeo,
        <br />
        <span style={{ color: BRAND.lime }}>3 hormônios</span> 🧬
      </div>
      <div style={{ fontWeight: 700, fontSize: 40, color: BRAND.paper, marginTop: 8 }}>
        agindo ao mesmo tempo
      </div>
    </Interactive.Div>
  );
};
