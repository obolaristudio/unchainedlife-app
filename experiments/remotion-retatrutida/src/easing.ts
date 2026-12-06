/**
 * Equivalentes exatos das curvas do GSAP usadas em videos/retatrutida/gen.py.
 * Reimplementadas como funções porque interpolate() aceita qualquer (t)=>number,
 * o que é mais fiel que aproximar por cubic-bezier.
 */

/** GSAP "power3.out" */
export const power3Out = (t: number): number => 1 - Math.pow(1 - t, 3);

/** GSAP "expo.out" */
export const expoOut = (t: number): number => (t === 1 ? 1 : 1 - Math.pow(2, -10 * t));

/** GSAP "back.out(s)" — o overshoot. Padrão do GSAP é s = 1.70158. */
export const backOut =
  (s = 1.70158) =>
  (t: number): number => {
    const u = t - 1;
    return 1 + (s + 1) * u * u * u + s * u * u;
  };

/**
 * Posição dentro de um ciclo yoyo do GSAP: sobe de 0 a 1 e volta.
 * `cycles` conta quantas idas-e-voltas completas acontecem (repeat/2 + 1).
 */
export const yoyo = (elapsed: number, duration: number, cycles: number): number => {
  if (elapsed <= 0) return 0;
  const total = duration * 2 * cycles;
  if (elapsed >= total) return 0;
  const phase = (elapsed % (duration * 2)) / duration;
  return phase <= 1 ? phase : 2 - phase;
};
