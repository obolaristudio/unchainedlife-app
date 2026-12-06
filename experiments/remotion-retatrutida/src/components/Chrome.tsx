import { Interactive } from 'remotion';
import { BRAND } from '../brand';

/**
 * Moldura verde-limão + barra do topo + rodapé de aviso.
 * É a assinatura que aparece em todo vídeo da série (brand/paleta.md).
 * Nada aqui é animado, então nenhum componente assina useCurrentFrame().
 */

export const Frame: React.FC = () => (
  <Interactive.Div
    name="Moldura da marca"
    style={{
      position: 'absolute',
      inset: 26,
      zIndex: 9,
      border: `4px solid ${BRAND.lime}`,
      borderRadius: 34,
      boxShadow: `0 0 0 40px ${BRAND.stage}`,
    }}
  />
);

export const TopTag: React.FC<{ readonly serie: string }> = ({ serie }) => (
  <Interactive.Div
    name="Barra do topo"
    style={{
      position: 'absolute',
      top: 80,
      left: 0,
      right: 0,
      zIndex: 9,
      display: 'flex',
      justifyContent: 'center',
      alignItems: 'center',
      gap: 16,
      fontWeight: 700,
      fontSize: 26,
      letterSpacing: 8,
    }}
  >
    <span
      style={{
        width: 18,
        height: 18,
        borderRadius: '50%',
        background: BRAND.lime,
        boxShadow: `0 0 14px ${BRAND.lime}`,
      }}
    />
    OBOLARI ACADEMY
    <span style={{ color: BRAND.lime }}>· {serie}</span>
  </Interactive.Div>
);

export const Foot: React.FC = () => (
  <Interactive.Div
    name="Aviso do rodapé"
    style={{
      position: 'absolute',
      top: 1800,
      left: 0,
      right: 0,
      zIndex: 9,
      textAlign: 'center',
      fontWeight: 700,
      fontSize: 20,
      letterSpacing: 2,
      color: 'rgba(255,255,255,.75)',
    }}
  >
    CONTEÚDO EDUCATIVO · NÃO É RECOMENDAÇÃO DE USO · NÃO SE AUTOMEDIQUE
  </Interactive.Div>
);
