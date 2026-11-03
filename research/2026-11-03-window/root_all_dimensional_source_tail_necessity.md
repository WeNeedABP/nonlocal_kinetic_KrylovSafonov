# Source-tail transfer is sharp in each fixed dimension

Date: 2026-11-03. Author: /root.
Status: complete auxiliary extension; independent audit requested.
This companion removes the scalar limitation from STT/NST's necessity
calibration. It does not change the original Holder target or supply
a favorable absolute current sign.

## DNT1. Precise conclusion and exact predecessors

Fix ANY d>=1, 0<sigma<2 and a genuine fixed finite source probability
law Gamma on R^d with density bounded by C_Gamma |w|^(-d-sigma).
Retain its positive constant source rate lambda0 and all CST/NST
original-law, immutable-label, seed, source POSTfuture, positive-copy
rectangle and signed spatial-cutoff conventions.

NST proves in every dimension that

    r Gamma{|W|>r} ->0

is sufficient for universal fixed-positive-copy linear-age current
transfer. We prove here that it is also necessary at EACH FIXED
dimension, for this particular Gamma. One need not replace a
higher-dimensional Gamma by a scalar channel or choose its direction.

The countercalibration is a constant isotropic stable physical row
large enough to contain lambda0 Gamma, with two translated spatial
initial laws and zero initial velocity. It can equally be realized
with fixed smooth compact initial phase densities, described below.
There is no assertion of a counterexample to the target equation.

Exact predecessors read in full:

- STT, root_sharp_source_tail_current_transfer_criterion.md,
  34346b4d80a03224996ecd5e4827865aa3540617, with its independent audit
  66488afbc8ae99c5b030b97a0093564c10e70390.
- NST, alternative_noneven_source_tail_current_criterion.md,
  a4c3740a7ce686928b5b23b52fee44c7bbeec7ea.
- CST, alternative_centered_source_age_spatial_current_transfer.md,
  884c5052649665bcac71244547ff76267aeabbb1.

The key new observation is that the two-anchor posterior has a
positive-definite translation Fisher matrix in EVERY spatial direction,
including directions perpendicular to the anchor separation.

## DNT2. Stable density inputs, with a direct derivative reconstruction

Let g_a^(n) denote the isotropic stable density on R^n with Fourier
transform exp(-a |xi|^sigma), a>0. For a in a fixed positive compact
interval,

    c(1+|x|)^(-n-sigma) <= g_a^(n)(x)
                                <= C(1+|x|)^(-n-sigma).       (DNT1)

Primary source checked directly: K. Bogdan and T. Grzywny,
*Heat kernel of fractional Laplacian in cones*, Colloquium
Mathematicum118(2) (2010),365–377, DOI10.4064/cm118-2-1,
equations(2)–(5), printed p367–368:
https://www.impan.pl/shop/en/publication/transaction/download/product/88050.
Only its whole-space density bound and normalization are used here;
no killed-domain estimate is imported.

Here is a self-contained way to obtain the derivative bounds needed
below from that density input. A positive sigma/2-stable subordinator
S_a has Laplace transform E exp(-r S_a)=exp(-a r^(sigma/2)).
It can be constructed from the positive Levy density proportional
to u^(-1-sigma/2)du; the Laplace exponent follows by the change of
variable ru in its Levy integral. Mixing the heat density with S_a
therefore gives g_a^(n), by its Fourier transform:

    g_a^(n)(x)=E[(4 pi S_a)^(-n/2)exp(-|x|^2/(4S_a))].

All inverse moments of S_a are finite, by

    E S_a^(-q)=Gamma(q)^(-1)
               int_0^infinity r^(q-1)exp(-a r^(sigma/2))dr.

Thus differentiation under this mixture is legitimate. Radial
evaluation in dimensions n+2 and n+4 gives EXACTLY

    partial_i g_a^(n)(x)=-2 pi x_i g_a^(n+2)(|x|),

    partial_ij g_a^(n)(x)
       =-2 pi delta_ij g_a^(n+2)(|x|)
                     +4 pi^2 x_i x_j g_a^(n+4)(|x|).       (DNT2)

Together with DNT1 these imply

    |grad g_a^(n)| <=C(1+|x|)^(-n-sigma-1),
    |D^2 g_a^(n)|<=C(1+|x|)^(-n-sigma-2),                 (DNT3)

uniformly on the same compact a interval. In particular the relative
score tends to zero as |x| tends to infinity, and derivatives through
order two have uniformly bounded L1 norms.

The same estimates, with shifted constants, hold for
h_theta=g_a^(d)*nu_theta when nu_theta is a compactly supported
probability measure in a fixed ball. All facts below are uniform
on a compact parameter family for which nu_theta varies weakly
continuously. Continuity of the densities and their derivatives,
and their common integrable tails, follow directly from DNT1–3.

## DNT3. A general two-translate information-debit lemma

Choose a fixed nonzero vector c in R^d and put

    p_0(x)=h(x+c)/2,    p_1(x)=h(x-c)/2,
    p=p_0+p_1,         b=p_1/p,
    D(z)=int p(x)[b(x+z)-b(x)]^2 dx.                       (DNT4)

Here h is any of the positive smooth probability densities just
described. Constants below may depend on c and its fixed compact
density family.

First, b is nonconstant. If b were constant then integration forces
p_0=p_1, so h would be periodic in the nonzero direction2c.
A positive integrable function cannot have that period.

Second,

    b(x)->1/2 uniformly as |x|->infinity.                  (DNT5)

Indeed DNT3 divided by DNT1 bounds |grad log h(x)| by
C/(1+|x|). Integrating this bound on the fixed segment from x-c
to x+c makes log[h(x-c)/h(x+c)] tend uniformly to zero.
No exact stable-tail asymptotic or angular limit is required.

The Fisher matrix

    F=int p(x) grad b(x) tensor grad b(x) dx               (DNT6)

is positive definite. If u.F.u=0 for a nonzero u, positivity of p
and continuity imply u.grad b=0 everywhere. The function b is then
constant along every full line parallel to u. Sending the line
parameter to infinity and using DNT5 would give b identically1/2,
contrary to nonconstancy. This proves positivity even when u is
orthogonal to c.

The uniform derivative bounds imply a second-order expansion

    D(z)=z.F.z+O(|z|^3) as z->0.                           (DNT7)

For example Taylor expand b with its globally bounded Hessian;
its first derivative is also bounded and p has unit mass.
Thus D(z)>=c|z|^2 for small |z|.

For any z!=0, D(z)>0. Otherwise continuity gives b(x+z)=b(x)
for all x. Repeating this identity and applying DNT5 again
forces b to be constant. On each compact annulus, continuity
therefore supplies a positive minimum.

Finally, dominated convergence using0<=b<=1 gives

    D(z)->int p(x)[b(x)-1/2]^2 dx>0 as |z|->infinity.     (DNT8)

This convergence is uniform in direction and over the fixed compact
density family. To see uniformity, first discard the uniformly small
p-tail outside a large ball, then use DNT5 uniformly on that ball.
The strictly positive limit has a positive minimum over the compact
family, as does the smallest eigenvalue of F.

Combining the small, intermediate and large displacement regimes,

    c min(|z|^2,1) <=D(z)<=C min(|z|^2,1)
                       for ALL z in R^d.                 (DNT9)

The upper bound uses the bounded gradient for small z and0<=b<=1
for large z. This is the full-vector version of STT's scalar debit.

## DNT4. Actual additive realization and a smooth fixed initial law

For the basic realization take the isotropic stable velocity process
with V_0=0 and initial X_0=+c or-c, with balanced immutable labels.
Its integrated velocity and the independent isotropic stable
spatial copy combine into g_a^(d); on any fixed positive-copy
rectangle a ranges over a positive compact interval.

Mark lambda0 Gamma as a finite genuine channel of this unchanged
even full row. The constant row amplitude can be chosen large
enough because Gamma's density has the stated stable upper
domination. The residual decomposition may have a compensating
deterministic drift if Gamma is non-even. The physical TOTAL
row still has zero symmetric-truncation drift.

The genuine Mecke source formula gives EXACTLY

    P_i/lambda0=p_i*J_(eta,t),                           (DNT10)

where J_(eta,t) is NST's seeded exponential ballistic-age kernel.
No artificial postsource dynamics is substituted.

For fixed smooth compact initial phase densities, instead choose
independent smooth compact centered X_* and V_* and set
X_0=X_*+/-c, V_0=V_*, with the same immutable labels.
The fixed initial law is smooth and compact in phase. Now
h_(t,tau)=g_a^(d)*Law(X_*+tV_*); the additional convolution is
compactly supported uniformly for0<=t<=T and varies continuously.
DNT1–9 and DNT10 therefore continue to hold uniformly on the
fixed rectangle. No limiting initial Dirac is needed.

## DNT5. Refitting with a vector mean and the complete current ledger

Write Y for a draw from J_(eta,t), and use the vector truncated mean

    m_(eta,t)=E[Y1_{|Y|<=1}],
    A_eta=E min(eta^2 S^2 |W|^2,1), S unit exponential.

The compensated remainder at one lag u is

    r_(u,i)=p_i*Gamma_u-p_i+m_u.grad p_i.

The density of the rescaled mark is at most
C u^sigma |z|^(-d-sigma). For |z|<=1, DNT3 and bounded-shift
comparability pay the compensated second difference by
C |z|^2 p_i(x). For |z|>1, the elementary d-dimensional
stable-tail convolution bound

    int_{|z|>1}(1+|x-z|)^(-d-sigma)|z|^(-d-sigma)dz
                               <=C(1+|x|)^(-d-sigma)

follows by splitting into |z|>=|x|/2 and |x-z|>=|x|/2.
The small bounded-x region is immediate. Hence

    |r_(u,i)(x)|<=C u^sigma p_i(x),
    ||r_(u,i)||_1<=C E min(u^2|W|^2,1).                  (DNT11)

After averaging source ages, the remainder is relatively
O(eta^sigma) and has L1 size O(A_eta), while the common vector
mean tends uniformly to zero. As in NST13, the posterior
numerator is

    (tilde p_1-p_1)-b(tilde p-p)
       =-p m_(eta,t).grad b+r_1-b(r_0+r_1).

Thus BOTH relevant posterior refits obey

    int (tilde p+p)(B-b)^2
               <=C[|m_(eta,t)|^2+eta^sigma A_eta].       (DNT12)

The perspective identity is unchanged in R^d:

    E_tilde-E=-D_J+int tilde p(B-b)^2,
    D_J=int D(z)J_(eta,t)(dz).                          (DNT13)

DNT9 gives D_J comparable to A_eta on every positive physical-time
substrip, uniformly over the copy block; its upper bound holds
on the whole rectangle.

If the weak-first-tail criterion fails, STT's radial layer-cake
identity supplies eta_n->0 with A_(eta_n)>=c eta_n. For every
fixed L,

    sup_t |m_(eta,t)|^2
       <=2 eta^2 L^2+2 Gamma{|W|>L} A_eta.

Consequently the two refits in DNT12 are o(A_eta) along that
subsequence. This is a vector Cauchy--Schwarz estimate and
does not require symmetry of Gamma.

CST/NST's exact identity retains all FOUR actual faces:

    W_age-lambda0 W
       =B_w(d_eta)+eta^(-1)int w d_eta
                          +lambda0 eta^(-1)int w R_eta.

The faces are O(lambda0 A_eta), the reaction debit has size
lambda0 A_eta/eta, and both refits are lower order on the
tail-failure subsequence. Thus

    c lambda0 A_eta/eta
       <=lambda0 W-W_age
       <=C lambda0 A_eta/eta                              (DNT14)

there, for all sufficiently small terms of the subsequence.
The equilibrium seed, the positive-copy cutoff order and the
true source POSTfuture are unchanged.

For an EVEN Gamma the truncated mean is identically zero.
The same proof then gives DNT14 for ALL sufficiently small eta,
extending STT's stronger even-source comparison to every d.

For a general non-even Gamma the subsequence qualification is
essential: a common deterministic drift can cancel the leading
second-order debit against refitting. NST's warning is retained.

## Conclusion

For each fixed dimension and each genuine fixed channel Gamma,
the weak first-tail condition is exactly the universal fixed-copy
current-transfer criterion. Its necessity is witnessed by the
actual full stable law and may use one fixed smooth compact
initial phase density. This is a statement about the auxiliary
source-age transfer; it is not an estimate for a classical
solution's Holder seminorm or an absolute favorable EWR sign.
