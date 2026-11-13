# Bounded Bellman potentials and arbitrary finite-channel law transfer

Date: 2026-11-13. Author: /root/smooth_baseline.
Version: BPF v1, frozen candidate. Independent audit requested.
Scope: an actual-law strengthening of IRB/GSM, not a communication theorem
and not a resolution of the exact target.

## BPF1. Exact inputs and order

The source statements used here are:

- IRB v1, notes/integrated_reward_bellman_envelope_on_unchanged_baseline.md,
  Git blob cc549deae27a08acc7e6b4fc69692714527c0c41;
  independent audit d73c2f526d2606b3cbe66543ca6dbd7d3484bb5a.
- GSM v2, notes/gray_band_exit_and_all_mark_smooth_baseline.md,
  Git blob 56bc611c05c4d75045a0b37a1f0ff2e354fced1a;
  root audit e3d268529c3fbc7d441cb5040415586d7461d2a2.

Fix the classical index j, its all-mark smooth baseline q=q_s, its
deterministic spatial decoder theta(t,x) in [0,1], and the common tagged
initial law. The initial hidden bit I is not an argument of q or of theta.
The color-conditioned phase laws need not be identical. Write
nu(dw)=|w|^(-d-sigma)dw, T=partial_t+v.grad_x, and
L_q F=(1/2)int delta_w^2 F q(t,x,v,w)nu(dw).
The baseline is increment-even with fixed structural lower and upper
bounds. All paths and integrals below retain the full velocity tails.

Let a>=0 be smooth, supported in the fixed future reward interval, and
int_0^H a=1. Put A(t)=int_t^H a and g(t,x)=a(t)theta(t,x).
For every finite cutoff delta and smoothing epsilon>0, IRB/GSM construct
a bounded classical function V=V_(delta,epsilon) with

    (T+L_q)V + J = -g,                 V(H)=0,         0<=V<=A<=1,       (BPF1)

where

    J(t,z)=(eta/2) int_(|w|>=delta)
       [sqrt((delta_w^2 V)^2+epsilon^2 r(w)^2)-epsilon r(w)] nu(dw),
    r(w)=min(|w|^2,1).                                                    (BPF2)

The unchanged baseline law P, including its tagged initial distribution,
satisfies, with one native error D,

    E_P int_0^H a(t)|theta(t,X_t)-I|dt <= D,
    E_P |V(0,Z_0)-I| <= D+C epsilon,
    E_P int_0^H J(t,Z_t)dt <= 2D+C epsilon.                              (BPF3)

For GSM one may take D=C alpha^kappa+o_j(1)+e_theta in the established
order, with no original constant-core cutoff. The statements below are
uniform in delta,epsilon at this fixed j. Their constants do not use
phase derivatives of q, V, theta, or W_j.

A finite-channel change is selected after q and before the
(delta,epsilon) limit. Its law must stay fixed during that limit.

## BPF2. A potential-to-moments lemma

Let Z be a time-inhomogeneous Markov process on [0,H], and k(t,z)>=0 a
measurable additive-functional density. Suppose

    sup_(s,z) E_(s,z) int_s^H k(t,Z_t)dt <= C0.                          (BPF4)

For K=int_0^H k(t,Z_t)dt, under any initial law, and every integer n>=1,

    E K^n <= n! C0^(n-1) E K.                                          (BPF5)

First prove this for bounded k. The identity for ordered integrals and
the Markov property give

    E K^n
      = n E int_0^H k(t,Z_t)
            E_(t,Z_t)[(int_t^H k(s,Z_s)ds)^(n-1)]dt.

Induction bounds the conditional (n-1)-st moment by
(n-1)! C0^(n-1), proving (BPF5). Monotone truncation removes boundedness.
For any real p>1, interpolate the p-th moment between the first and the
ceil(p)-th moments. Hence

    E K^p <= C_(p,C0) E K.                                              (BPF6)

The same statements hold from every deterministic starting time/state
and after stopping times for which the strong Markov formulation is
available. Only the deterministic-time version is needed below.

## BPF3. Three uniformly bounded future potentials

Dynkin's formula in (BPF1), from every starting state (s,z), gives

    E_(s,z) int_s^H (J+g)(t,Z_t)dt = V(s,z) <= 1.                       (BPF7)

Boundedness and the fixed-cutoff classical construction justify stopping
and then removing the spatial/velocity cutoffs. This proves (BPF4) for J,
with C0=1. It is stronger than an estimate from only the tagged start.

Define the truncated absolute curvature and full jump energy

    C_delta(t,z)=int_(|w|>=delta)|delta_w^2 V(t,z)|nu(dw),
    G_q(t,z)=int |V(t,x,v+w)-V(t,x,v)|^2 q(t,z,w)nu(dw).                 (BPF8)

The scalar inequality sqrt(x^2+b^2)-b>=|x|-b implies

    C_delta <= (2/eta)J + epsilon int r nu.                             (BPF9)

Thus its conditional future potential is at most
C_C=(2/eta)+H int r nu, uniformly for 0<epsilon<=1. Its native first
moment is <=C(D+epsilon).

For jump energy, apply Dynkin to V^2:

    E_(s,z) int_s^H G_q(t,Z_t)dt
      = -V(s,z)^2 + 2 E_(s,z) int_s^H V(J+g)(t,Z_t)dt
      <= 2 V(s,z) <= 2.                                                (BPF10)

The full nonlocal square identity is used here. No pointwise inequality
G_q<=C C_delta is asserted: that inequality would fail on affine pieces.

There is also a SMALL native first moment for the full-horizon energy.
Set Y_t=V(t,Z_t)-A(t)I. Then

    dY_t = -J(t,Z_t)dt
             + a(t)(I-theta(t,X_t))dt + dM_t,                           (BPF11)

where the predictable bracket of M is int G_q dt. Since Y_H=0 and
|Y|<=1, the quadratic identity, localized first if necessary, gives

    E_P int_0^H G_q dt
      = -E_P Y_0^2 + 2E_P int Y J dt
                      -2E_P int Y a(I-theta)dt
      <= 2 E_P int J dt + 2D
      <= C(D+epsilon).                                                 (BPF12)

Consequently (BPF6) applies separately to

    int J dt,       int C_delta dt,       int G_q dt,

with their p-th moments bounded by C_p(D+epsilon). This conclusion uses
the global bounded Bellman potential, not a derivative bound.

For completeness, (BPF11), the n=2 moment bound for int J, the bound
(int a|I-theta|)^2<=int a|I-theta|, Doob's L2 inequality, and
Y_0^2<=|Y_0| yield

    E_P sup_(0<=t<=H)|V(t,Z_t)-A(t)I|^2 <= C(D+epsilon).                 (BPF13)

## BPF4. Actual finite-channel changes

Split from the baseline's genuine jump kernel a nonnegative finite
marked channel

    K(t,z,dy) <= q(t,z,y-v)|y-v|^(-d-sigma)dy,
    gamma(t,z)=int K(t,z,dy) <= Gamma < infinity.                       (BPF14)

The inequality is between jump measures, not a reassignment of an
unmatched receiver. Enlarge the baseline probability space by the
ordinary independent thinning marks identifying this channel. Let N
denote its marked counting measure, with compensator
K(t,Z_(t-),dy)dt. The full baseline law is unchanged.

Choose a predictable multiplier rho(t,history,y) in [0,R], R<infinity.
It is common to the two colors and does not inspect the hidden bit.
It may use an independent auxiliary seed and the observed history.
Define the ACTUAL changed law P^rho by replacing K with rho K and
retaining the rest of the jump kernel. For a deterministic state-based
rho this is the usual bounded finite-rate perturbation/interlacing.
The more general predictable construction is obtained on the marked
noise space by the same likelihood.

For rho bounded away from zero, the likelihood is

    Z_H^rho
      = exp( int log(rho) dN - int_0^H int(rho-1)K dy dt ).              (BPF15)

For every p>1, the compensated exponential for multiplier rho^p and
the uniform intensity bound give

    E_P (Z_H^rho)^p
       <= exp( Gamma H sup_(0<=r<=R)
                         [r^p-pr+p-1] ) =: L_(p,R,Gamma,H).            (BPF16)

Indeed (Z^rho)^p is the exponential likelihood with multiplier rho^p,
times exp(int[rho^p-p rho+p-1]Kdt). The bounded intensities make the
likelihood a true martingale; elementary localization followed by its
Poisson exponential bound suffices. Allowing rho=0 follows by bounded
approximation (or the usual convention 0^N); no inverse likelihood is
required. In particular there is no lower-rate assumption in this
one-sided transfer.

The changed generator need not be increment-even. For fixed R the
changed process is a legitimate actual law, absolutely continuous with
respect to the full marked baseline on [0,H]. Its extra finite drift
and its full overshoot receivers are retained. This is not an
application of RRP to an enlarged even control ball.

## BPF5. Native work on arbitrary fixed finite-channel laws

Fix any exponent beta in (0,1). Apply Holder with exponents
p=1/beta and p'=1/(1-beta), using (BPF6), (BPF16), and the small first
moments in BPF3. Then

    E_(P^rho) int_0^H [J+C_delta+G_q](t,Z_t)dt
       <= C_(beta,R,Gamma,H,eta) (D+epsilon)^beta.                     (BPF17)

No phase derivative appears in this constant. In particular R may be
any fixed finite number; it is not restricted by the original
small-perturbation margin eta.

Since the square of the supremum in (BPF13) lies in [0,1], the same
argument directly gives

    E_(P^rho) sup_(0<=t<=H)
       |V(t,Z_t)-A(t)I|^2
       <= C_(beta,R,Gamma,H,eta) (D+epsilon)^beta.                     (BPF18)

For a multiplier bounded by R, the changed jump-energy kernel satisfies

    G_(q+(rho-1)K) <= max(1,R) G_q,

where this notation means the full changed jump measure, including the
possibly non-even finite channel. Thus its actual predictable
quadratic jump energy has the same bound, with another factor max(1,R).
There is no transfer of a compensator while retaining the old law.

A useful example is a Student receiver

    K(z,dy)=g0(v) r(y)dy,
    r(y)=c(1+|y|^2)^(-(d+sigma)/2),
    g0(v)=c0(1+|v|^2)^(-(d+sigma)/2),

with c0 chosen structurally so that (BPF14) holds under q>=ell.
For any bounded family of probability densities pi_(t,x)(y) satisfying
pi_(t,x)<=M r, the multiplier rho=R*pi/r gives the actual replacement
channel R g0(v) pi_(t,x)(y)dy. A compact smooth velocity receiver centered
in a fixed bounded set is admissible. Constants depend on fixed RM,
not on j or on phase derivatives. Such a receiver can be strongly biased
or accelerated without falsely declaring the resulting row even.

## BPF6. Full-mark cutoff passage on each fixed changed law

Use the monotone/local-uniform IRB sequence
delta_n downarrow0, epsilon_n downarrow0, and let V_infty be its
continuous fixed-j limit. Select K and rho independently of n.
Then P^rho is the SAME actual occupation law for every n.

For each fixed nonzero w, local-uniform convergence gives convergence
of delta_w^2 V_n and of the one-jump square. Fatou on
P^rho(domega)dt nu(dw) yields

    E_(P^rho) int_0^H int |delta_w^2 V_infty(t,Z_t)|nu(dw)dt
       <= C_(beta,R,Gamma,H,eta) D^beta,                              (BPF19)

and the analogous full baseline or changed jump-energy estimate.
The supremum-fidelity estimate (BPF18) also passes to the limit.
One may use local-uniform convergence on the almost surely bounded
càdlàg phase path; near H the deterministic envelope
0<=V_n<=A(t) gives a uniform terminal bound. This does not assert a
pointwise classical equation for V_infty.

The conclusion remains valid for any FIXED finite collection of such
channel changes or a fixed bounded predictable multiplier. It does not
justify choosing an unbounded rate R_n after the decoder's individual
derivatives and then ignoring the R_n dependence in (BPF16).

## BPF7. What this adds, and the remaining communication obligation

The strict-interior Bellman control estimate pays work only on a
uniform perturbation ball around q. BPF instead uses the global
bounded potential to obtain uniform moment bounds, then transfers
to arbitrary fixed bounded finite-channel modifications. This
includes non-even directed product receivers and their arbitrarily
large but fixed finite accelerations.

This is useful for a controlled-flight communication test. It does
not by itself prove that a high-rate-reset process has a uniform
spatial minorant. Weak or Wasserstein convergence of its positions
to a prescribed deterministic flight does not transfer an arbitrarily
oscillatory theta_j. Any subsequent proof must supply actual
time-position overlap, total-variation control, a paid trace, or
another estimate that survives the j limit.

In particular, the legal order here is:

    fixed native scale / j and baseline;
    fixed finite receiver and multiplier;
    remove Bellman mark cutoffs on that unchanged law;
    take the established native limits with that multiplier fixed;
    only then consider an additional family of receiver rates.

The full source budget, any count weights used in a Campbell identity,
and the actual first-exit/overshoot restrictions must still be stated
where a communication argument needs them. BPF supplies no automatic
terminal density and no resolution of the original Holder problem.
