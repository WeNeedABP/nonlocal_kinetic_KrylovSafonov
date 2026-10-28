# Hölder regularity for Hilbert factors with a square-Dini increment remainder

Date: 28 October 2026. Author: `/root/entropy_approximation`.
Status: complete proper-class corollary, author checked; separate interface
audit requested. The unrestricted target remains unresolved.

## EDH1. Exact conclusion and additional hypothesis

Keep every domain, kernel bound, increment symmetry, source convention and
classical solution assumption from `launch_message.txt`, with the saved
classical interface local C1 in t,x and C2 in v, derivatives continuous on
compact equation regions, and bounded measurable exterior velocities.
Write sigma=2s and

    K(t,x,v,v+w)=k(t,x,v,w)|w|^(-d-sigma).

Assume in addition, jointly almost everywhere in the local base and w,

    k(t,z,w)=<b(t,z),c(t,w)>_H+r(t,z,w),
    ||b||<=B, ||c||<=C, R_H=BC<infinity,
    c(t,-w)=c(t,w), r(t,z,-w)=r(t,z,w),                 (EDH1.1)

in a real separable Hilbert space, with strongly measurable factors, and

    esssup_(t,z in Q) integral_(|w|<1)
                   |r(t,z,w)|^2 |w|^(-d)dw <=D^2<infinity. (EDH1.2)

The full k, rather than the factorized summand, obeys the original
lambda/Lambda bounds. No derivative, spatial modulus, angular modulus,
or physical-time regularity of the factors or remainder is assumed.

Then the requested Euclidean interior estimate holds:

    ||f||_(C^alpha((1/2,1) x B_(1/2) x B_(1/2)))
       <=C_* (||f||_(L^infinity(Domain))+||h||_(L^infinity(Q))),

for some alpha in (0,1) and finite C_* depending only on

    d,s,lambda,Lambda,R_H,D.                            (EDH1.3)

Here `Domain` is the original target strip D=[0,1] x B_1 x R^d;
the distinct scalar D in EDH1.2 is the remainder-norm parameter. This
corollary adds that parameter and R_H and is not an unrestricted estimate.

## EDH2. Dependencies and new interfaces

The analytic input is EAD in `entropy_approximation_square_dini.md`:
actual phase entropy for a bounded Hilbert factor plus an actual-law
log-radial L2 remainder. Its separate reconstruction is
`entropy_approximation_square_dini_audit.md`.

The deterministic/probabilistic closure is exactly HHC3--HHC5 in
`hilbert_factorization_holder_corollary_20261027a.md`, whose detailed
arguments and source dependencies are preserved there. Its complete
fresh reconstruction is
`hilbert_factor_holder_closure_independent_audit_20261027a.md`.
That closure needs a uniform physical-time-retaining occupation modulus
for the ORIGINAL-coefficient cutoff laws in every normalized small box,
full-phase null-set occupation control, explicit Markov restart, and
vanishing classical cutoff-generator error. It does not use coefficient
factorization anywhere after the entropy/occupation input.

We verify each new class-preservation and analytic interface below.
No new Pucci kernel is selected and no actual law is replaced by a
factorized law.

## EDH3. Base representatives, extension, and finite cutoffs

Let M=Lambda+R_H. The bounded full multiplier and factor give |r|<=M
almost everywhere. By Fubini choose one Borel full-measure local base
set E on which the representation, norm bounds, evenness, original
ellipticity and EDH1.2 hold for almost every w. On the complement of E
and outside the local equation region, use total multiplier lambda,
factorized summand lambda, and residual zero. On E repair any remaining
increment-null bound/evenness exceptions by lambda in the total multiplier.
Use the corresponding change in the residual on those increment-null
sections. These repairs preserve every generator at a good base and
every increment integral, even along a singular actual base law.
The original equation is retained for almost every base, which is the
interface used after the occupation estimate.

Necessarily R_H>=lambda: if R_H<lambda then |r|>=lambda-R_H on all
sufficiently small increments at every good base, contradicting finite
EDH1.2. Balance the factor norms, so both are at most sqrt(R_H).
The extension has factors

    b_ext=(1_E b,sqrt(lambda)1_(E^c)),
    c_ext=(c,sqrt(lambda)),
    r_ext=1_E r.

Their norm product is at most R_H+lambda, and the residual bound D is
unchanged. For each cutoff delta>0 let

    k_delta=lambda 1_(|w|<delta)+k_ext 1_(|w|>=delta).

Its factor part is represented by

    b_delta=(b_ext,sqrt(lambda)),
    c_delta=(c_ext 1_(|w|>=delta),sqrt(lambda)1_(|w|<delta)),
    r_delta=r_ext 1_(|w|>=delta).

The factor norm product is at most R_H+2lambda, independently of delta.
The residual norm never increases. All total multipliers stay in the
ORIGINAL [lambda,Lambda] and are increment-even. Only the supporting
factor norm receives the displayed harmless increase.

## EDH4. Scaling and actual occupation bounds

At a kinetic dilation of velocity radius ell<=1, the factor norms remain
unchanged and the small-increment square-Dini norm is

    integral_(|w|<1)|r(t,z,ell w)|^2 |w|^(-d)dw
       =integral_(|u|<ell)|r(t,z,u)|^2 |u|^(-d)du<=D^2.

The global remainder amplitude is at most a structural constant in
Lambda,R_H,lambda after extension/cutoff. Consequently its actual
EAD remainder budget on a normalized interval [0,T_*] is at most
C T_*(D^2+M^2+lambda^2), uniformly in the original kernel, every starting
point in a normalized compact box, every delta, and every small scale.
Equivalently use the full weighted rescaling identity EAD6.2.

For fixed delta construct the exact original-coefficient cutoff law as
in HHC3: additive symmetric lambda-stable jumps below delta, plus finite
proposals above delta at intensity Lambda nu, accepted using the actual
measurable k_delta/Lambda. This literal recursion provides conservativity,
the exact even compensator, zero symmetric drift, and strong Markov
restart; no raw Borel infinite-activity uniqueness assertion is needed.
Starting in the normalized box gives the required initial beta moment,
and the stable upper bound gives the uniform moment on [0,T_*].

EAD therefore gives the actual phase occupation estimate

    integral_0^(T_*) integral rho_delta log_+rho_delta<=C,

with C depending only on the parameters in EDH1.3 and fixed normalized
geometry. For every phase-spacetime set A and every L>1,

    E integral_0^(T_*)1_A(t,Z_t)dt<=L|A|+C/log L.        (EDH4.1)

It holds after stopping by domination. It also makes every joint
Lebesgue-null base set have zero occupation from every deterministic
starting point. Before exit from a fixed velocity ball U, apply it to
A=B x U to obtain a projected modulus

    Omega(|B|)<=C sqrt(|B|)+C/log(1/|B|),

for sufficiently small positive |B|, with Omega(0)=0. Physical time has
not been erased. These are precisely the two entropy interfaces used
in HHC3--HHC5.

## EDH5. Classical comparison and geometric closure are unchanged

Apply the original essential-bound clipping to f and h. For each sign
form the bounded nonnegative normalized supersolution used by HHC4,
multiply it by a nonnegative velocity cutoff equal to one near the
stopped comparison region, and call the compact-velocity test G.
Its collision inequality retains the correct sign because the original
supersolution is nonnegative at every receiving velocity.

At the same original coefficient, centered differences give

    |(L_(k_delta)-L_k)G|
       <=C Lambda ||D_v^2G|| delta^(2-sigma)=epsilon_delta ->0

on the fixed comparison compact. Add the positive time correction
epsilon_delta(t+1). The almost-everywhere supersolution inequality
holds along the exact cutoff law because EDH4.1 pays all exceptional
joint base sets. The stopped jump formula is therefore valid from
every comparison point, including actual velocity overshoots. The
solution-dependent Hessian causes no structural constant loss: delta
is sent to zero for each fixed test and finite geometric configuration.

HHC5 now applies verbatim. Stable upper/lower characteristics provide
the finite-jump open-box support and confinement estimates. The new
projected modulus gives the high-density-to-stack implication, and
the same strong Markov restarts give its finite expansion-chain radius
bound. These are the hypotheses of the established kinetic ink-spots
recurrence. Pass delta to zero before running that deterministic
recurrence. It yields one-scale oscillation contraction with constants
depending on EDH1.3.

The class is preserved under every kinetic dilation/Galilean shift just
verified. Tail clipping in the established NB2 nested-interval induction
changes only the function and uses only the original stable upper bound.
Choose its intrinsic exponent 0<beta<min(1,sigma); its Euclidean exponent
is alpha=beta/(1+sigma). Localization and the full receiving-velocity
strip are exactly those of HHC/NB2, giving the domain and norm in EDH1.3.
No actual-law existence, phase-null-set, or projected-occupation premise
remains in this stated proper class.

## EDH6. Scope and the unrestricted obligation

The result permits an arbitrary bounded measurable nonfactorized remainder
with uniformly finite square-Dini increment norm, including discontinuous
physical and angular dependence and sparse full-amplitude radial shells.
It does not require a pointwise remainder tending to zero as |w| tends
to zero. For example, full-amplitude even annuli of summable logarithmic
width satisfy EDH1.2 even if they accumulate at zero.

The enlargement is strict at the level of coefficient classes. Take
independent Rademacher labels r_n(z) on one compact product phase cube
inside the equation domain, and let

    F_n={exp(-n-2^(-n))<|w|<exp(-n)}, n>=1.
    k(z,w)=a_0+epsilon r_n(z) on F_n, and a_0 elsewhere,

where 0<epsilon<a_0. The scalar part a_0 is a Hilbert factor with
R_H=a_0, and the remainder norm is at most
epsilon^2 |S^(d-1)| sum_n 2^(-n)<infinity. Thus EDH applies with
fixed parameters. Yet the FULL k admits no bounded Hilbert factorization:
average any prospective increment factor over each F_n with logarithmic
measure, and pair its physical factor with r_n in normalized Lebesgue
measure on the cube. Exact representation would give
<u_n,c_n>=epsilon for every n, while ||c_n||<=C and vector Bessel gives
sum_n||u_n||^2<=B^2. These are incompatible. The argument is integral
and survives almost-everywhere representations and arbitrary physical-time
dependence, separately at almost every time. It is the EAO3 calculation
with zero residual and variable positive shell widths. Extend the labels
boundedly off that cube to obtain an admissible global multiplier.

The exact target does not provide R_H,D or the asserted decomposition.
`entropy_approximation_fixed_prior_obstruction.md` shows why ordinary
finite-measure approximation alone does not supply one, even for a single
fixed prior and multiplier. The original all-order target and its exact
spatial-label/mixed-current obligations therefore remain unresolved.
