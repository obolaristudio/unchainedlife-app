import { Composition } from 'remotion';
import { RetatrutidaOpening } from './RetatrutidaOpening';
import { OPENING_SECONDS, VIDEO } from './brand';

export const RemotionRoot: React.FC = () => (
  <Composition
    id="RetatrutidaOpening"
    component={RetatrutidaOpening}
    durationInFrames={Math.round(OPENING_SECONDS * VIDEO.fps)}
    fps={VIDEO.fps}
    width={VIDEO.width}
    height={VIDEO.height}
  />
);
