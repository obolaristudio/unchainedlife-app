/**
 * Tokens da Obolari Academy, copiados de brand/paleta.md e de
 * videos/retatrutida/base.css. Não inventar valores aqui.
 */
export const BRAND = {
  lime: '#CBEF4B',
  ink: '#141414',
  stage: '#0E0E0E',
  paper: '#F2EFE6',
  red: '#E53935',
  /** Ciano do holograma — é do estilo "holo", não da paleta base da marca. */
  holo: '#5FF6FF',
  holoText: '#F0FEFF',
} as const;

/** 9:16 vertical, o formato dos Reels. */
export const VIDEO = {
  width: 1080,
  height: 1920,
  fps: 30,
} as const;

/**
 * Recorte reproduzido: a abertura do Reel de retatrutida (cena h0 + holo H1),
 * que no original vai de 0 s a 7,8 s dentro de um vídeo de 84,5 s.
 */
export const OPENING_SECONDS = 7.8;
