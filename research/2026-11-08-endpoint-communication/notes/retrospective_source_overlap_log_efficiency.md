# Retrospective source overlap gives a logarithmic efficiency criterion

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`.
Abbreviation: RLE.
Status: **auxiliary exact finite-alpha criterion; independent audit
requested.** No efficient source protocol satisfying its contradictory
regime is constructed.

TSF supplies alpha-LINEAR raw own errors for the true two-source
population. This note combines those paid errors with the exact sharp
same-time modulus. The coupling is a retrospective analytic
subcoupling through free endpoints. It is not a coadapted control of
the physical pair and is not the dynamic expected-log-distance
protocol tested in TSL.

## 1. Exact normalization and actual measures

Use TSF's one actual TSC law and its genuine ordered two-source
records, at first time `s in [0,1]` and age `u in [1,2]`. Both tags
are evaluated at the SAME terminal time `t=s+u`. Let their actual
second-POST endpoints be Z_i and their free comparison endpoints be
Y_i. Keep all birth histories and marks in the record.

The raw field, with the physical spatial-reflection convention,
retains MRP1.1's exact same-time modulus:

    |U_alpha(t,z_1)-U_alpha(t,z_0)|<=d_k(z_1,z_0)^alpha,
    d_k(z_1,z_0)=|v_1-v_0|+|x_1-x_0|^(1/(1+sigma)).       (RLE1)

The constant in RLE1 is ONE. The separate STE spacetime factor
`1+C alpha` is not needed, since the two terminal times are matched.
Spatial reflection does not change d_k.

Let `Lambda_i^alpha` be the finite measure of complete two-source
records with tag i, including ds du. Its free output density at fixed
s,u is `p_i^free(s,u,y)`. The normalization is the one in TSF: total
mass of Lambda_i is the original fixed tag mass pi_i.

TSF's raw range debit and true two-POST estimate give

    sum_(i=0,1) int |U_alpha(s+u,Z_i)-i|dLambda_i^alpha
                                      <=alpha B_alpha,
    B_alpha<=C_H                                             (RLE2)

for fixed H. This is an absolute raw own error, not merely a signed
mean. The bound follows from the clipped error and the actual
received range envelope. The alpha-linear rate is essential below.

## 2. A retrospective subcoupling with dominated marginals

At each s,u let

    m_alpha(s,u,y)=min(p_0^free(s,u,y),p_1^free(s,u,y)).

Disintegrate each actual record measure conditional on its free
endpoint y. Pair these two conditional probability kernels against
`m_alpha(s,u,y)dy ds du`. This defines a finite joint measure Pi_alpha
on two full records, with common s,u and common FREE endpoint

    Y_0=Y_1=:Y.

Its total mass and marginal domination are

    m_alpha=Pi_alpha(total)>=c_H>0,
    (Pi_alpha)_i<=Lambda_i^alpha.                         (RLE3)

The inequality of measures is exact: the overlap density is at most
each free marginal density. Consequently every nonnegative actual
record cost paid under Lambda_i is paid under the corresponding
subcoupled marginal as well.

This does not make Pi_alpha a conservative actual coupled evolution.
Conditioning on a terminal free endpoint is anticipative. No original
characteristic is asserted in its joint filtration. We use only its
dominated marginal integrals and the common endpoint/time geometry.

## 3. The exact finite-alpha inequality

Choose `0<beta<min(1,sigma)` and then `0<alpha<beta`. Define

    D_beta(alpha)=int d_k(Z_1,Z_0)^beta dPi_alpha.           (RLE4)

Pointwise,

    1<=|1-U_alpha(t,Z_1)|+|U_alpha(t,Z_0)|
                                   +d_k(Z_1,Z_0)^alpha.

Integrating, using RLE2--3, and applying Jensen to the CONCAVE power
`x -> x^(alpha/beta)` under `Pi_alpha/m_alpha` gives

    m_alpha-alpha B_alpha
       <=int d_k(Z_1,Z_0)^alpha dPi_alpha
       <=m_alpha^(1-alpha/beta)D_beta(alpha)^(alpha/beta).
                                                               (RLE5)

The second inequality has this direction because alpha/beta<1.
Neither an unobserved velocity carrier nor a common physical source
law for a newly constructed pair is used.

Whenever alpha B_alpha<m_alpha, an equivalent lower bound is

    D_beta(alpha)>=m_alpha
                 [1-alpha B_alpha/m_alpha]^(beta/alpha).
                                                               (RLE6)

For example, `log(1-z)>=-z/(1-z)` gives the useful uniform version

    D_beta(alpha)>=m_alpha
             exp[-beta B_alpha/(m_alpha-alpha B_alpha)]. (RLE7)

Thus a positive overlap mass and a uniformly alpha-linear native
error prevent this moment from tending to zero. For a convergent
subsequence with `m_alpha->m>0` and `D_beta(alpha)->D<m`, RLE5 implies

    liminf B_alpha >= (m/beta)log(m/D).                    (RLE8)

If D=0, the right side is infinite, equivalently RLE7 rules out that
case when B_alpha is bounded. More generally, one may first take the
native alpha limit at a FIXED protocol parameter and then vary that
parameter. A contradiction requires an overlap/error/displacement
regime that violates RLE8; weak closeness alone is not such a regime.

## 4. The common free endpoint bounds the paired distance

The function d_k is a metric: the fractional power in its spatial
part is subadditive. Since beta<=1, RLE3 gives

    D_beta(alpha)
       <=int [d_k(Z_0,Y)^beta+d_k(Z_1,Y)^beta]dPi_alpha
       <=sum_i int d_k(Z_i,Y_i)^beta dLambda_i^alpha.      (RLE9)

This estimate uses the actual deviations from the same records'
free forecasts. For the ordinary TSF future those deviations are
the accumulated physical velocity increments and their transport
integrals; the terminal second source mark cancels in that difference.
The actual stable moment estimate gives a bound of order
`u^(beta/sigma)` at age u, but at the fixed ages [1,2] it does not
make D_beta small enough to contradict RLE8.

For comparison, censoring every unselected background outer jump at
cutoff rho produces a genuine bounded survival-likelihood comparison
on a fixed time block. Its retained core displacement tends to zero
with rho. The available native error constant, however, grows like
`exp(C rho^(-sigma))`; its logarithmic distance improvement grows
only like `log(1/rho)`. That known estimate fails the efficiency test
in RLE8. No uniform trace bound is claimed from this censoring.

In particular, replacing the alpha-linear bound in RLE2 by an
`O(sqrt(alpha))` decoder estimate would make B_alpha diverge and
remove this conclusion. The weaker physical decoder estimate cannot
be inserted without its actual rate.

## 5. Provenance and the next concrete target

TSL, `actual_two_source_log_distance_ledger.md`, was reread for this
comparison. It derives a stopped generator formula for a COADAPTED
focus/merge protocol and proves expansion for a specified short-clock
iteration, retaining complementary jumps. RLE neither changes that
verdict nor proposes a different joint characteristic. Its analytic
subcoupling is used only to combine the already existing free overlap
with the native raw field modulus.

The concrete opportunity is now quantitative: construct a genuine
source comparison for which the marginal raw error coefficient grows
more slowly than `(m/beta)log(m/D_beta)`, or prove a different signed
TSF trace estimate. Censoring only favorable even pairs is one test;
it must retain the remaining pairs and their true forecast effect.
The original unrestricted target is still unresolved.

Frozen inputs: TSF `df02722e5b0d204c4f8293b20a1d6e918068852d`;
MRP `24bf43568433987c8b6f000bae1ca60d227d8b25`;
AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`;
TSL `ecf851df063de98e7022913d358dbe2d0f056804`.
