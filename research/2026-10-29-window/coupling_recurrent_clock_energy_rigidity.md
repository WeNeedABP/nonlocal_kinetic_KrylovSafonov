# Small full jump energy excludes a sharp tag on the recurrent scalar calibration

Date: 2026-10-29. Author: `/root/coupling`.
Status: complete auxiliary lemma and fixed-coefficient application;
independent audit requested. This is not the unrestricted Holder proof.

The stable product-source clock countertest PCK shows that a fresh
independent receiving velocity need not give finite collision clocks.
The result below explains a separate obstruction to turning that
countertest into a sharp classical failure: its paid phase-density
lower bound and two inexpensive velocity moment tests rule out
simultaneously vanishing color deficit and full jump energy.

## ECR1. Abstract local statement

Fix d=1 and 0<sigma<2. Write

    L_n u(t,x,v)=PV int [u(t,x,v+w)-u(t,x,v)]
                              k_n(t,x,v,w)|w|^(-1-sigma)dw,
    Gamma_n(u)=int |u(t,x,v+w)-u(t,x,v)|^2
                              k_n(t,x,v,w)|w|^(-1-sigma)dw,

with increment-even multipliers lambda<=k_n<=Lambda. A different fixed
positive stable normalization is absorbed into these constants.
Let D=J times U be a bounded connected open spacetime rectangle.
For each n let P_n be an actual kinetic law with phase occupation
measure mu_n(dt dx dv)=dt Law_(P_n)(X_t,V_t)(dx dv), and let u_n be
classical fields satisfying, on D times R,

    partial_t u_n+v partial_x u_n+L_n u_n=h_n.       (ECR1.1)

The sign convention is the backward equation along X'=V. A simultaneous
time/transport reversal gives the same argument. Assume:

1. For each compact velocity interval B, the u_n are uniformly bounded
   on D times B. All pairings below are legitimate with the full
   receiving tail. For example, ordinary local classical regularity
   and a finite weighted velocity L1 norm suffice for the scalar
   application proved below.

2. On one bounded velocity interval S of positive length,

       mu_n >= c_D dt dx dv on D times S,             (ECR1.2)

   with c_D>0 independent of n, and

       E_n:=int_(J times R^2) Gamma_n(u_n)dmu_n ->0.  (ECR1.3)

   It is enough to integrate the energy over departures in D times S;
   its receiving integral must remain the full integral on R.

3. There are two fixed nonnegative smooth compactly supported velocity
   probability densities psi_1,psi_2, with supp psi_1 contained in S,
   and distinct means

       b_j=int v psi_j(v)dv,       b_1!=b_2.

   Put omega(v)=(1+|v|)^(-1-sigma). The exact velocity transposes
   G_(n,j)=L_n^* psi_j are functions satisfying

       int_R G_(n,j)(t,x,v)dv=0,
       ess sup_(n,t,x in D) int_R |G_(n,j)|^2/omega dv <infinity,
       int psi_j L_n u_n dv=int u_n G_(n,j)dv.        (ECR1.4)

   These are explicit additional hypotheses, not consequences of
   increment evenness. Suppose also

       ||int psi_j(v)h_n(t,x,v)dv||_(L2(D))->0.       (ECR1.5)

Then every subsequence has a further subsequence and one real constant
c such that, for every D_0 compactly contained in D and bounded B,

       u_n ->c strongly in L2(D_0 times B).           (ECR1.6)

If, in addition, the mu_n have uniformly integrable densities on compact
phase boxes, the same convergence holds in L1(mu_n) on each such box.
Consequently the following extra hypotheses are incompatible:

- initial tags I_n in {0,1};
- a fixed box K=D_0 times B on which both tagged occupations have
  masses at least m_*>0;
- int_K |u_n-I_n|dmu_n ->0, with the tag included in this notation.

No Markov property, collision clock, stationary unknown, or change of
law is used by this lemma.

## ECR2. The full energy pays all receiving velocities

Define m_n(t,x)=int psi_1(v)u_n(t,x,v)dv. For v in the bounded S,

    |v'-v|^(-1-sigma)>=c_S omega(v').

Use (ECR1.2), the original lower stable bound, psi_1<=||psi_1||_infinity
1_S, and Jensen's inequality in v. This gives

    int_D int_R omega(v') |u_n(t,x,v')-m_n(t,x)|^2 dv' dt dx
                                                  <=C E_n. (ECR2.1)

In particular the entire receiving tail has already been paid. There
is no truncation error involving values of u_n at large velocities.
Since omega is integrable and m_n is uniformly bounded, (ECR2.1)
also supplies the spacetime-integrated weighted velocity L1 bound.

Set

    e_(0,j)=int psi_j(v)(u_n-m_n)dv,
    e_(1,j)=int v psi_j(v)(u_n-m_n)dv,
    e_(2,j)=int G_(n,j)(t,x,v)(u_n-m_n)dv.

Weighted Cauchy--Schwarz, compact support of psi_j, and (ECR1.4) show

    ||e_(0,j)||_2+||e_(1,j)||_2+||e_(2,j)||_2
                                                <=C sqrt(E_n). (ECR2.2)

Here and below the L2 norms of spacetime functions are on D. In the
third expression, int G_(n,j)=0 removes m_n exactly. This is why a
generic unproved adjoint symmetry cannot replace (ECR1.4).

## ECR3. Two different velocities control both spacetime derivatives

Integrate the classical equation against psi_j and use its exact
transpose pairing. In distributions on D,

    (partial_t+b_j partial_x)m_n
       =-partial_t e_(0,j)-partial_x e_(1,j)-e_(2,j)
                                      +int psi_j h_n dv. (ECR3.1)

The right side tends to zero in H^(-1)(D), where H^(-1)(D) is the
dual of H_0^1(D). Since b_1!=b_2, invert the fixed two by two matrix
with rows (1,b_j). It follows that

    partial_t m_n ->0 and partial_x m_n ->0 in H^(-1)(D). (ECR3.2)

The m_n are uniformly bounded in L2(D). A weakly convergent subsequence
has a distributional limit with both derivatives zero, hence one
constant c because D is connected.

For completeness, the upgrade to strong local convergence needs no
unquoted compactness estimate. Choose chi in C_c^infinity(D) and put
g_n=chi(m_n-c), extended by zero to R^2. Any compactly supported,
bounded L2 sequence converging weakly to zero converges strongly in
H^(-1)(R^2): on a bounded Fourier ball use pointwise Fourier convergence
and its common bound from the fixed support; outside that ball use
(1+|xi|^2)^(-1)<=R^(-2) and Plancherel. This applies to g_n and to
(partial_l chi)(m_n-c). Multiplication by chi maps H^(-1)(D) boundedly
into H^(-1)(R^2), so (ECR3.2) gives

    g_n ->0,       partial_l g_n ->0 in H^(-1)(R^2), l=1,2.

With the standard inhomogeneous Fourier norm,

    ||g_n||_2^2=||g_n||_(H^-1)^2
                        +sum_l ||partial_l g_n||_(H^-1)^2.

Thus m_n->c strongly in L2 locally on D. Combining this with (ECR2.1)
proves (ECR1.6), since omega is bounded below on each bounded B.

## ECR4. Occupation transfer and the two-tag contradiction

Write mu_n=r_n dt dx dv on a fixed compact phase box K. Uniform
integrability of r_n, uniform boundedness of u_n on K, and convergence
u_n->c in Lebesgue measure imply

    int_K |u_n-c|dmu_n ->0.                           (ECR4.1)

Indeed split into {r_n<=N} and its complement. The first integral
tends to zero by strong L2 convergence; the second is uniformly small
for large N by uniform integrability and the common local bound.

For tagged masses a_n=mu_n(K intersect {I_n=0}) and
b_n=mu_n(K intersect {I_n=1}),

    int_K |c-I_n|dmu_n=|c|a_n+|1-c|b_n
                                  >=min(a_n,b_n)>=m_*.

The triangle inequality and (ECR4.1) contradict vanishing color deficit.
The tags may be correlated with initial phase or other initial
information; only their stated occupation masses are used here.

For a single fixed actual law with absolutely continuous occupation,
uniform integrability in this argument is automatic. For a family of
laws, it must be paid uniformly; individual absolute continuity alone
would be insufficient.

## ECR5. Two valid transpose tests for the NSA scalar coefficient

Fix ONE sigma sufficiently close to two and the exact NSA coefficient

    a(x,v)=a_ang(sign(x)v/|x|^(1/p)),   p=1+sigma,
    a_ang=G/phi,                     gamma=11/4.

Use the fixed normalized generator L_sigma of NSA, so the velocity
operator is a L_sigma. The full exact sources are

- `coupling_nonlocal_adjoint_non_l2_stationary_density.md` (NSA),
  `292227a25792001eea041490b653049cc5182ca5`;
- `coupling_local_adjoint_non_l2_stationary_density.md` (ASN),
  `e0634a8be2224f59bc04179863bde509efe1697f`.

They were reread in full for the following tail regularity verification.
The translated explicit G is C1 globally, is smooth sufficiently far
out on either tail, and there has |G^(j)(z)|<=C|z|^(-gamma-j) for
every fixed j. Also G' is integrable and bounded globally. Write
H=L_sigma G. At sufficiently large |z|, differentiation under the
centered integral is valid and H'=L_sigma G': small marks stay in
the smooth tail, and on larger marks the bounded derivative G' pays
differentiation under the integral. Splitting at |w|=|z|/2 gives

    |H(z)|<=C[(2-sigma)|z|^(-1-sigma)+|z|^(-gamma-sigma)],
    |H'(z)|<=C[(2-sigma)|z|^(-1-sigma)
                                      +|z|^(-gamma-1-sigma)]. (ECR5.1)

The second bound is deliberately crude: the receiving import is
bounded using int |G'|, without claiming an extra cancellation power.
For small marks it uses G''' on the source tail. These estimates are
sufficient, since NSA chooses sigma>gamma-1.

The exact angular equation is

    phi'=-p H/z^2-gamma phi/z.

Its derivative, (ECR5.1), and phi comparable to |z|^(-gamma) show

    |phi^(j)(z)|<=C|z|^(-gamma-j), j=0,1,2,
    |a_ang^(j)(z)|<=C|z|^(-j),     j=0,1,2,           (ECR5.2)

on both sufficiently distant tails. In the phi'' estimate the
potentially largest import is |H'|/|z|^2=O(|z|^(-3-sigma)); it is
bounded by C|z|^(-gamma-2) precisely because sigma>gamma-1.

For a fixed bounded U, choose a positive velocity interval S so far
from zero that sign(x)v/|x|^(1/p) is in one of these smooth tails for
all x in U with x!=0 and v in S. For j=1,2,

    |partial_v^j a(x,v)|
       <=C |x|^(-j/p)|v/|x|^(1/p)|^(-j)
       =C |v|^(-j).                                  (ECR5.3)

Choose two distinct probability bumps psi_1,psi_2 inside S with
different means. The functions f_(x,j)(v)=a(x,v)psi_j(v) have common
compact support and uniformly bounded C2 velocity norms for x!=0.
No spatial derivative of a is used. The null axis x=0 may be assigned
any values in the original coefficient bounds; it does not enter
this Lebesgue spacetime test estimate.

The exact transpose functions are

    G_j(x,v)=L_sigma f_(x,j)(v).                       (ECR5.4)

The centered integral and the common C2 bound give a uniform bound
on every bounded velocity interval. Outside a fixed larger interval
the source f_(x,j) vanishes, and its receiving import has size at most
C(1+|v|)^(-1-sigma). Thus

    |G_j(x,v)|<=C omega(v),
    int |G_j|^2/omega dv<=C int omega dv<infinity.     (ECR5.5)

Also int G_j dv=0. To justify this last identity directly, integrate
the centered difference in v first. Its L1 norm is at most C w^2 for
|w|<=1 and C for |w|>1, by the common compact C2 bound, so Fubini is
valid and each translated second difference has integral zero.

For a classical u with the weighted velocity L1 norm, truncate the
centered operator at epsilon<|w|<R and use Fubini there. As epsilon
decreases and R increases, the compact-source side converges to
int psi_j a L_sigma u; the transpose side is dominated by C omega
and converges to int u G_j. This proves the exact last identity in
(ECR1.4). The energy bound (ECR2.1) supplies its spacetime-integrated
weighted norm for the sequence. All constants may depend on the
fixed sigma, coefficient and chosen bounded U and S; none depends on n.

## ECR6. Application to the recurrent full-stable product law

PCK is `root_product_stable_clock_countertest.md`, final source blob
`d46f609cccc8f5a9d765dbf68a9d2db7ea0aa23b`, independently audited in
`coupling_audit_product_stable_clock_countertest.md`, blob
`e18609e67772136d9051177a26eba9332d5ad76d`.

For its fixed sigma, kernel, product initial law and finite horizon,
the constructed actual laws have a common lower marginal measure

    P_t >=c exp(-Ct) q(x,v)dx dv,                     (ECR6.1)

where q is the strictly positive FST tempering of the NSA density.
On every bounded spatial interval and every compact positive velocity
interval bounded away from zero, q has a positive essential lower
bound: NSA gives q comparable to a positive power of
|x|^(1/p)+|v| times a strictly positive tempering factor there.
Hence (ECR1.2) holds for the distant S chosen in ECR5, uniformly for
any family of these constructed laws on one fixed finite horizon.

FRA, `../../finite_rank_nonlocal_adjoint_entropy_20261027a.md`, blob
`2f510031b18ab0f23d485fe1b806a6c45185c454`, applies to these EXISTING
actual scalar laws with their common finite initial beta moment and
one-factor bound. Its entropy estimate supplies uniform integrability
of their phase occupation densities on compact boxes. For one chosen
law only its absolute continuity is needed. Uniform stable moment
bounds also imply tight phase occupation on a fixed horizon.

If the tags have probabilities in [eta,1-eta] for a fixed eta>0,
choose an interior time interval J_0. Tightness permits one bounded
phase box to carry at least eta |J_0|/2 occupation from EACH tag.
Choose D a slightly larger spacetime rectangle and S as in ECR5.
ECR1--4 now forbid classical fields satisfying all of the following
on these same laws: locally uniform bounds, vanishing tested source,
vanishing full jump energy, and vanishing label deficit. A merely
finite energy bound is not enough; the conclusion uses E_n->0.

The clock countertest is therefore compatible with this explicit
energy rigidity. Its infinite collision clocks do not provide the
classical sharp family and small color-energy budget that would be
needed for the authoritative contradiction problem.

## ECR7. Exact scope and remaining obligations

The scalar coefficient already belongs to the separate full-time
CWH proper class; see the updated provenance correction
`coupling_stationary_solution_scope_erratum.md`, blob
`3957aace241e51f04f69f648c1aee1c87fd33373`. No step above invokes
stationary-solution regularity merely from an autonomous coefficient.
The point of this auxiliary proof is to identify an energy mechanism
directly, rather than infer one from that Holder conclusion.

Two explicit inputs remain unpaid for the unrestricted sharp family:

1. A common positive Lebesgue lower occupation bound on a velocity
   strip at positive ages. A product birth alone does not imply it,
   and the theorem does not assert it for arbitrary actual laws.
2. Two velocity tests with distinct means and uniformly paid exact
   transpose norms. For arbitrary measurable receiving rows their
   transposes can be distributions, and (ECR1.4) is not automatic.

Individual classical hypotheses, the PDE/source sign and the full
receiving-tail pairing must also be retained when applying this
argument to an original failure sequence. It has not been applied
to a merely continuous limiting sharp profile by assuming an
unproved classical equation. Thus the exact general Holder target
and its first-source label-exclusion bottleneck remain unresolved.
