import { AbsoluteFill } from 'remotion';
import { loadFont as loadBricolage } from '@remotion/google-fonts/BricolageGrotesque';
import { BRAND } from './brand';
import { Foot, Frame, TopTag } from './components/Chrome';
import { Headline } from './components/Headline';
import { Holo } from './components/Holo';
import { Captions, Flash, OPENING_WORDS } from './components/Captions';

const { fontFamily } = loadBricolage('normal', { weights: ['700', '800'], subsets: ['latin'] });

/**
 * Abertura do Reel "retatrutida" (0 – 7,8 s do original de 84,5 s),
 * reconstruída em Remotion a partir de videos/retatrutida/{base.css,gen.py}.
 *
 * Diferença conhecida em relação ao original: o vídeo de fundo (selfie do
 * Maxwell, `assets/bg.mp4`) não está no repositório, então o fundo aqui é a
 * cor de palco chapada. As sombras de topo e rodapé do original existiam para
 * dar contraste sobre essa imagem; sem ela, não fazem sentido e ficaram de fora.
 */
export const RetatrutidaOpening: React.FC = () => (
  <AbsoluteFill style={{ background: BRAND.stage, color: '#fff', fontFamily }}>
    <Holo fontFamily={fontFamily} startSeconds={0} />
    <Headline fontFamily={fontFamily} />
    <Captions words={OPENING_WORDS} fontFamily={fontFamily} />
    <Flash />
    <Frame />
    <TopTag serie="PEPTÍDEOS" />
    <Foot />
  </AbsoluteFill>
);
