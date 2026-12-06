import { Interactive, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { BRAND } from '../brand';

export type Word = {
  /** A palavra. */
  readonly w: string;
  /** Segundo em que ela acende. */
  readonly s: number;
  /** Palavra-chave: pinta de verde-limão. */
  readonly key?: boolean;
};

/**
 * ATENÇÃO — na produção real estes tempos NÃO são escritos à mão.
 * gen.py lê `vwords.json`, que vem da transcrição da narração do Maxwell, e
 * agrupa as palavras de 3 em 3 ou na pontuação. Esse arquivo não está no
 * repositório, então aqui vai uma frase da própria cena, cronometrada à mão,
 * só para exercitar o componente.
 */
export const OPENING_WORDS: readonly Word[] = [
  { w: 'Um', s: 1.1 },
  { w: 'peptídeo', s: 1.35, key: true },
  { w: 'que', s: 1.95 },
  { w: 'age', s: 2.15 },
  { w: 'em', s: 2.45 },
  { w: 'três', s: 2.6, key: true },
  { w: 'hormônios', s: 2.95, key: true },
  { w: 'ao', s: 3.7 },
  { w: 'mesmo', s: 3.9 },
  { w: 'tempo.', s: 4.25 },
];

/**
 * Legenda queimada no vídeo. Original:
 *   tl.fromTo(palavra, {opacity:0.25, y:8}, {opacity:1, y:0, duration:0.12}, s)
 */
export const Captions: React.FC<{
  readonly words: readonly Word[];
  readonly fontFamily: string;
}> = ({ words, fontFamily }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const seconds = frame / fps;

  return (
    <Interactive.Div
      name="Legenda"
      style={{
        position: 'absolute',
        left: 60,
        right: 60,
        top: 1560,
        zIndex: 6,
        textAlign: 'center',
        fontWeight: 800,
        fontSize: 60,
        lineHeight: 1.1,
        letterSpacing: -1,
        textShadow: '0 4px 18px rgba(0,0,0,.8)',
        fontFamily,
      }}
    >
      {words.map((word) => {
        const t = seconds - word.s;
        const bounds = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
        return (
          <span
            key={`${word.w}-${word.s}`}
            style={{
              display: 'inline-block',
              marginRight: '0.28em',
              color: word.key ? BRAND.lime : undefined,
              opacity: interpolate(t, [0, 0.12], [0.25, 1], bounds),
              transform: `translateY(${interpolate(t, [0, 0.12], [8, 0], bounds)}px)`,
            }}
          >
            {word.w}
          </span>
        );
      })}
    </Interactive.Div>
  );
};

/** Flash de abertura: opacity 0.5 → 0 em 0.3 s. */
export const Flash: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  return (
    <div
      style={{
        position: 'absolute',
        inset: 0,
        zIndex: 8,
        background: '#BFFBFF',
        pointerEvents: 'none',
        opacity: interpolate(frame, [0, 0.3 * fps], [0.5, 0], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        }),
      }}
    />
  );
};
