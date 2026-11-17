# Expanded gray stopping, Gaussian fine faces, and the literal exit current

Date: 2026-11-17 UTC. Author: `/root/alternative_route`, following the
expanded-gray proposal of `/root`.
Identifier: **GGF27**, version 2.
Status: auxiliary fine-face and coefficient-variation calculation;
independent audit requested. The unrestricted target remains open.

Version 1, blob `adcda82400e3aa11c85e5c1c59907baa1be62bba`, is preserved
in the versions directory. This revision adds the actual stopped-endpoint
fidelity and implements `/root/joint_current`'s correction of the BV
chain rule at a possible time-atomic exit. The fine-face calculation is
unchanged.

The stopped population below is an unnormalized submeasure of the
actual law. It is not a new law conditioned on future survival. Its
small fine face repairs the particular parameter estimate in BPF13,
but the exact entropy debit at its true exit remains in the equation.

## 1. Native input and the earlier, expanded gray stop

Use the same fixed-alpha classical CPB/GSM realization on a structural
strip [0,T], with original field W_j, clipped field f_j, immutable bit
I, true original-box exit, and the all-mark smooth even row q_s. The
fixed GSM gray band is [1/4,3/4]. No new approximation of the row is
made. Choose

    0<delta<1/8,
    G_delta(t)={W_j(t,.)<delta} union {W_j(t,.)>1-delta}.

Stop at the first exit from G_delta, also keeping the original-box
stop. The new good sender set is a subset of GSM's old good sender
set, so its same pointwise folded coercivity holds up to this earlier
stop. At a gray exit no later than the box exit, the TRUE receiving
value lies in [delta,1-delta], including a jump into this interval.
An immediate jump from below delta to above 1-delta is not a gray
exit. It is treated by its actual fold-concavity remainder below.

Write e_j for the total fixed-alpha prelimit and box errors. The same
stopped fold calculation and sharp overshoot bounds in CPB6--11/GSM8--9
give

    E K_T <= C alpha+e_j,
    P(gray exit by T before box exit) <= (C alpha+e_j)/delta.
                                                        (GGF1)

The raw overshoot at a box exit is retained. The prescribed order is
alpha fixed, then j tending to infinity with every positive parameter
in this note fixed. In particular e_j/delta is removed in that order.

The initial law has E|f_j(0,Z_0)-I|<=C alpha+e_j. Initial gray points
are killed at time zero. Initial points in the WRONG good component
have probability at most (C alpha+e_j)/(1-delta).

The claims also apply to an actual normalized first-source cohort if
its own initial fidelity and stopped nonnegative fold/flip estimates
have already been established by FPC/CWF/NLA. A restriction to the
first actual event has multiplicity at most one. If a receiving source
jump is gray, it is killed immediately; one must not then assert that
the surviving receiver still has the unrestricted product density.
The original S, I, and later mark chronology are retained throughout.

## 2. Skipped-band flips cost O(alpha), not O(alpha/delta)

For H(a)=min(a,1-a), a<delta and b>1-delta, its one-jump concavity
remainder is

    H(a)+H'(a)(b-a)-H(b)=2b-1 >=1-2delta.          (GGF2)

The reverse flip has remainder 1-2b>=1-2delta. The full native fold
clock controls the compensator of these nonnegative remainders, with
the structural q upper/lower constants retained. Thus if N_flip counts
actual direct jumps between the two good components before the stop,

    E N_flip <= C(alpha+e_j).                     (GGF3)

This statement includes all physical receiving marks. A continuous
change between components would first hit the killed gray band.
Consequently the classifier given by the CURRENT good component
differs from the original I, on the alive population at any time, by
at most the initial wrong-component event plus N_flip:

    P(alive at t, current component != I)
                                          <=C alpha+e_j. (GGF4)

It would be incorrect to say that gray stopping alone makes the two
ORIGINAL color supports disjoint. Equation GGF4 is the exact error
which repairs that assertion. It is also unnecessary to replace the
gray stop by a tag-dependent stopping rule.

There is a stronger receiving input than the total gray-exit mass.
CPB11/GSM's clipped stopped-label estimate at the deterministic final
cap is an estimate of the actual stopped endpoint. Consequently

    E[|clip(W_j(tau,Z_tau))-I|; tau<=T]
                                           <=C alpha+e_j, (GGF4a)

where tau is this same earlier gray/box stop and its true overshoot is
retained. Initial gray exits obey the same assertion by the original
initial error. This endpoint fidelity is available for a future joint
killed-current estimate; it is not a bound on an exit-weighted Gaussian
posterior logarithm.

## 3. Sharp separation and the full kinetic Gaussian copy

The ancient same-time profile has the sharp metric modulus, and the
classical sequence approximates it uniformly on the actual box:

    |W_j(t,z)-W_j(t,z')|
        <=(1+C alpha) rho_0(z,z')^alpha+2 e_j,
    rho_0(z,z')=(|v-v'|^8+|x-x'|^(8/(1+sigma)))^(1/8).
                                                        (GGF5)

The harmless (1+C alpha) allows the inherited normalization; STF5 has
constant one before that normalization. Therefore the two good level
sets in the box are separated in rho_0 by

    h_(alpha,delta,j)
      =[(1-2delta-2e_j)/(1+C alpha)]^(1/alpha)
      >=c exp(-C delta/alpha)                       (GGF6)

after the fixed-alpha classical passage. The lower bound is used only
when the numerator is positive. Points outside the actual box have
already been removed by the true box stop.

At a fixed physical time s, observe the alive phase measure through
the GSP kinetic Gaussian in free-transport coordinates (X-sV,V).
After the invertible reconstruction (y,v)->(y+sv,v), its noise has
velocity size R and position size R^(1+sigma), with a fixed positive
definite normalized Gaussian covariance. Covariance amplitudes range
in a fixed compact positive interval. For R<h/10 its kinetic-metric
noise tail obeys

    P(rho_0(noise,0)>=h/4)
                              <=C exp[-c(h/R)^2].  (GGF7)

Indeed either the velocity noise exceeds c h or the position noise
exceeds c h^(1+sigma). Their Gaussian exponents are respectively
(h/R)^2 and (h/R)^(2(1+sigma)); the latter is larger in this range.

Use the nearer-good-set classifier of this reconstructed observation,
with a fixed tie convention. Equations GGF4--7 and the optimality of
the posterior yield for the unnormalized alive Brier risk

    B_R^alive <= C alpha+C exp[-c(h/R)^2]            (GGF8)

after j has been removed. No phase density for the underlying path
law, no conditional velocity law, and no moment estimate enters this
classification argument.

## 4. A concrete parameter choice removes the BPF fine-face penalty

Put L=log(1/alpha), and for sufficiently small alpha choose

    delta_alpha=alpha log L,
    R_f=L^(-K),
    epsilon=p-1=c_*/log L.                         (GGF9)

Choose fixed K>C+1, where C is the exponent in GGF6, and a fixed
c_*>0 small enough that 1<p<2. Then

    P(gray exit)<=C/log L ->0,
    h>=c L^(-C),
    B_(R_f)^alive<=C alpha.                        (GGF10)

The last assertion uses the superlinear Gaussian exponent
c L^(2(K-C)), which eventually dominates L.

Let P_i denote the Gaussian observed alive densities, P=P_0+P_1,
u=P_1/P, U=u(1-u), and let A_i be conditional means of any same-prior
matrix label bounded by M. Use the exact BPF density polarization R_p
and positive correction Q_p:

    R_p=int[P^p-P_0^p-P_1^p],
    Q_p=Phi_p+M^2 R_p,
    0<=Q_p<=4M^2 int P^p U+M^2 R_p.                (GGF11)

In phase dimension 2d the kinetic Gaussian supremum is C R^(-Q),
where Q=d(2+sigma). Since the alive mass is at most one,

    R_p/epsilon <= C^epsilon R^(-Q epsilon)
                       C B_R log(e/B_R),
    Q_p/epsilon <= C^epsilon R^(-Q epsilon)
                       C_M[B_R/epsilon+B_R log(e/B_R)]. (GGF12)

These are finite-measure inequalities. For the entropy estimate use
the error e(u)=min(u,1-u)<=2U and concavity of binary entropy; when
the total mass is smaller than one, adding pure-tag mass at a separate
point, or the homogeneous formula, gives the same upper bound.

At R=R_f, the density inflation R_f^(-Q epsilon)=exp(KQ c_*) is
bounded. Equations GGF10--12 give

    R_p(R_f)/epsilon ->0,
    Q_p(R_f)/epsilon ->0.                          (GGF13)

The matrix part is O(alpha log L), and the entropy correction is
O(alpha L). Both vanish. Thus the particular BPF13 obstruction for
the UNSCALED matrix potential at the old exponentially small fine
floor no longer applies to this genuinely stopped population.

At a fixed positive coarse covariance, positive masses of both colors
and uniform compact tightness give a density-polarization floor
c epsilon. Killing the vanishing mass in GGF10 preserves those coarse
mass/core bounds. One proves the floor directly by lower Gaussian
likelihoods on one common bounded observation ball. It does not require
the killed source to remain product in velocity. This paragraph asserts
only the coarse observation face, not any intervening current estimate.

## 5. The true exit current is still present

Let mu_t^i be the actual alive measure and kappa^i(dt,dz) its exit
measure at the TRUE receiving position/velocity. It includes gray
exits, true box overshoots, and any continuous hitting part. The
stopped Dynkin identity is, distributionally,

    d mu^i=A_t^* mu^i dt-d kappa^i,                 (GGF14)

with the separately declared birth measure if a source family is
being evolved. No density of kappa in physical time is assumed.
At a fixed positive Gaussian observation, let k_i be the convolution
of this exit measure. On the part with no time atom its exact BV
contribution to R_p is

    d R_p|exit
       =-p sum_i int [P^(p-1)-P_i^(p-1)] d k_i <=0. (GGF15)

In particular

    |d R_p|exit|
       <=p(p-1) sum_i int P^(p-1) log(P/P_i) d k_i. (GGF16)

For a time atom, let h_i(y) be the Gaussian observed mass removed at
that atom, and let P_i^- be the density just before its removal. Set
P_i^theta=P_i^- -theta h_i, P^theta=sum_i P_i^theta, 0<=theta<=1.
The EXACT atomic replacement for GGF15 is the secant formula

    R_p(P^+)-R_p(P^-)
      =-p int_0^1 sum_i int
           [(P^theta)^(p-1)-(P_i^theta)^(p-1)]h_i dy dtheta.
                                                        (GGF15a)

Here `P^+` is the post-removal vector `(P_0^- -h_0,P_1^- -h_1)`.
This isolates the removal from any separately declared birth
contribution. Its sign is still nonpositive, and GGF16 applies
with the same theta integral. Zero final color densities are understood
by the limit along theta<1. In the Shannon limit use
log(P^theta/P_i^theta) inside that integral. Thus no ordinary chain
rule for a nonlinear functional is asserted across an atom. An initial
gray removal may instead be included directly in the initial measure.

The factor p-1 is genuine, but the exit-weighted logarithm is not
bounded by the killed mass. After division by the coarse floor this
logarithm remains. At p=1 the corresponding Shannon debit is exactly
sum_i int log(P/P_i) d k_i.

For illustration of this algebraic distinction only, take Gaussian
color densities centered at -1 and +1, each of mass 1/2 and variance
R^2, and an exit color-0 measure of mass m centered at +1 through the
same Gaussian. Its Shannon exit debit is at least 2m/R^2, since
log(P/P_0)=log(1+exp(2y/R^2)) and its exit mean y is 1. This is NOT a
native stopped-law counterexample. It shows why a statement using only
m cannot replace GGF16.

One must also keep the correct cancellation for a jump exit. In
GGF14 the full collision gain at its true receiver and the receiver
sink kappa cancel for a killed jump. They cannot be bounded separately
by unrelated unfavorable logarithms and then called the sharp killed
current. Equivalently, the killed generator retains the pre-exit
departure loss and the gains whose actual receivers remain alive.
An estimate for this JOINT killed collision/exit current, or another
native payment of GGF16 in the complete rectangle, is still required.

## 6. What is proved, and the next calculation

GGF1--13 prove an actual-law Gaussian fine face on an earlier common
gray stop, with original-color flip error and all source conventions
explicit. They establish that the old BPF fine-floor parameter test
is repairable. They do not pay the signed matrix/density-score current,
the moving small-mark cutoff, or the exit current in GGF15--16.

The next concrete calculation is the complete binary physical/copy
identity on this alive measure, retaining the joint killed collision
term and the variable normalized small-mark matrix. A full-law Brier
budget may pay a pure label-variation term; it does not by itself give
a sign to the covariance/density-score part of that derivative.

## Exact sources

- CPB v2, `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- GSM v2, `../../2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md`,
  blob `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`.
- STF, `../../legacy-root/notes/2026-10-27a/same_time_sharp_failure_profiles_20261027a.md`,
  blob `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`.
- BPF, `../../2026-11-09-signed-current/notes/binary_polarization_matrix_potential_fine_face_gate.md`,
  blob `36bbd00ea2d52419a69c013eb4575ab9efbee323`.
- FPC, `../../2026-11-09-signed-current/notes/first_product_source_cohort_native_ledger.md`,
  blob `df7c59b45683c4dee3b570780eceb1469e283adc`; NLA v2,
  `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
- GSP27 v2, `alternative_gaussian_small_mark_power_remainder_and_scale_potential.md`,
  blob `094d26f47151a5b4b26024487a78dfb04cc01000`.

The expanded-gray/fine-face proposal is due to `/root`; the explicit
polylogarithmic choice and exit-current reconciliation were derived
here. No part of this note is a complete target solution.
