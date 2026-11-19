# Original-law Shannon history without added physical stops

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **OES31**, version 2.
Version 1, blob `e708ab9761f6540f4f279835a135a069b8ad7a7d`, is
preserved in `../versions/alternative_original_law_entropy_without_added_stops_v1.md`.
Version 2 includes a purely analytical far-source flag in the fine
classifier and allows the optional noise amplitude to vanish on the
explicit diagonal. Neither change alters the physical law.
Status: proposed complete original-law diagonal reduction; independent
audit requested. The integrated spatial-current sign remains open.

The fixed velocity stop in SDS31 is also unnecessary if source and
output cutoffs are used only in estimates and the observation floor
is selected on a slow diagonal. The evolved population below has ONLY
the original classical box exit. It is not killed at a fold level,
bit error, velocity radius, entropy clock, or observer-dependent event.
The true box receipts vanish in the original classical passage.

This note supplies the explicit original-law tails and parameter order
needed for that assertion. It does not prove the surviving signed
spatial covariance estimate or an off-law receiving temporal trace.

## 1. Exact experiment and frozen inputs

Use the original common CPB/NFC even row, its immutable bit I, and its
one true classical box exit tau_j. Write mu_i(t) for the populations
live before tau_j. There is no additional stop and no h weight.

Inputs, with exact scopes read during this window:

- CPB v2, `9c264371414cff9e6206dfe9c9abb6c36147c00d`;
- RSD31 v2, `7b16e55cb77dec90364c72eb79e4cc06d76b359c`;
- FSO31 v3, `886f185b8dce8a461e410146edb7e2fae466f03c`;
- RWT31 v3, `6e7ac0164355263ec1f7467ffa4e264466315ad6`;
- NUT31 v2, `0e5e21bdc202c6d480e0237768b1288a84c3af6e`;
- NUS31 v1, `2278621ded344fc5c70cff66594ce163b0b58183`;
- UAS31 v2, `08a1a8bfff8b737f793099c2e2a567273f37dae7`;
- SDS31 v1, `3fa5176e568d62024d6fe3031aefb3d31e3fc7e5`.

SDS records the HGF27/PFF/BGR provenance of static near-bit classifiers
without new killing. That mechanism is inherited here.

Fix a finite physical strip and compact original tagged entrance.
For any fixed `0<beta<sigma`, the actual upper-bounded even row gives

    E sup_(t<=H) (1+|X_(t wedge tau_j)|+|V_(t wedge tau_j)|)^beta
                                                       <=C_beta.
                                                               (OES1)

The true velocity overshoot is included. The position follows from
`X_t=X_0+integral V_s ds`. Constants are uniform in the classical
index and small native alpha. In particular the original box removal
probability tends to zero, and each original tag keeps a positive
mass in one FIXED tight phase core, uniformly in physical time after
j is sufficiently large. This core is independent of all analytical
cutoffs introduced below.

Let g_j(t,x) be exactly RSD's raw compact-velocity average followed by
clipping (or its prescribed smooth approximation). It is bounded in
[0,1] and independent of velocity. Define the original errors

    e(t)=sum_i integral |g_j(t,x)-i|dmu_i(t,z),
    e_log(t)=sum_i integral |g_j(t,x)-i|
                              [1+log(2+|z|)]dmu_i(t,z).

For every FIXED analytical radius M, RSD's pointwise compact estimate,
CPB's original curvature/fidelity budget, and OES1 give

    integral e(t)dt <= C_M alpha+C M^(-beta)+o_j(1),
    integral e_log(t)dt <= C_M alpha+C M^(-beta/2)+o_j(1).
                                                               (OES2)

Indeed use RSD on `|z|<=M`; on its complement the error is at most
one. The logarithmic tail follows from

    1_(|z|>M) log(2+|z|) <= C_beta M^(-beta/2)(1+|z|)^beta.

No source is removed at M. The constants C_M need not be polynomial
in M for the diagonal below. Select a deterministic good base t_0
in a fixed early interval using e_log, as in RWT. All coarse-age
buffers and core lower bounds are uniform over that interval.

## 2. Global observer bounds from the fixed tight core

For the full stable observer, put

    P_i=K_r*mu_i in the free chart,  P=P_0+P_1,  u=P_1/P,
    Q=d(1+2/sigma),  p=2(d+sigma),  A=d+2sigma+2,
    B_0=A+Q+1,  ell(r)=1+log(H_0/r).

The lower bound for EACH tag uses only its fixed tight core, not a
compact support hypothesis for the whole prior. Hence

    P_i(t,y)>=c r^A(1+|y|)^(-p),
    P(t,y)<=C r^(-Q),
    -log(P_i/P)<=C[ell(r)+log(2+|y|)].                    (OES3)

All constants in OES3 are independent of M and the output cutoff R.
Relative first and second kernel derivatives pass to convolution
with any finite positive prior. They do not require moments of that
prior. Positive noisy mixtures of the two populations have the same
bounds uniformly for `0<=delta<=1/4`.

Let q remain at its original sender. On the only-box law the exact
unweighted population variation is

    dP_i=A_i dt-dR_i,
    A_i=integral dmu_i(z)
          (L_(q(z,.),D_r)-L_(a,D_r))K_r(y-Xi_r z),
    D_r w=(rw,w),                                          (OES4)

with the literal positive receiving-removal measure R_i. There is
no carried-feature cross and no positive h source.

For `R>=1`, the original kernel estimates and OES1 imply

    sum_i integral_(|y|>R)|A_i(t,y)|dy
                    <=C[R^(-sigma)+R^(-beta)/r].          (OES5)

To prove OES5, split the ORIGINAL source integral at `|z|=R/C_H`.
For its inner part, the genuine outer-generator estimate RWT9 applies
at distance at least a fixed fraction of R. For the outer source
part, use the full L1 generator norm `C/r` and its actual mass
`C R^(-beta)`. The split estimates one unchanged population; it does
not construct a truncated law or smooth the physical row.

## 3. Full-mark spatial replacement on the unbounded prior

OES3 and the relative derivatives give the global version of NUS17:
for EVERY original sending state z,

    integral K_r(y-Xi_r z)
       integral |delta_w^2 log(P_0/P_1)(y)|nu(dw)dy
       <=C[ell(r)+log(2+|z|)]/r.                         (OES6)

For marks below `r^(1/sigma)`, relative derivatives of each log
population give `C|w|^2 r^(-2/sigma)`. For the other marks, use
OES3 at both translated outputs. The full stable logarithmic moment
and `log(2+|y+D_rw|)<=C+log(2+|y|)+log(2+|w|)` give OES6.
No first velocity moment is required.

The identical estimate holds uniformly for the noisy logit
`Psi_delta'(u)=(1-2delta)log(P_delta,0/P_delta,1)`, because those
mixtures satisfy OES3 and the same relative derivative bounds.

Replace I by g only in the paired covariance and keep the immutable
posterior and every entropy production. Pairing the even marks first,
then integrating the genuine horizons, gives

    integral_J integral |X_delta-X_delta^g|dt dT
       <=C ell(r_f)^2 integral e_log(t)dt
       <=C ell(r_f)^2[C_M alpha+C M^(-beta/2)]+o_j(1).
                                                               (OES7)

This includes delta=0 and adaptive positive delta. The analytical
radius M remains unrelated to the actual row or stopping time.

## 4. Paid common noisy-logit material tests

Fix `0<epsilon<=1/4`, `0<kappa<1`, and use
`delta(r)=epsilon(r/H_0)^kappa`. Let either original tag carry a
fixed linear combination of the two noisy scores; in particular
both may carry the common noisy logit. Let phi_i be their actual
K_r backprojections.

The exact product identity uses the absence of a velocity jump in
`e_i=g-i`:

    B(e_i phi_i)=phi_i Tg+e_i B phi_i.                    (OES8)

On `|y|<=R`, OES3 bounds the error-to-population ratio by
`C(1+R)^p r^(-A-Q)e(t)`. The full population-generator L1 norm
is at most C/r. Multiplication by the noisy-score Lipschitz bound
`C_epsilon r^(-kappa)` and horizon Fubini therefore costs

    C_(epsilon,kappa)(1+R)^p r_f^(-(B_0+kappa-1))
                                      integral e(t)dt.

On the output tail use the quotient estimate `R_e<=P` and OES5.
Its cost is

    C_(epsilon,kappa)[R^(-sigma)+R^(-beta)r_f^(-kappa)].

This is where the extra outer SOURCE tail must be retained. Dropping
it would improperly import a compact-prior estimate. All actual
removal quotient secants cost their total mass with horizon weight
`r^(-kappa)`, which is integrable. They vanish as j tends to infinity
at fixed parameters. There is no positive source or receiving cross.

The frozen-kernel and explicit age derivatives, the selected good
base, and the averaged fine error face cost at most
`C_(epsilon,kappa)ell(r_f)^2 integral e_log`. The bounded noisy
scores price the literal original-box product face directly; it too
vanishes in the original classical passage. Combining these terms,
with `E_(alpha,M)=C_M alpha+C M^(-beta/2)`, gives

    |integral_J integral sum_i integral phi_i Tg dmu_i dt dT|
      <=C_(epsilon,kappa)[
          (1+R)^p r_f^(-(B_0+kappa-1)) E_(alpha,M)
          +ell(r_f)^2 E_(alpha,M)
          +R^(-sigma)+R^(-beta)r_f^(-kappa)] +o_j(1).
                                                               (OES9)

The absolute value is outside the signed integral. This does not
bound absolute Tg, assign a material derivative to the limiting
ancient field, or evaluate Tg at a copied physical receiver.

Matching unnoised logarithmic scores are also permitted by NUT's
matching quotient estimate. The same proof uses kappa=0 in the
compact exponent, and replaces the last tail term by
`R^(-beta)ell(r_f)`. Its unbounded values are handled by e_log.
A common UNNOISED logit on both tags is not asserted; the matching
quotient cancellation does not extend to that test.

## 5. Original-box Shannon receipts really vanish

The true unnoised entropy derivative at a receiver obeys

    phi_i^T(t,z_receiver)
          <=C[ell(T-t)+log(2+|z_receiver|)]               (OES10)

by OES3 and the full stable logarithmic moment. At a removal atom,
the finite entropy secant is bounded above by its derivative at
the smaller, post-removal population. That population still has the
same fixed positive tagged core once j is large.

Let A_j be the original box-exit event. The uniform maximal moment
OES1 implies `P(A_j)->0` and uniform integrability of
`log(2+sup_(t<=H)|Z_(t wedge tau_j)|)`. For example, its logarithm
is bounded by a constant times a smaller positive phase power;
the beta moment bounds that tail. Consequently

    E[1_(A_j)log(2+|Z_(tau_j)|)] ->0.                    (OES11)

Integrating the age logarithm in the genuine horizon before the
positive receiving measure, as in NUS, proves

                    integral_J R_rec^T dT ->0             (OES12)

at fixed alpha and all observation parameters. Thus an unbounded
logarithmic derivative is not paid by exit probability alone.
For the adaptive positive-noise entropy the globally bounded score
at each positive age and its integrable horizon logarithm give the
same conclusion directly. Every literal overshoot is counted once.

## 6. Static fine face and one compatible diagonal

Choose any deterministic `r_n downarrow 0`, with `r_n<=H_0/2`, and put

    L_n=(16 sigma)^(-1)log(1/r_n),
    R_(noise,n)=r_n^(-1/(2 sigma)).                       (OES13)

Eventually L_n>1. In the STATIC fine classifier also flag sources
with `|z|>M_n`, using the same analytical radius selected below.
OES1 prices this flag by `C M_n^(-beta)`. This does not remove those
sources from the evolved law or create a receiver. At each fixed n,
the required sharp modulus is now used only on the fixed compact
`|z|<=M_n`, with the original classical limit taken after that compact
and alpha have been fixed.

Choose native alpha sufficiently small that `alpha L_n<=1/8`.
CPB's deterministic-time fidelity and the sharp same-time modulus
give a static good-source separation at least
`c r_n^(1/(4 sigma))`. Its structural coefficient is unchanged by
restricting to a fixed compact; the classical approximation error is
removed first at that n. Two central observer noises would imply
distance at most `C r_n^(1/(2 sigma))`, which is smaller for large n.
The complete analytical bad flag mass is therefore at most

    d_n=C/L_n+C r_n^(beta/(2 sigma))
                    +C M_n^(-beta)+o_j(1),              (OES14)

and SDS's entropy chain rule proves a uniform fine face

    E(T-r_n,r_n)<=C d_n log(e/d_n)+o_j(1) ->0.            (OES15)

Only an analytical bad flag is used. Its population remains in the
actual current and has no removal measure.

Here is a precise diagonal paying OES7 and OES9. For optional common
noisy tests, fix kappa in (0,1) and choose either one fixed epsilon
or ANY prescribed `0<epsilon_n<=1/4` tending to zero. Let C_n>=1
include all finite constants `C_(epsilon_n,kappa)` in OES9 and the
corresponding bounded-test statements. For a fixed noise amplitude
these constants can be chosen independent of n. For each n:

1. Fix epsilon_n, kappa, r_n and L_n as above before the other choices.
2. Choose a finite output radius R_n so that
   `C_n[R_n^(-sigma)+R_n^(-beta)r_n^(-kappa)]<=1/n`.
3. Choose a finite analytical source radius M_n>=n so large that
   `C_n C M_n^(-beta/2)` times
   `1+ell(r_n)^2+(1+R_n)^p r_n^(-(B_0+kappa-1))`
   is at most `1/n`.
4. Choose native alpha_n down to zero sufficiently small that
   `alpha_n L_n<=1/n` and C_n times the SAME displayed multiplier
   times `C_(M_n) alpha_n` is at most `1/n`.
5. Take the original classical limit j to infinity at FIXED n and
   all these parameters; then let n tend to infinity.

One may choose a subsequence of any available native sequence alpha
tending to zero. No asserted estimate is uniform in j before the
fixed-stage classical passage. The observation floor need not be a
fixed power of alpha_n; this is why no growth assumption on C_M is
required. All cutoffs in steps 2--3 are purely analytical.

The same choices pay the matching unnoised material tests, the
unnoised spatial replacement, and the full true entropy receipts.
For the adaptive noisy risk use
`delta_n(r)=epsilon_n(r/H_0)^kappa`. Add
`m_*H(delta_n(r_n))` to the fine face and retain the explicit total
de-noising loss at most `m_*|J|H(epsilon_n)`. If epsilon is fixed,
choose it initially small enough to pay that loss. If epsilon_n
tends to zero, BOTH noise terms vanish, and OES9 still tends to zero
because C_n was included in every output-tail and error choice.

At each n the original box passage is first, with epsilon_n and the
positive floor fixed, so its score constants cause no surviving
receiving loss. This is not an epsilon-uniform bound for a common
unnoised test, nor an interchange of the vanishing-noise limit with
an uncontrolled signed current.

## 7. The clean original-law gate, still open

On the ONLY original-box population the exact true Shannon identity is

    dE(t,T-t)=[X_log+D_q-D_copy]dt-dR_rec^T,
    D_copy<=D_q/8.                                       (OES16)

Its coarse face has a fixed positive gap from the tight tagged core.
Its fine face vanishes by OES15, its only receipts vanish by OES12,
and its full-mark raw spatial replacement vanishes by OES7 along the
declared diagonal. Thus the sufficient remaining estimate is

    liminf_(n to infinity) liminf_(j to infinity)
      integral_J integral_(t_0)^(T-r_n)
                 [X_log^g+(7/8)D_q]dt dT >=0.            (OES17)

The exact copy production may be retained instead of the factor 7/8.
The adaptive noisy version has the same law and the paid common
noisy-logit test OES9. With the epsilon_n-down-to-zero diagonal its
sufficient open condition is

    liminf_(n to infinity) liminf_(j to infinity)
      integral_J integral_(t_0)^(T-r_n)
           [X_(delta_n)^g+(7/8)D_(q,delta_n)]dt dT >=0.  (OES18)

Here each n uses its OWN exact positive-noise current. The coarse gap
is independent of epsilon_n because noisy binary entropy dominates
the true entropy. All fine, source-truncation, receiving, material-test,
and de-noising payments vanish in the stated order. No convergence
of OES18's signed integrand to OES17's integrand is asserted.

Neither OES17 nor OES18 has been established. The original native curvature is
used to construct and calibrate g, not reinserted as a positive term
in OES16. The simplification is the fully original physical law and
its complete boundary/error ledger; it does not remove the need for
a genuine native-history estimate of the spatial covariance.
