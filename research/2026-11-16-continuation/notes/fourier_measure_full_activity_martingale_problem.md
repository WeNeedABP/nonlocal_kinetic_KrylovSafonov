# Full physical activity for bounded Fourier-measure rows

Date: 2026-11-16 UTC. Author: `/root/fourier_extension`.
Identifier: **FMP**, version 1.
Status: complete candidate proper-class existence, uniqueness and actual-law
extension theorem; independent audit requested. This is not a solution of the
unrestricted target.

## 1. Exact scope and statement

Put `sigma=2s in (0,2)` and normalize the complete isotropic stable measure
`nu_sigma(dw)` by

    integral [1-cos(eta.w)] nu_sigma(dw)=|eta|^sigma.

The phase space is `R_x^d times R_v^d`, with literal transport `X'=V`.
Fix `a0>epsilon>=0`. The explicit data are a Borel subprobability kernel
`Gamma_(r,w)` on `R_xi^d times R_zeta^d` and a complex Borel function
`b(r,w,xi,zeta)` satisfying `|b|<=1`. Both data are even in the physical mark
`w`. Define the ORIGINAL row

    q(r,x,v,w)=a0+epsilon Re integral
       b(r,w,xi,zeta) exp(i[xi.x+zeta.v]) Gamma_(r,w)(d xi,d zeta).   (FMP1)

Thus `a0-epsilon<=q<=a0+epsilon`. There is no restriction on physical
activity, frequency support, frequency moments, time variation or a state
Lipschitz norm. The representation itself is an extra hypothesis. In
particular, an arbitrary bounded measurable state multiplier is not assumed
to admit FMP1 with this total-variation reserve.

**Theorem FMP-A.** For every deterministic starting time and every initial
probability measure, the conservative cadlag martingale problem with generator

    A_r phi(x,v)=v.grad_x phi(x,v)
       +(1/2) integral [phi(x,v+w)+phi(x,v-w)-2phi(x,v)]
                         q(r,x,v,w) nu_sigma(dw)                    (FMP2)

on compactly supported smooth phase tests has exactly one law. Its position
path is continuous and equals the integral of its velocity path. The laws
form a Borel time-inhomogeneous strong Markov family. The cutoff rows

    q_delta=a0+1_(|w|>delta)(q-a0)                                  (FMP3)

converge to this SAME law weakly on every finite cadlag path interval as
`delta downarrow 0`. This is a pointwise-in-start convergence statement;
no cutoff rate and no uniformity over varying rows are asserted.

**Theorem FMP-B.** The actual characteristic function satisfies the exact
baseline Duhamel equation (FMP10) below. Its perturbation operator has norm
at most `1/a0` on bounded Borel functions of time and phase frequency.
Consequently its Neumann expansion converges with ratio `epsilon/a0<1`,
including when physical perturbation activity is infinite. The geometric
remainder after orders `0,...,K` is at most

    M (epsilon/a0)^(K+1)                                         (FMP4)

for initial signed phase measure of total variation at most `M`.

Two consequences of the existing audited Fourier estimates are:

1. The FMR/PTF positive-power spatial nonconcentration theorem holds for ALL
   full-activity rows FMP1, at every fixed `epsilon/a0<1`, with the original
   structural constants. Its individual state-Lipschitz assumption is removed.
2. For the fixed-envelope subclass (FMP17), the CFR/AFC absolute Fourier-block
   and spatial-density estimates hold at their structural small-contrast
   threshold with a continuous or infinite frequency library, full physical
   activity, and no frequency moment. These remain actual spatial COLUMN
   estimates. They are not a claim of a new unrestricted Holder theorem.

The prior-window pending RFC/existence material was mentioned in navigation,
but no corresponding source file or blob is present in the complete starting
tree `a139c3ef824e8e220f51b305cced4d0b8db30396` at commit
`b0d16ae6ae33f19ac9055f157c6c709c1ce55ebc`.
This note is a new derivation, not a recovered old proof.

## 2. Pointwise state continuity and actual cutoff construction

For every fixed `(r,w)`, FMP1 is continuous in `(x,v)`: the Fourier integrand
converges pointwise under a phase-state limit, and its absolute value is at
most one against a finite measure. No uniform modulus in `r` or `w` follows
or is used.

For every `phi in C_c^infinity(R^(2d))`, the map `A_r phi` is bounded and
continuous in the state, for every fixed `r`, and is jointly Borel. For its
jump part use the uniform integrable domination

    |phi(x,v+w)+phi(x,v-w)-2phi(x,v)|
       <=C_phi min(|w|^2,1).

The drift `v.grad_x phi` is bounded because the test has compact phase
support. Moreover,

    sup_(r,z) |A_r^delta phi(z)-A_r phi(z)|
                         <=C_phi epsilon delta^(2-sigma).           (FMP5)

This follows by integrating only `|w|<=delta`; no derivative of `q` is used.

For each `delta>0`, construct `q_delta` directly. Use the stable process of
coefficient `a0` with marks `|w|<=delta`, and independent proposals on
`|w|>delta` at rate `(a0+epsilon)nu_sigma(dw)dr`, each carrying a uniform mark
on `[0,1]`. At a proposal accept exactly when the mark is at most
`q(r,Z_(r-),w)/(a0+epsilon)`. The proposal count is finite on finite time
intervals. Interlace these proposals with the small stable process and
`X'=V`. Recursive evaluation at the actual left state is well-defined for
Borel time and state coefficients. On any finite annulus the mean increment
is zero by physical-mark evenness; thus using ordinary accepted proposals
above `delta` introduces no hidden drift. The resulting generator is FMP2
with `q_delta`, including every large tail.

Every finite-horizon path is cadlag and nonexplosive. This construction also
gives a Borel map from starting time/state to path law: each finite proposal
recursion is a Borel composition, and the stable driver and proposal measures
can be chosen on fixed canonical spaces.

## 3. Tightness without a velocity moment

The following estimate holds uniformly in `delta`, in the current state and
in any bounded stopping time `tau`, whenever the following interval is in the
time strip:

    P(sup_(0<=u<=h)|V_(tau+u)-V_tau|>R | F_tau)
                                 <=C_(d,sigma)(a0+epsilon) h R^(-sigma).
                                                                    (FMP6)

To prove it, first exclude any accepted physical mark larger than `R/2`.
Its conditional probability is bounded by the proposal intensity
`C(a0+epsilon)hR^(-sigma)`. The remaining increment is a symmetrically
compensated martingale with quadratic rate at most
`C(a0+epsilon)R^(2-sigma)`. The conditional L2 maximal inequality, at
threshold `R`, gives the same bound. Compensating any intermediate finite
annulus creates zero drift by evenness. This proves FMP6 for every
`0<sigma<2`, without integrating the first moment of the large tail.

For a fixed initial phase state, FMP6 gives uniform compact containment of
the velocity. The identity `X_t=X_0+integral_0^t V_r dr` gives compact
containment of position. For an arbitrary initial probability law, first
restrict the initial state to a compact set of arbitrarily large probability.

The velocity estimate also gives Aldous's stopping-time increment condition.
For position,

    sup_(u<=h)|X_(tau+u)-X_tau|
       <=h |V_tau|+h sup_(u<=h)|V_(tau+u)-V_tau|.

Compact containment controls its first term, and FMP6 its second. Thus the
cutoff path laws are tight in the Skorokhod J1 space on any finite interval.
Every subsequential limit has no jump at a fixed deterministic time. This is
also a consequence of FMP6 on shrinking intervals around that time.

The basic probability facts used here are Aldous's compact-containment plus
stopping-time criterion, Prokhorov compactness, and the Skorokhod
representation theorem on Polish path space. An inspected author source is
V. N. Kolokoltsov, *Markov Processes, Semigroups and Generators*, final author
draft (2011), Section 4.8, in particular Theorems 4.8.1--4.8.2 and Proposition
4.8.2, [author PDF](https://warwick.ac.uk/fac/sci/statistics/staff/academic-research/kolokoltsov/books/markhead.pdf).
The preceding estimates check their tightness hypotheses for these processes;
no general theorem about rough kinetic coefficients is being imported.

## 4. Identification of every cutoff limit

Take a weakly convergent cutoff subsequence and put it on a Skorokhod
representation space, where paths converge almost surely in J1. At every
continuity time of the limit path, hence at Lebesgue almost every time, the
phase values converge. For each fixed `r`, `A_r phi` is continuous in state;
its bound is uniform in state and `r`. FMP5 therefore implies, almost surely,

    integral_0^t A_r^delta phi(Z_r^delta)dr
                          -> integral_0^t A_r phi(Z_r)dr.             (FMP7)

This is dominated convergence with the SAME physical time `r` in every
coefficient. No continuity in physical time is needed. Uniform convergence
of the generators in FMP5 is applied before this state-continuity passage.

For deterministic test times, the path evaluations converge almost surely
because the limit has no fixed-time jumps. Multiply each cutoff martingale
increment by a bounded continuous function of finitely many past phase
values. Its expectation is zero. The martingale is bounded in absolute value
by `2||phi||_infinity+H sup_r||A_r^delta phi||_infinity`, independently of
`delta`, so the expectations pass to the limit. A monotone-class argument
gives the martingale property for the full natural filtration. A countable
dense collection of compactly supported smooth tests, followed by uniform
test/derivative approximation on compact supports, gives all tests in FMP2.

On a convergent J1 path sequence, the velocity paths are uniformly bounded
and converge at almost every time. Their integrals consequently converge
uniformly on compact time intervals. Passing the cutoff identity for `X`
gives `X_t=X_0+integral_0^t V_r dr`, and makes the limiting position continuous.

This constructs a conservative martingale solution for every initial law and
starting time. No uniqueness has been used yet.

## 5. Exact characteristic-function Duhamel equation

For a solution started at time zero, write

    Phi(t;k,eta)=E exp(i[k.X_t+eta.V_t]),
    eta_r=eta+(t-r)k,
    J_(r,t)=integral_r^t |eta+(t-u)k|^sigma du.

For fixed terminal `(t,k,eta)`, define the bounded space-time function

    psi_r(x,v)=exp(-a0 J_(r,t)) exp(i[k.x+eta_r.v]).            (FMP8)

Its time derivative, transport term and baseline stable term cancel exactly:

    (partial_r+v.grad_x+a0 L_sigma)psi_r=0.

Although `psi` is not compactly supported and its separate time/transport
derivatives grow in velocity, it is a valid martingale test after localization.
Here are the needed details. First stop on leaving a fixed compact phase set.
Multiply `psi` by smooth cutoffs that equal one on progressively larger phase
sets. On the stopped interior the time and transport terms agree with those
of `psi`; the jump-generator discrepancy tends uniformly to zero because
only jumps to the receding cutoff support differ, and their intensity is
`O(R^(-sigma))`. The terminal value at the stopped time converges by bounded
convergence, including a finite velocity overshoot. This yields the identity
for the compactly stopped `psi`. Finally send the stopping compact to the
whole space. Paths are nonexplosive, `psi` is bounded, and the COMBINED
operator `(partial_r+A_r)psi_r` is bounded by

    epsilon exp(-a0 J_(r,t)) |eta_r|^sigma,

which is time integrable. Thus the unstopped identity follows without any
velocity moment or separate integrability of `v.grad_x psi`.

Evenness of the physical mark and the real-part decomposition in FMP1 give

    (partial_r+A_r)psi_r(z)
      =-(epsilon/2) exp(-a0 J_(r,t)) integral nu_sigma(dw)
         [1-cos(eta_r.w)] integral Gamma_(r,w)(d xi,d zeta)
          {b(r,w,xi,zeta) exp(i[(k+xi).x+(eta_r+zeta).v])
           +conj(b(r,w,xi,zeta))
                          exp(i[(k-xi).x+(eta_r-zeta).v])}.   (FMP9)

The physical symbol uses the OUTGOING frequency `eta_r`; no receiving
frequency is substituted. Every integral is absolutely convergent, since
the inner total variation is at most two and the complete stable symbol
integral is `|eta_r|^sigma`.

Integrating FMP9 and taking expectation gives

    Phi=G-epsilon T Phi,                                      (FMP10)
    G(t;k,eta)=exp(-a0 J_(0,t)) Phi_0(k,eta+t k),

where

    (T F)(t;k,eta)
      =(1/2) integral_0^t exp(-a0 J_(r,t)) integral nu_sigma(dw)
            [1-cos(eta_r.w)] integral Gamma_(r,w)(d xi,d zeta)
           {b F(r;k+xi,eta_r+zeta)
              +conj(b) F(r;k-xi,eta_r-zeta)} dr.              (FMP11)

For a nonzero starting time, use the same formula with the lower limit
replaced by that time and with the actual physical-time data unchanged.

## 6. Uniform contraction, uniqueness and the actual positive-word expansion

For every bounded Borel frequency-time function `F`,

    |(T F)(t;k,eta)|
      <=||F||_infinity integral_0^t exp(-a0 J_(r,t)) |eta_r|^sigma dr
      =||F||_infinity [1-exp(-a0 J_(0,t))]/a0
      <=||F||_infinity/a0.                                   (FMP12)

The equality follows by differentiating `exp(-a0 J_(r,t))` in `r`.
It remains true when a frequency is zero; no division by that frequency is
used. The operator maps bounded Borel functions to bounded Borel functions,
by the measurable-kernel integral and the same absolute bound.

Two martingale solutions with the same initial law have bounded
characteristic-function difference `D` satisfying `D=-epsilon T D`.
Taking the supremum over ALL times in the fixed strip and all phase
frequencies gives

    ||D||_infinity<=(epsilon/a0)||D||_infinity.

Since `epsilon/a0<1`, all their one-time laws agree. This proof works for
every initial probability law and every deterministic restart time.

For completeness, one-time uniqueness yields full law uniqueness here
without assuming Markovianity in advance. Suppose two solutions have equal
joint distributions through deterministic times `t1<...<tn`. Reweight each
path law by the same bounded nonnegative product of functions of those past
states, and normalize. After `tn`, the martingale identities are preserved,
and the two new initial laws at `tn` coincide by the induction hypothesis.
One-time uniqueness for that initial law identifies the next weighted
marginal. Induction proves equality of all finite-dimensional distributions;
these determine a cadlag path law.

All subsequential cutoff limits therefore equal this one law. Tightness now
implies convergence of the entire cutoff family FMP3. The Borel maps from
start data to cutoff laws have a pointwise weak limit, which is a Borel map
to probability laws on Polish path space. Conditional martingale identities
at a bounded stopping time follow by optional sampling of the localized
bounded test martingales. Disintegrate with respect to the past and to the
starting time/state at that stopping time, using a countable test class.
Almost every conditional future law solves the corresponding restarted
martingale problem, hence equals its unique Borel law. This proves the
time-inhomogeneous strong Markov property. Equivalently, this is the standard
well-posed martingale-problem implication, whose one-time uniqueness and
finite-dimensional argument are recorded in Kolokoltsov, Section 4.10,
Theorem 4.10.1 and Proposition 4.10.1. Our argument retains the actual
physical-time dependence rather than invoking time continuity.

Iterating FMP10 gives

    Phi=sum_(j=0)^K (-epsilon T)^j G+(-epsilon T)^(K+1)Phi.   (FMP13)

For signed initial measure, actual Markov contraction gives `|Phi|<=M`.
FMP12 proves FMP4 directly. It also gives an absolutely convergent infinite
word series. At each finite order, taking absolute values, routing a
frequency label with the subprobability kernel `Gamma_(r,w)`, and then
choosing a fair sign produces the same full physical positive-word
majorant as FMR/PTF. Its total mass at order `K` is at most `a0^(-K)`.
Tonelli justifies the positive integrals; the complex integrals are
absolutely bounded by them. This supplies a direct expansion of the actual
full-activity law, without interpreting an unproved formal series as a law.

## 7. General timewise Fourier measures: removal of the FMR Lipschitz premise

For the cutoff row FMP3, FMR1--2 and its audited PTF interface already give,
on every fixed positive strip `[h,2h]`,

    integral_h^(2h)|Phi_delta(t;k,0)|dt
                         <=C M(1+|k|)^(-gamma),
    integral_h^(2h)|Phi_delta(t;k,0)|^2dt
                         <=C M^2(1+|k|)^(-gamma),            (FMP14)

where `C<infinity` and `gamma>0` depend only on the structural tuple, the
contrast reserve, and the strip. They do not depend on the cutoff or on a
frequency moment.

The full path convergence and absence of fixed-time jumps give convergence
of every fixed-time characteristic function. Fatou passes FMP14 to the
unique actual full-activity law with the SAME constants. For an arbitrary
initial signed measure, either apply the construction to its positive and
negative parts or integrate the pointwise-in-start convergence and use
bounded convergence. No uniform-in-start convergence rate is required.

Alternatively, FMP13 supplies the full actual positive-word expansion
directly, so the PTF/FMR reference argument can be applied to every finite
prefix before summing the geometric remainder. Both arguments identify the
same original law.

The positive sinc/Fejer argument from FMR now applies directly to the
limiting law's own Fourier transform and gives

    integral_h^(2h) sup_x mu_t^X(B_r(x))^2dt<=C M^2 r^gamma    (FMP15)

for positive initial data. No supremum over balls is passed through a weak
limit. This is the advertised removal of FMR5, not an assertion of density
or total variation smoothing at arbitrary contrast.

## 8. Fixed continuous envelopes: full spatial column estimates

Let `Gamma_w(d xi,d zeta)` be a Borel even subprobability kernel INDEPENDENT
of physical time, and `|b(r,w,xi,zeta)|<=1` be complex Borel and even in `w`.
Define

    q(r,x,v,w)=a0+epsilon Re integral b(r,w,xi,zeta)
                exp(i[xi.x+(zeta-r xi).v]) Gamma_w(d xi,d zeta).
                                                                    (FMP17)

This is an FMP1 row after the measurable pushforward
`(xi,zeta)->(xi,zeta-r xi)`. FMP-A supplies its actual law with full
physical activity and no moment on `Gamma_w`.

In the positive-word series of FMP13, discard the modulus-at-most-one
factor `b`, choose the recorded frequency label from `Gamma_w`, and choose
the fair sign. This is exactly the CFR fixed-center geometry, now with
continuous labels. If the backward age is `a` and the signed recorded phase
sums are `S,Z`, the incoming full clock has

    H(k)=k+S,
    eta(k,t)=a(k+S)+Z-tS.                                   (FMP18)

These are affine in the same joint latent input `(k,t)`. The label kernel is
independent of this input once the sampled physical mark is recorded.
Consequently it does not change the uniform-on-convex-cell reference
posterior. The true-horizon test is the same affine half-space `t>a_new`.
The partition, negative-volume potential, likelihood moment and common
long-interval Fourier-block calculation of CFR Sections 3--7 therefore
apply with no modification of their constants. Every sampled label is a
finite vector almost surely; uniformity in its size is already part of the
CFR affine-map estimate. Finite label cardinality is not used in these
measure-kernel integrations.

At the CFR structural small-contrast threshold this proves, for `N>=1`,

    integral_h^(2h) integral_(N<=|k|<2N)|Phi(t;k,0)| dk dt
                                  <=C M N^(-1/4),
    integral_h^(2h) integral_(N<=|k|<2N)|Phi(t;k,0)|^2 dk dt
                                  <=C M^2 N^(-1/4).          (FMP19)

The actual spatial measure therefore has an a.e.-time density with

    integral_h^(2h)||rho(t)||_(H_x^s)^2dt<=C_s M^2, 0<=s<1/8,
    ||rho||_(L_t^q C_b^alpha)<=C_(q,alpha)M,
    1<=q<1+1/(4d), 0<=alpha<(d+1/4)/q-d.                    (FMP20)

The density identification and interpolation are exactly CFR Section 7 and
AFC Section 2: use the first block bound, the pointwise bound `|Phi|<=M`,
then dyadic summation and Fourier inversion. This gives actual
arbitrary-measurable-set occupation upper estimates, with full original
tails, and constants independent of the frequency library or its moments.

This corollary retains the fixed envelope `Gamma_w`. Arbitrary timewise
`Gamma_(r,w)` is covered by FMP14--15 but is NOT placed in FMP19--20 by this
argument. The distinction is mathematical: in the backward-age reference,
an unrecorded physical-time-dependent routing kernel would reweight the
joint latent input.

## 9. Verification scope and next action

The new load-bearing steps are (i) continuous-state compactness for FMP1,
with only Borel time dependence; (ii) the bounded combined exponential
martingale test; (iii) the exact outgoing-frequency formula FMP9 and its
`epsilon/a0` contraction; and (iv) Borel restart/strong Markov identification.
These are written explicitly for independent checking. The inherited
Fourier-column calculations are not declared formally verified by reuse.

No general measurable-row extension, no all-contrast spatial density theorem,
and no unrestricted Holder estimate are claimed. The next separate action is
to retain physical interaction times in a common frequency/time reference,
first in dimension one where `(k,y=tk)` turns the timewise word geometry
affine. That action has a new initial-cell cost and needs its own proof.

## Exact inherited source bindings

- FMR v1: `research/2026-11-15-continuation/notes/alternate_bounded_fourier_measure_rows_have_spatial_power_nonconcentration.md`,
  blob `68d9efd70150f679283e132eb511add385a67936`.
- FMR audit: `research/2026-11-15-continuation/audits/spatial_audit_bounded_fourier_measure_row_extension.md`,
  blob `b3272b9488db8c2f6a54333132eb5c94c9d79437` (read in full for this interface).
- PTF v1: `research/2026-11-15-continuation/notes/alternate_recorded_physical_times_allow_timewise_fourier_routing.md`,
  blob `8e9a5b77ad8741b2d02ae86656658b522e001d1e`.
- CFR v1: `research/2026-11-15-continuation/notes/alternate_common_convex_frequency_time_reference_gives_small_contrast_spatial_density.md`,
  blob `2e3a9f0d9fbad985aba2f755fc876d95b40967ec`.
- CFR audit: `research/2026-11-15-continuation/audits/lag_audit_common_convex_frequency_time_column_estimate.md`,
  blob `d364de737e1cfd4dc1c6dacb68d2d269c0e047d7`.
- AFC v1: `research/2026-11-15-continuation/notes/alternate_absolute_fourier_columns_give_mixed_time_spatial_holder_density.md`,
  blob `e8911003f79a18cefee97b453b59452e7c199a2e`.
- CFE v1, for the preceding finite-library scope:
  `research/2026-11-15-continuation/notes/lag_full_mark_fixed_envelope_rows_inherit_small_contrast_spatial_columns.md`,
  blob `507aa2ee372ac5c58b9d1588c354b09478fbb8e7`.
- MTS v1, for the preceding quantitative Lipschitz coupling scope:
  `research/2026-11-15-continuation/notes/lag_radial_coupling_removes_the_finite_physical_activity_restriction.md`,
  blob `829a206ea3694248868a90b38d7df827371eae99`.

All statements here concern the original law and literal global transport.
The repository's exact classical target and its quantifier order are unchanged.
