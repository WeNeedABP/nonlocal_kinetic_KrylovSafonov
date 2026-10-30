# Scalar large jumps do not create an absolutely continuous phase component

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: proved corollary of the frozen HPS actual-law example.
This addresses a false phase-density route to the fixed-cutoff gate.
It is not a counterexample to spatial communication or Holder regularity.

## CPS1. Exact inherited actual law

Use HPS, ../2026-10-28-continuation/row_shell_resonance_pure_phase_singularity.md,
8f244906d70a0c2a365decf155a6e44f2c2261c4, read in full, with its two
independent audits at
1fc903ca6bb5f8b6101983b27b4e517ccd49129c and
e46d8b275a618e469bc8e4825b1a031e2ffdcf5f. Its smooth-started actual-law
input is HLS3 in counter_no_high_lp_patch_smooth_start.md,
ef6e812718d24144ccf55dd2c7dd389838b408bc, also read. The inherited
construction is used at precisely that audited scope, not reasserted
as existence for arbitrary measurable kernels.

For d=1, every 0<sigma<2 and strict stable contrast 0<lambda<Lambda,
HPS constructs an actual conservative kinetic law Q on [0,T] with

    X'=V,
    no continuous velocity martingale,
    zero symmetric-truncation drift,
    lambda<=k^Q(t,x,v,w)<=Lambda,
    k^Q(t,x,v,w)=k^Q(t,x,v,-w),

starting at a smooth compactly supported phase density. It has a
deterministic Borel set S in (0,T) times R^2 such that

    Leb_(t,x,v)(S)=0,
    integral_0^T 1_S(t,X_t,V_t)dt=T, Q-almost surely.     (CPS1.1)

Thus its full phase occupation is purely singular. Its SPATIAL
occupation is nevertheless absolutely continuous, and HPS's independent
initial velocity gives

    rho_Q(t,x)<=||g||_infinity/(T-t),    0<t<T.           (CPS1.2)

In particular that spatial density is bounded on every compact
preterminal time strip. These are the existing HPS properties.

For orientation, the coefficient is the focal lift of the shell row

    a+e sum_(j>=1) cos(M^j y)
                      1_(M^(-j)<|z|<2 M^(-j)),
    y=x+(T-t)v, z=(T-t)w,

with a=(lambda+Lambda)/2 and e=(Lambda-lambda)/2. The shells are
disjoint, so the stable bounds are fixed despite infinitely many
velocity-phase oscillations.

## CPS2. Exact scalarization at any fixed cutoff preserves the singularity

Fix 0<delta<=1 and choose c=lambda. Apply the finite-rate positive
likelihood from FAS/DLS to Q, with ratio

    gamma_t(w)=c/k^Q_t(w) on |w|>delta,
    gamma_t(w)=1 on |w|<=delta.

The changed region has finite deterministic rate at most
Lambda nu{|w|>delta}. The ratio lies in [lambda/Lambda,1].
The likelihood is a true strictly positive martingale and satisfies

    0<Z_T<=exp[(Lambda-lambda)T nu{|w|>delta}].           (CPS2.1)

Its conditional expectation at the initial sigma field is one.
Consequently P_delta=Z_T Q is an actual law with the SAME smooth compact
initial density and actual coefficient

    k_delta(t,x,v,w)
      =k^Q(t,x,v,w)1_(|w|<=delta)+lambda1_(|w|>delta).   (CPS2.2)

It retains exactly the same stable bounds and evenness. The finite
symmetric-truncation drift correction is zero.

Path-law equivalence preserves (CPS1.1), with the EXACT SAME Borel set S
for every delta:

    integral_0^T 1_S(t,X_t,V_t)dt=T, P_delta-almost surely. (CPS2.3)

Thus even the class with a completely scalar row on ALL |w|>delta can
have purely singular full phase occupation from a smooth compact
initial density. This holds for each fixed positive cutoff, not only
in a cutoff limit.

The bounded downward likelihood also transfers the spatial bound:

    rho_delta(t,x)
      <=exp[C T delta^(-sigma)]rho_Q(t,x).              (CPS2.4)

It follows that every one of these P_delta laws has bounded spatial
occupation density on each compact preterminal strip. No immutable
spatial tag is supplied by the singular phase set S.

## CPS3. Even a literal finite scalar channel with fresh marks does not propagate phase AC

Fix a nonzero smooth nonnegative jump density J(w) supported, for example,
inside {2delta<|w|<3delta}, with

    J(w)<=lambda |w|^(-1-sigma).

It is an actual finite scalar jump channel of (CPS2.2). Mark these jumps
by the usual state-independent thinning of the scalar large-jump Poisson
measure. Their innovations are independent of the past; the future
small-mark feedback may of course respond to them. Let R be their
velocity-receiver measure on a compact preterminal
time strip. Disintegrate the phase occupation as

    dt Law_(P_delta)(X_t,V_t)
       =rho_delta(t,x)dt dx pi_(t,x)(dv).

Then the actual receiver measure has density

    R(dt dx du)
       =rho_delta(t,x)
             integral J(u-v)pi_(t,x)(dv) dt dx du,

bounded by ||J||_infinity rho_delta(t,x). It is a nonzero absolutely
continuous PHASE measure, with bounded density on the strip.

Nevertheless every finite postjump weighted occupation remains carried
by S, because (CPS2.3) is a pathwise full-occupation statement. For example,
for any such marked jump time tau,

    E_(P_delta) integral_0^T
           1_(tau<t) 1_(S^c)(t,X_t,V_t)dt=0.

The receiver itself lies outside S almost surely under its counting
measure, since it is phase AC and S is phase-null. There is no conflict
with cadlag paths: S need not be closed, and an occupation carrier need
not contain jump endpoints.

This rules out a proof that infers a nonzero phase-AC component of the
future occupation solely from finite scalar reset jumps and the stable
bounds. It leaves spatial occupation and spatial-tag communication
untouched.

## CPS4. Strong scalar convergence and maximal phase-TV separation coexist

Apply the actual-law coupling CGC from
cutoff_scalar_gaussian_coupling_information_gate.md to each P_delta.
It couples P_delta to the FREE scalar law P0 from the same smooth
compact initial phase density, retaining all its large jumps, and gives

    E sup|V^delta-V^0|^2 <=C T delta^(2-sigma),
    E sup|X^delta-X^0|^2 <=C T^3 delta^(2-sigma).         (CPS4.1)

These are differences of coupled paths; no heavy-tail second moment
of either full process is assumed.

At every time, the free scalar phase law is absolutely continuous.
For this particular initial law no hypoelliptic density theorem is
needed: conditional on the independent free stable noise, the phase
is an affine translate of the invertible linear transport of the
initial smooth density. Integrating these translated densities retains
AC. Hence its phase occupation gives S zero mass.

For the normalized time-phase occupation probabilities it follows that

    TV((1/T)dt Law_(P_delta)(X_t,V_t),
       (1/T)dt Law_(P0)(X_t,V_t))=1                     (CPS4.2)

for EVERY delta>0. The same deterministic null phase carrier works for
all of them. This is an actual kinetic example of strong path
convergence without phase total-variation convergence, and it does not
depend on a cutoff-dependent choice of null sets.

Equation (CPS4.2) is deliberately a PHASE statement. Projection to
(t,x) removes the singularity in this example, as (CPS2.4) shows.
It cannot be substituted for the spatial information estimate needed
to resolve the exact target.

## CPS5. Consequence for the active gate

The fixed-cutoff problem should be approached through spatial
communication, a common-field/tag estimate, or a paid spatial
small-set bound. A full phase-Doeblin or phase-density argument from
finite scalar large jumps is false in the stated stable class.

The same scalar-large-mark hypothesis still might imply sufficient
SPATIAL communication. No result here settles that remaining
mathematical obligation.
