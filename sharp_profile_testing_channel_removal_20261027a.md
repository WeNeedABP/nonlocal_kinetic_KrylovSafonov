# Removing a finite testing channel while preserving the sharp live color

Date: 2026-10-27. Author: `/root/fresh_noise`.
Status: complete auxiliary candidate; independent reconstruction requested.
The exact all-order target remains unresolved.

This note joins MRP's whole-space sharp-profile realization to the first-jump
receiver argument of SAC/CSO. It retains the original sharp spatial modulus,
an actual stable-comparable residual law, and an O(alpha) live-color source
in the SAME construction. No uniform modulus for TVA approximants is used.
The limiting control is predictable; no common Markov kernel for the two
separately conditioned initial branches is asserted.

Exact inputs:

- `sharp_profile_relaxed_martingale_realization_20261027a.md`, blob
  `24bf43568433987c8b6f000bae1ca60d227d8b25` (MRP).
- `sharp_anchor_clipping_first_jump_overlap_20261027a.md`, blob
  `06e93a032756658298c0e8f779edc670be95fe0f` (SAC).
- `canonical_same_clock_overlap_reduction_20261027a.md`, blob
  `04968ccba7b34aa3f147df2648ad9d970a3085e4` (CSO).
- `near_binary_uniform_microscopic_copy_budget_20261027a.md`, blob
  `fb6d9edbeccc4dc30efbe578a274903e74ef5add` (NBM).

## TCR1. The actual-law assumptions

Work on a fixed finite horizon [0,T]. Under a probability P, let Z=(X,V)
be a conservative kinetic semimartingale, with transport X'=-V, zero
symmetric-truncation velocity drift, no continuous velocity martingale,
and predictable increment-even jump compensator K_t(w) dw dt satisfying

    lambda nu(w) <= K_t(w) <= Lambda nu(w),
    nu(w)=|w|^(-d-sigma).

Retain a fixed initial binary label I in the filtration. Let b(t,z) in
[0,1] be a deterministic continuous field such that the live color has
the decomposition

    b(t,Z_t)=b(0,Z_0)+N_t+B_t,

where N is a square-integrable martingale and B is a continuous predictable
finite-variation process. Assume

    E_P |b(0,Z_0)-I| + E_P TV(B) <= C_0 alpha,
    sup_t E_P |b(t,Z_t)-I| <= C_0 alpha,
    E_P int_0^T Gamma_K b(t,Z_t) dt <= C_0 alpha.       (TCR1.1)

The globally sharp modulus needed for NBM is assumed exactly, for example

    |b(t,z)-b(t,z')| <= exp(C_1 alpha) d_k(z,z')^alpha.
                                                               (TCR1.2)

MRP supplies all of these assumptions for the clipped sharp profile,
including initial laws obtained from the low/high common receiving fibers.
The assumptions themselves imply E_P[N]_T<=C alpha. Indeed the product
rule, b_T^2<=b_T, and E b_T=E b_0+E B_T give

    E[N]_T = E b_T^2-E b_0^2-2E int b dB
       <= E(b_0-b_0^2)+3E TV(B)
       <= E|b_0-I|+3E TV(B) <= C alpha.              (TCR1.4)

Localization justifies the product rule before taking expectations;
bounded b and integrable TV(B) pay the limit. This useful simplification
was pointed out by `/root/actual_evolution` during independent audit.
We use it below to keep changed-measure local martingales integrable.

Choose an even bounded density J supported in a fixed annulus away from
zero, with

    0 <= J(w) <= (lambda/2) nu(w),   q=int J(w)dw in (0,infinity).
                                                               (TCR1.3)

All constants may depend on J and T, which remain fixed as alpha tends to
zero. Removing a channel with alpha-dependent exploding q is not covered.

## TCR2. Mark the existing jumps and change the law

Enlarge the probability space by independent uniform marks for the jumps
in the supporting annulus of J. A jump of increment w is designated a
J-jump if its uniform mark is at most J(w)/K_t(w). Its marked compensator
is J(w) dw dt. The count L_t of designated jumps therefore has constant
predictable intensity q. No claim that L is independent of future residual
controls is required.

Define

    Zeta_t = exp(qt) 1_{L_t=0},  0<=t<=T.             (TCR2.1)

The jump-product rule gives

    dZeta_t = -Zeta_(t-) (dL_t-q dt).

It is a bounded martingale, with 0<=Zeta_t<=exp(qT), and has expectation
one. Indeed it is first a bounded local martingale, hence a true one;
the displayed equation and Zeta_0=1 establish its initial value and
expectation. Set dQ=Zeta_T dP. The initial law of (Z_0,I) is unchanged,
because E_P[Zeta_T | F_0]=1.

Under Q there are no designated J-jumps and the remaining jump
compensator is

    K_t^res(w) = K_t(w)-J(w).                         (TCR2.2)

One can verify this without invoking a general absolute-continuity
theorem. For an unselected marked-jump test, its compensated martingale
has zero predictable covariation with the density martingale: their
jumps never occur simultaneously. The product with Zeta is consequently
a P-local martingale, giving the compensated identity under Q. The
selected part has zero Q mass. Summing the unselected marks gives
(TCR2.2). Localization then covers every bounded compactly supported jump
test and all compensated small-jump tests.

The unchanged path satisfies the same spatial transport. Its continuous
velocity covariance stays zero. Removal of J changes the truncation drift
by the integral of wJ(w) over the truncation ball, which vanishes by
evenness. Thus Q is an ACTUAL conservative residual kinetic law with

    (lambda/2) nu <= K^res <= Lambda nu.              (TCR2.3)

Conservativity follows also immediately from Q being a probability on
the original finite conservative paths. These statements hold in the
enlarged filtration retaining I. They do not require Markov uniqueness.

For every nonnegative path functional A measurable up to T,

    E_Q A <= exp(qT) E_P A.                          (TCR2.4)

In particular, all MRP moment, original energy, and B-total-variation
bounds persist with a fixed factor exp(qT).

## TCR3. The exact live-color drift under the residual law

At a designated jump the live-color martingale jump is exactly

    Delta_w b(t,Z_(t-))
        = b(t,X_(t-),V_(t-)+w)-b(t,Z_(t-)),

because B is continuous. The product rule with Zeta therefore changes
the live drift by minus its J-compensator. Under Q,

    db(t,Z_t) = dN_t^Q + dB_t + c_t dt,
    c_t = q b(t,Z_t)-int J(w)b(t,X_t,V_t+w)dw.        (TCR3.1)

Predictable versions use Z_(t-); deterministic-time integrals do not
distinguish these versions. N^Q is a local martingale with the same
quadratic variation as N. By (TCR2.4) and (TCR1.4),
E_Q[N^Q]_T<=C alpha. Hence N^Q is a true square-integrable
martingale after fixing its initial value zero. This justifies the
expectation identities below directly, rather than dropping an
uncontrolled local-martingale expectation.

Write r_t=|b(t,Z_t)-I| and

    r_rec(t,w)=|b(t,X_t,V_t+w)-I|,
    C_t=int_0^t (1-2I)dB_s.

Since I is fixed and binary, r=I+(1-2I)b exactly. Consequently

    dr_t = dM_t^Q + dC_t
              + [q r_t-int J(w)r_rec(t,w)dw]dt.       (TCR3.2)

Multiplying by exp(-qt), taking expectations, and retaining the actual
nonnegative terminal value gives the exact discounted identity

    E_Q int_0^T exp(-qt) int J(w)r_rec(t,w)dw dt
       = E_P r_0 - exp(-qT)E_Q r_T
                           + E_Q int_0^T exp(-qt)dC_t
       <= E_P r_0 + E_Q TV(B)
       <= C alpha.                                  (TCR3.3)

The initial law equality in TCR2 was used in the first term. In
particular,

    E_Q int_0^T int J(w)r_rec(t,w)dw dt <= C alpha.    (TCR3.4)

The proof uses the actual full receiver value, even if a receiver is far
outside a chosen later stopping region. It discards no signed boundary
or overshoot. The elementary identity also holds stopped at any bounded
stopping time; the terminal value remains nonnegative.

## TCR4. The removal source is itself O(alpha)

The apparent new drift in (TCR3.1) is paid at FIRST order:

    |c_t| <= q |b(t,Z_t)-I|
                         + int J(w)r_rec(t,w)dw.

By (TCR1.1), (TCR2.4), and (TCR3.4),

    E_Q int_0^T |c_t|dt <= C alpha.                   (TCR4.1)

Define B_t^res=B_t+int_0^t c_s ds. It is continuous predictable finite
variation and

    E_Q TV(B^res)<=C alpha,
    sup_t E_Q|b(t,Z_t)-I|<=C alpha,
    E_Q int_0^T Gamma_(K^res)b(t,Z_t)dt<=C alpha.      (TCR4.2)

The last inequality follows directly by K^res<=K and the bounded
likelihood; it does not require a second application of an entropy
estimate. The deterministic field b still has the EXACT global sharp
modulus (TCR1.2). Thus finite-channel removal preserves every actual-law
hypothesis of NBM with a BV source. After reflecting the spatial
coordinate to use X'=V, NBM5 applies to the residual of K^res after a
further stable reference subtraction A nu, with 0<A<=lambda/4.

In particular the mixed microscopic copied-channel current for
K-J-A nu is uniformly integrable as in NBM5. This statement concerns
that residual current; it does not assert absolute control of the full
K-J current without paying its negative stable-reference contribution.

## TCR5. Common absolute receiver means and projected occupation

Fix V_*>1 and choose precisely the annular channel of CSO4:

    D_J=4(V_*+1),
    J(w)=j_0 1_{1/2<|w|<D_J},
    0<j_0<=lambda/(2 D_J^(d+sigma)).

Let A_1={a:2V_*+1<|a|<2V_*+2}. For every |v|<=V_* and a in A_1,
J(a-v)=j_0. Define the deterministic spatial receiver mean

    m(t,x)=|A_1|^(-1) int_(A_1) b(t,x,a)da in [0,1].

It has the sharp spatial modulus

    |m(t,x)-m(t,y)|
       <=exp(C_1 alpha)|x-y|^(alpha/(1+sigma)).       (TCR5.1)

Let tau<=T be any common stopped-domain exit, with pre-exit |V|<=V_*.
For p_i=P(I=i)>0 define the conditional discounted spatial occupation

    nu_i(E)=E_Q[int_0^tau exp(-qr)
                         1_{(-r,X_r) in E}dr | I=i].

If a physical initial time other than zero is used, replace -r by that
same initial time minus r in BOTH measures. Set m_phys(s,x)=m(-s,x).
Formula (TCR3.3), with the fixed label retained, implies

    p_0 int m_phys(s,x)dnu_0(s,x)
       +p_1 int [1-m_phys(s,x)]dnu_1(s,x) <= C alpha. (TCR5.2)

No time regularity or shifted-clock comparison is used. If p_0,p_1
are bounded below by a fixed positive constant, then

    (nu_0 wedge nu_1)(R^(1+d)) <= C alpha.            (TCR5.3)

This follows from the same elementary common-part argument as CSO5.
With the compact initial locations and velocity law in CSO4, choosing its
fixed viable domain and horizon also gives positive uniform masses by the
residual upper bound and evenness. The PH2 maximal
estimate uses only predictable characteristics, so the same argument
applies to the Q laws.

The conclusion is weaker than CSO in one respect and stronger in
another. CSO has one common classical Markov kernel for both starts.
Here one actual predictable-control mixture law is retained, with the
same deterministic sharp color and O(alpha) BV source. Conditioning on
I can change the conditional control law. State-averaging the mixture
control does not prove a common Markov realization for its two branches.
We therefore do not replace CSO's exact common-kernel reduction by
(TCR5.3).

The useful new conclusion is the simultaneous availability of sharp
near-binary geometry, paid actual residual evolution, and exact common
receiver purity. Macroscopic mixed reveal information and positive
same-clock occupation overlap remain unproved.
