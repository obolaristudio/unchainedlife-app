/**
 * Seção de transparência de pré-lançamento.
 *
 * Substituiu a antiga SocialProof, que trazia 4 métricas e 3 depoimentos
 * inventados ("87% de taxa de sucesso", "5.000+ vidas transformadas") num
 * produto que nunca lançou. Ver PRODUCT.md › Evidence on Hand.
 *
 * REGRA: nada aqui pode afirmar resultado, quantidade de usuários ou
 * eficácia enquanto não existir medição real.
 */

/**
 * Palavra do fundador. Enquanto `text` estiver vazio o bloco não renderiza,
 * então a página continua honesta e completa sem ele.
 *
 * Para publicar: preencha com texto seu, de verdade. Não gere este conteúdo.
 */
const founder: { name: string; role: string; text: string } = {
  name: '',
  role: '',
  text: '',
};

const facts = [
  {
    term: 'O que existe hoje',
    detail:
      'Uma lista de espera. O app — o apoio com IA, a comunidade anônima e a trilha de 90 dias — ainda está sendo construído.',
  },
  {
    term: 'O que pedimos de você',
    detail:
      'Seu e-mail. Nada além disso: sem nome, sem telefone, sem cadastro, sem login por rede social.',
  },
  {
    term: 'O que fazemos com ele',
    detail:
      'Avisamos quando o app abrir, e você entra antes do público. Não repassamos seu e-mail a ninguém.',
  },
];

export default function Transparency() {
  const hasFounderWord = founder.text.trim().length > 0;

  return (
    <section className="bg-white py-24">
      <div className="mx-auto max-w-3xl px-4 sm:px-6 lg:px-8">
        <h2 className="text-4xl font-bold leading-tight text-purple-950 sm:text-5xl">
          Ainda não lançamos. E não vamos fingir que sim.
        </h2>

        <p className="mt-6 text-lg leading-relaxed text-purple-950/75">
          Quem procura ajuda para sair da pornografia já ouviu promessa de
          resultado garantido antes, e quase sempre de alguém vendendo alguma
          coisa. Por isso não existe nesta página nenhuma estatística de
          sucesso, nenhum depoimento e nenhuma contagem de vidas transformadas.
          Não temos esses números — e preferimos a sua desconfiança a um número
          inventado.
        </p>

        <dl className="mt-16 border-y border-purple-950/10">
          {facts.map((fact) => (
            <div
              key={fact.term}
              className="border-b border-purple-950/10 py-6 last:border-b-0 sm:flex sm:gap-10"
            >
              <dt className="shrink-0 font-semibold text-purple-950 sm:w-56">
                {fact.term}
              </dt>
              <dd className="mt-2 leading-relaxed text-purple-950/75 sm:mt-0">
                {fact.detail}
              </dd>
            </div>
          ))}
        </dl>

        {hasFounderWord && (
          <figure className="mt-16 border-l-2 border-purple-700 pl-6">
            <blockquote className="text-lg leading-relaxed text-purple-950/85">
              {founder.text}
            </blockquote>
            <figcaption className="mt-4 text-sm text-purple-950/60">
              <span className="font-semibold text-purple-950">
                {founder.name}
              </span>
              {founder.role && <span> · {founder.role}</span>}
            </figcaption>
          </figure>
        )}
      </div>
    </section>
  );
}
