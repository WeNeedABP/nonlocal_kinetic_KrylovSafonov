# The hierarchical passive obstruction survives the full signed clock quadrant

Date: 2026-10-27. Author: /root.
Status: complete auxiliary proof, author checked; independent audit requested.
This closes FHP4's omitted ADDITIVE current-size charge for the q-dependent
Gaussian-mixture construction. It is a FROZEN-PRIOR obstruction, not an
actual bounded-source kinetic solution or a counterexample to the target.

Complete inputs read and used in their precise scopes:

- `many_scale_passive_first_variation_obstruction_20261026b.md`,
  4cab933eb68a21f0ceec1ff1ccd7b6b34a850c75 (MPF);
- `many_scale_full_horizon_passive_obstruction_20261026b.md`,
  653720384456ed3692ba3bc63b8c25e5154eb595 (FHP);
- `binary_passive_full_rectangle_bound_20261026b.md`,
  51b0539d739d9c618ee05f22a0b23b69b049e026 (BFR);
- `canonical_full_horizon_obstruction_audit_20261026b.md`,
  8385b125ed6d28c1358726f2623b8af902fa5c21, for the distinction from CTM.

The parent proposed the finite-pair domination and scale-gap argument.
The viscosity worker reconstructed that algebra before the note was written.
Any later review must disclose this shared derivation rather than claim
independent discovery of the main idea.

## FSH1. Statement and conventions

Write `0<alpha<1`, `sigma=2alpha`, and
`nu(dq)=c_alpha q^(-1-alpha)dq`. Let C_h be the copied stable kinetic
covariance in BFR, and fix `0<a_0<a_1<infinity`. All copied-clock
expectations and amplitude averages below use the conventions of MPF/FHP.

There are finite priors P_N on distinct spatial atoms `(y,0)`, single-valued
colors `0<=F_N<=1`, and measurable scalar maps

    T_(q,y)(b)=c_q(y)b,       1/2 <= c_q(y)^2 <= 3/2,

such that their unconditional passive FIRST VARIATION T_N satisfies

    J_N = integral_(h>0) dh integral_(q>0) nu(dq)
               integral_(a_0)^(a_1) da/a E_copy T_N(q,h,a)
          >= c sqrt(N)-C.                                      (FSH1.1)

For every fixed N the integral is absolutely convergent. Constants c>0,C
are independent of N. There is no omitted current size or copied horizon
in (FSH1.1). This strengthens FHP3's selected-current-band statement.

The same maps produce genuine increment-even kernels uniformly comparable
to `|w|^(-1-sigma)` by MPF6. The maps are allowed to depend on q. The theorem
does NOT assert the same full signed conclusion for CTM's single canonical
q-independent tail map: its omitted current sizes need not be additive.

## FSH2. Exact sign for an additive passive channel

Let a finite prior have atoms z_i, probabilities pi_i>0, and real colors
F_i. For one fixed positive Gaussian covariance, write

    g_i(o)=G_Sigma(o-z_i),  p(o)=sum_i pi_i g_i(o),
    m(o)=sum_i pi_i F_i g_i(o)/p(o).

Sample the hidden state Z and its observation O=Z+G. If the passive
displacement J is independent of both Z and G and has the SAME law at
every atom, its first variation is exactly

    T_0 = - E [m(O+J)-m(O)]^2 <=0.                            (FSH2.1)

Indeed the first variation is

    E[2F(Z)(m(O+J)-m(O))-(m(O+J)^2-m(O)^2)].

Conditional on O and J, the conditional expectation of F(Z) is m(O).
Expanding the square gives (FSH2.1). This uses the pre-posterior at both
observations; it is not replaced by the posterior for the post-jump law.

In the rest of the baseline calculation, J is the vertical Gaussian
displacement `sqrt(q) Z_normal e_v`. Define its nonnegative full budget

    B(P,F)=integral dh nu(dq) da/a E_copy (-T_0).              (FSH2.2)

Finiteness for the finite spatial priors used here follows next.

## FSH3. A finite-pair domination used only for tightness

Suppose there are M atoms. At two observations o,o', let

    p_i = pi_i g_i(o)/p(o),    q_i = pi_i g_i(o')/p(o'),
    r_ij(o)=p_i/(p_i+p_j),    r_ij(o')=q_i/(q_i+q_j).

All denominators are positive. The exact identities are

    p_i-q_i = sum_j (p_i q_j-p_j q_i),
    p_i q_j-p_j q_i
      =(p_i+p_j)(q_i+q_j)[r_ij(o)-r_ij(o')].

Consequently

    m(o)-m(o')
      =sum_(i<j) (F_i-F_j)(p_i+p_j)(q_i+q_j)
                                      [r_ij(o)-r_ij(o')].

Cauchy--Schwarz with weights p_i+p_j, whose sum over i<j is M-1,
and `q_i+q_j<=1`, gives

    |m(o)-m(o')|^2
      <=(M-1) sum_(i<j) (p_i+p_j)(F_i-F_j)^2
                              |r_ij(o)-r_ij(o')|^2.          (FSH3.1)

Multiply by p(o), take o'=o+J, and integrate. Since

    p(o)(p_i+p_j)=pi_i g_i(o)+pi_j g_j(o),

the right side is a sum of TWO-ATOM additive baseline energies, with
pair probabilities pi_i/(pi_i+pi_j), pi_j/(pi_i+pi_j), multiplied by
`(M-1)(pi_i+pi_j)(F_i-F_j)^2`.

This is not a uniform general-prior estimate: the constant can grow with
M and the pair probabilities. Its only purpose is to give an integrable
majorant for each already fixed finite hierarchy. The uniform-in-N bound
below comes from an exact hierarchical limit, not from (FSH3.1).

For equal probabilities, pair probabilities are 1/2. If all atoms have
the same velocity and spatial separation 2d_ij, BFR2.2 and BFR2.1 imply,
after integrating EVERY current size q and averaging the copy,

    B_h(P,F)
      <= (C_M/h) sum_(i<j) min((d_ij h^(-gamma))^sigma,
                              (d_ij h^(-gamma))^(-sigma)),
    gamma=1+1/sigma.                                       (FSH3.2)

Here B_h is the h-integrand in (FSH2.2), including the fixed a average,
and bounded colors are understood. A common spatial translation is harmless.
The bound is integrable in h. Thus (FSH2.2) is finite for every such finite
prior, with no continuum-prior assertion.

## FSH4. Exact baseline limit for MPF's separated hierarchy

Use MPF3--4 without changes. Independent uniform signs are
`b_1,...,b_N,H`; `delta_N=kappa/sqrt(N)`, `kappa=1/32`; L_n is the
stopped martingale with increments `delta_N A_n b_n`, and

    Y_(N,r)=sum_(j=1)^N r^j b_j+r^(N+1)H,
    F_N=1/2+L_N+epsilon H,       epsilon=1/8.                 (FSH4.1)

All M=2^(N+1) atoms have equal probability. Set

    d_n=r^n,
    h_n=d_n^(1/gamma),
    q_n=h_n^(1/alpha)=d_n^(2/(1+sigma)),   1<=n<=N+1.

Let B_N(r)=B(P_(N,r),F_N) be the FULL additive baseline budget (FSH2.2).
There is one finite constant B_* depending only on the structural clock
and amplitude parameters such that, for every FIXED N,

    lim_(r->0) B_N(r)
       = B_* [delta_N^2 sum_(n=1)^N P(A_n=1)+epsilon^2].    (FSH4.2)

B_* is the full additive baseline budget of the equal-weight spatial
prior at (-1,0),(1,0) with attached colors -1,1. It is finite by BFR1,
including its square-label-difference convention. No formula for B_* is
needed. In particular the right side is at most

                         B_* (kappa^2+epsilon^2),            (FSH4.3)

uniformly in N.

Here are the two limit arguments needed for (FSH4.2).

### FSH4a. No hidden budget between hierarchy scales

For a pair of distinct atoms whose first differing digit is n,

    d_ij/r^n = 1+O(r),

uniformly over the finite pairs; for all r below a fixed number this ratio
lies in a fixed positive compact interval. For R>1 consider the windows

    W_n(R)=(h_n/R,R h_n),        1<=n<=N+1.

They are disjoint once r is sufficiently small for this fixed R. Formula
(FSH3.2) implies

    integral_(h outside union W_n(R)) B_h(P_(N,r),F_N) dh
                         <= C_N R^(-gamma sigma).           (FSH4.4)

To check it, bound each pair kernel by the corresponding kernel with
d_ij replaced by r^n. Outside the union one is outside its own nth
window. Its integral there is bounded by

    C integral_(u<1/R or u>R)
                       min(u^(gamma sigma),u^(-gamma sigma)) du/u.

This is C R^(-gamma sigma). Sum the finitely many pairs. C_N may grow
arbitrarily rapidly with N; N is fixed while R tends to infinity. Thus
there is no unaccounted logarithmic mass in the increasingly wide scale
gaps as r tends to zero.

### FSH4b. The local limit sees one martingale increment

Fix n<=N+1 and 1/R<=u<=R. Put h=h_n u and q=q_n k. The Gaussian
observation scaling and measure transformation are precisely MPF4:

    dh nu(dq)=c_alpha du k^(-1-alpha)dk.

At each fixed positive u,k and fixed copied covariance, earlier prefix
clusters diverge from one another in normalized coordinates, the nth
digit has means +/-1, and all later digits collapse within those means.
The Gaussian likelihoods of the other prefixes vanish at the sampled
pre- and post-observations. The passive channel here is common additive
noise and so does not expose any of the collapsed hidden signs.

For n<=N, the pre- and post-posterior limits on a prefix are those of
the binary conditional color

    1/2+L_(n-1)+delta_N A_n b_n.

This uses `E[L_N | b_1,...,b_n]=L_n` and `E H=0`. On prefixes with A_n=0
the limit is constant. On the other prefixes the squared posterior
difference is delta_N^2 times that of the binary colors -1,1. For n=N+1
the prefix fixes L_N and the remaining binary color is epsilon H.

The bounded posterior differences justify pointwise convergence after
averaging Gaussian observations and the copied covariance. To integrate
over ALL k, use FHP1.4 in normalized form:

    E_copy (-T_0) <= C min(1,k u^(-1/alpha)).

On the fixed u interval this is an integrable majorant against
`k^(-1-alpha)dk`, both at zero and infinity. It is uniform in r, the
finite prior, and the bounded color. The fixed amplitude average is finite.
Dominated convergence therefore gives the exact binary limit on W_n(R),
with coefficient delta_N^2 P(A_n=1), or epsilon^2 for the last level.

First let r tend to zero with N,R fixed, sum the disjoint windows, and use
(FSH4.4). Then let R tend to infinity. BFR's full binary bound controls
the limiting binary tails, and C_N R^(-gamma sigma) tends to zero for
the already fixed N. This proves (FSH4.2), with the stated order of limits.

## FSH5. Pay the omitted negative current sizes and choose the actual prior

Now use MPF's ACTUAL state-dependent maps: on the nth selected band
`q in [q_n,2q_n]`, n<=N, take

    c_q(Y_(N,r))^2=1-(1/2)H A_n b_n,

and take c_q=1 outside their union Q_(N,r). FHP3, including every copied
horizon, proves for each fixed N that the selected-band signed integral
has limiting lower bound

    liminf_(r->0) integral_(q in Q_(N,r), h>0) ... T_(N,r)
                                  >= c sqrt(N)-C.           (FSH5.1)

Outside Q_(N,r) the channel is the common additive baseline. Thus
(FSH2.1) gives its exact negative sign, and (FSH4.2) bounds its magnitude:

    0 <= -integral_(q outside Q_(N,r), h>0) ... T_(N,r)
                                                     <= B_N(r).          (FSH5.2)

For each already fixed N, choose one sufficiently small r_N so that the
selected bands are disjoint, their signed integral is within one of its
lower limit in (FSH5.1), and

    B_N(r_N) <= B_* (kappa^2+epsilon^2)+1.

Both conditions are available from the proved limits; there is no uniform
choice of r_N being assumed. Equations (FSH5.1)--(FSH5.2) prove (FSH1.1),
after changing C.

For completeness the full signed integral is well-defined before making
this comparison. Its absolute integral outside Q is bounded by B_N(r).
On each selected finite q band, FHP1 gives

    integral_(h>0) E_copy |T_(N,r)| dh <= C q^alpha.

The integral of this bound over `[q_n,2q_n]` against nu is a fixed constant.
There are only N selected bands. Hence the entire absolute integral is
finite for every fixed N,r. No conditionally convergent subtraction is used.

## FSH6. Consequence for the ongoing research

The full signed frozen-prior passive first variation has no structural
upper bound over the q-dependent scalar Gaussian-mixture class. Retaining
the favorable unconditional mixture defect with coefficient exactly one
does not repair this many-scale example; that defect is already part of
the first variation used throughout MPF, FHP and this note.

This does not settle the full signed budget for CTM's canonical q-independent
tail map, and it does not construct a trajectory satisfying the actual
kinetic equation, source control, local exit accounting, or CSO's two
near-extremal fibres. The covariance/priors in this note are frozen at one
physical time. A successful research route must use additional structure
of actual evolution or a different representation/functional, rather than
assume a prior-uniform full signed bound for the class disproved here.
