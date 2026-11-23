# Amplitude averaging of the whole hinge copy, with its boundary debt

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **AWC37**.
Status: proved auxiliary positive-age identities and a fixed-prior age
budget; independent audit requested. No propagation or target closure.

## 1. Sources, purpose, and the single actual law

Read the full ACD37 source
`repair_annealed_gaussian_copy_dilation_and_hinge_energy.md`, exact
`b5bca306e9c93890bfcfb041b2de0dd6b20ba282`, and its independent audit
`9b67e847d16224451470bd4d8d4038308ffed0e1`; HSL37, exact
`7a6ca0eca9566c36bd31aef0cc2f789ce284c7c5`, and audit
`5bb9e6ad83dddf869c5579cc4162cdb3a7a9b043`; HPE37, exact
`988fa0496328671ae425faede1f9ee56f8c767c1`, and audit
`132b081412c387b26b705eee181846295b51fede`; LGR37, exact
`68b66e5173ba296d528dba77fa4dbf2a2f27c958`, and root audit
`1fd41ee64c6c58e794e37e3ded763f8bd81f12b4`.

Also read the original amplitude telescope AVI,
`../../legacy-root/notes/2026-10-26/amplitude_averaged_vertical_injection_20261026.md`,
exact `700c1ccc00840737c4e2656852ab6e8de2bd6772`; HPR,
`../../2026-10-30-second-window/age_hao_zhang_primary_rectangle_reconstruction.md`,
exact `21d444640e21f14562faea66169944a3793e6160`; and the primary
Hao--Zhang article, <https://arxiv.org/html/2609.15534v1>, section 2.1
through Theorem 2.7. The latter is a local Brownian theorem. Its
coefficient-variance potential and small power parameter are not
supplied by the hinge calculation below.

Fix one classical native stage, annulus, strict source slack, positive
age cutoff, terminal family, and a compact scalar amplitude interval
0<s0<s1<infinity BEFORE constructing any optimized law. Set
W=log(s1/s0). Use the ordinary unweighted RTO Gaussian kernel with
covariance multiplied by s, and reveal s as part of the independent
observation. At each (s,N,y) use that experiment's own hinge decision.
All amplitudes and terminals share ONE physical marginal mu_t and
ONE source-feasible physical row. In particular, they are not solved
as separate nonlinear feedback evolutions and then combined.

The raw objective for amplitude selection is

    Psi_bar(t,z;mu)=W^(-1) int_s0^s1 E_N Psi_(s,N)(t,z;mu) ds/s,
    A_bar(t,z,w;mu)=delta_w^2 Psi_bar(t,z;mu).             (A1)

An optional LGR source-only term R(sum_i a_i^2-1) is added to Psi_bar
before selection if optimality for that gauge is wanted. It does not
alter any individual hinge decision. The observer average, amplitude
integral, and any prescribed terminal average all precede the raw
row maximization. There is no exchange of these operations with a
positive part or absolute value.

HSL's construction applies to this compact auxiliary family: first
add its positive output regularization at each (s,N,y). The bounded
old-loss backprojection and its annular second difference remain
uniformly bounded. On positive age and compact s intervals, HSL's
local continuity, output-tail split, and dominated convergence work
with the extra finite measure ds/(sW). Actual positive feature
masses are preserved by every feasible row, independently of s,N.
Thus the same compact-convergence/raw-value-gap passage removes the
regularization and supplies one actual law optimizing A1. This
statement is at the fixed stage and cutoff, in HSL's order of limits.
It does not assert uniformity as s1/s0 tends to infinity.

If the KCS/LGR pointwise floor comparison is also used, the base
observer intensity must be chosen small enough for ALL s in this
fixed interval. Scaling covariance by s corresponds to intensity
c s^(sigma/2) and cap s A_cap, so it suffices to impose the CPC
intensity condition at s1. This choice is made before the law.

## 2. Scalar-amplitude derivative of the optimized value

At a fixed time, hold mu and h_i=f_i+u fixed, with h_i>=0 and at
most one active cap. Let F(C) denote the integrated hinge minimum
for Gaussian covariance C. For every positive C,

    0<=F(C)<=1,                                      (A2)

because theta=0 gives sum_i(1-h_i/L)_+^2<=1. The actual positive
feature band gives a unique interior decision. Use ACD's definitions

    P_i=(1-h_i/L-s_i theta_C)_+,
    M_C(y)=int K_C(y-z) sum_i 1_(P_i>0) mu(dz),
    v_C(y)=-int K_C(y-z)(y-z)(P_0-P_1)mu(dz).

The exact envelope and integration-by-parts formulas imply, for a
symmetric covariance direction H,

    D F(C)[H]=int v_C^T C^(-1) H C^(-1) v_C / M_C dy. (A3)

At thresholds this is obtained by the weak first derivative of the
balanced decision, as in ACD; no second derivative of the hinge at
zero is imposed. The bounded Gaussian own-noise estimate justifies
output cutoffs and differentiation on positive covariance compacts.

For C_s=s C define

    E_s(C)=int v_(C_s)^T C_s^(-1) v_(C_s)/M_(C_s) dy.

Then

    s partial_s F(sC)=E_s(C)>=0,
    int_s0^s1 E_s(C) ds/s=F(s1 C)-F(s0 C).            (A4)

This is the derivative of the OPTIMIZED value, including the change
of decision. It is not an old-linear finite-copy approximation.

## 3. The physical-coordinate shear correction

An age integral at fixed physical time must keep the physical prior
fixed. It cannot silently keep the terminal shear of that prior
fixed while changing the terminal. We record this correction before
using an age telescope.

Let tau=T-t, A=diag((1+1/sigma)I_d,(1/sigma)I_d), and

    D_tau=diag(tau^(1+1/sigma)I_d,tau^(1/sigma)I_d),
    E=[[0,I_d],[0,0]], S_r=I+r E.

In ACD's terminal chart Gamma_tau has law D_tau Sigma D_tau.
In the CURRENT physical chart the covariance is

    C_tau=S_(-tau) Gamma_tau S_(-tau)^T
          has law D_tau Sigma_minus D_tau,
    Sigma_minus=S_(-1) Sigma S_(-1)^T.                (A5)

The normalized law of Sigma_minus is independent of tau. It has
all positive norm and inverse-norm moments by ACD's two-separated-
Poisson-interval estimate and this fixed deterministic shear.

Hold the physical prior and heights fixed. Differentiating the
actual future observer in these coordinates gives

    E Copy_tau F = partial_tau E F(C_tau)
                      +E D F(C_tau)[E C_tau+C_tau E^T]. (A6)

Indeed, in terminal coordinates adding age inserts the actual
boundary variance mark in direction (tau I,I). Conjugation by
S_(-tau) turns this into the physical velocity direction. The
derivative of S_(-tau) itself contributes
-(E C_tau+C_tau E^T) to partial_tau C_tau; it must be moved to the
right side as in A6. First prove this at finite future-mark cutoffs;
the positive-age Gaussian L1 small-mark bound and the ACD inverse
moments pass to the whole observer. This is an expectation identity,
not differentiation of a decreasing future covariance sample path.

Using the normalized scaling in A5, A6 is equivalently

    E Copy_tau F
      =tau^(-1) E D F(C_tau)[B_tau C_tau+C_tau B_tau^T],
    B_tau=A+tau E=D_tau(A+E)D_tau^(-1).               (A7)

This is the WHOLE literal capped copy, including finite-copy decision
adaptation. No additional copy square may be added to A7. The same
identities hold with C_tau replaced by s C_tau and the actual
amplitude-s observer copy.

## 4. Whole-copy amplitude boundary debt

Put m=lambda_min(Sigma_minus), M=lambda_max(Sigma_minus), and

    chi=2 ||Sigma_minus^(-1/2)(A+E)Sigma_minus^(1/2)||.

Thus chi<=C_sigma sqrt(M/m), and chi has every positive moment.
The norm of C_tau^(-1/2) B_tau C_tau^(1/2) equals that of the
normalized matrix in chi, by an orthogonal change of basis. It is
also unchanged by multiplying C_tau by s. Equations A3--A4 give

    E int_s0^s1 Copy_(tau,s) F ds/s
      <=tau^(-1) E[chi (F(s1 C_tau)-F(s0 C_tau))].    (A8)

The left side is nonnegative: covariance addition garbles the
experiment and cannot decrease its Bayes risk. The proof of the
upper bound did not require the individual normalized dilation
quadratic to have a sign. The correlated factor chi remains INSIDE
the expectation and has not been replaced by its mean.

For LGR's signed gauge F_R(sC)=F(sC)-R G_bar, G_bar is independent
of s and of the covariance. Its copy is zero, and

    F_R(s1 C)-F_R(s0 C)=F(s1 C)-F(s0 C).              (A9)

Amplitude integration therefore does remove gray from this one
boundary difference. It does not remove the physical derivative
or the coarse/fine boundary values of -R G_bar.

## 5. A fixed-prior age telescope, including both boundary terms

At the same fixed physical prior and heights, retain one realization
of Sigma_minus. Define

    b=(s1 M/(s0 m))^(sigma/2)>=1,
    H(r)=F(s0 m D_r^2).

The function H is nondecreasing, since its diagonal covariance is
nondecreasing in r. Positive covariance order gives

    0<=F(s1 C_tau)-F(s0 C_tau)<=H(b tau)-H(tau).       (A10)

For the upper term, s1 C_tau<=s1 M D_tau^2<=s0 m D_(b tau)^2;
the lower term follows from s0 C_tau>=s0 m D_tau^2. No pathwise
covariance order is asserted between the actual observer at two
different ages. These are deterministic eigenvalue brackets inside
the normalized one-age law coupling.

For 0<epsilon<R, the exact age identity is

    int_epsilon^R [H(b tau)-H(tau)] d tau/tau
       =int_R^(b R) H(r) dr/r
                         -int_epsilon^(b epsilon) H(r) dr/r. (A11)

It is the COARSE boundary that is positive. Consequently A2 and A8
give the cutoff-independent fixed-prior bound

    int_epsilon^R E int_s0^s1 Copy_(tau,s)F ds/s d tau
        <=E[chi log b]<infinity.                    (A12)

The required moment is finite because log b=(sigma/2)
[W+log(M/m)] and ACD supplies all positive norm/inverse moments.
The constants depend on the fixed observer parameters and amplitude
interval, not on mu,h,H,epsilon or R. The assumptions h_i>=0 and
the native disjoint active slots are used in the uniform range A2.

## 6. The actual time-terminal rectangle

Suppose one actual law was selected for the whole prescribed terminal
family as in section 1. Write Fcal(t,T) for its amplitude-averaged
hinge value, Ccal(t,T) for its complete averaged copy, and Pcal(t,T)
for its complete physical-plus-material current BEFORE subtracting
that copy. At the fixed legal cutoffs,

    d_t Fcal(t,T)=[Pcal(t,T)-Ccal(t,T)]dt.

Integrating first in physical time and then in terminal time gives

    int_epsilon^S [Fcal(T-epsilon,T)-Fcal(0,T)]dT
      =int_0^(S-epsilon) int_epsilon^(S-t)
                 [Pcal(t,t+tau)-Ccal(t,t+tau)]d tau dt. (A13)

If there are separately identified finite-variation source measures,
the same identity uses their actual integrated contributions. None
are omitted from Pcal. Equation A12 at each fixed t bounds the total
copy debit in A13 by

    W^(-1) E[chi log b] (S-epsilon).                 (A14)

The actual law may depend on epsilon through the chosen objective;
A12 is uniform over its one-time priors, so that dependence does not
invalidate this bound. No singular-age actual-law limit is inferred.
For F_R the identical copy bound holds, but its source-only gray
term must be retained in BOTH the physical current and A13's edges.

## 7. What this does and does not import from Hao--Zhang

This provides an exact amplitude/age budget for the whole capped
hinge copy on a single law, with the physical shear and both age
boundaries retained. It is stronger than replacing the copy by a
pointwise F log(C/F)/tau bound and then integrating its absolute
size blindly. It does not close the early activation gap in HSC.

Hao--Zhang telescope a DECREASING coefficient-variance potential,
and their physical estimate has a tunable factor gamma-1. Its age
telescope leaves a fine boundary that is controlled by, and absorbed
into, the same positive density-power edge. In A11 hinge risk is
INCREASING, its positive debt is coarse, and no small multiplier has
been proved. A14 is an absolute O(S) bound, not an arbitrarily small
fraction of the positive coarse entrance.

Even formally keeping the normalized observer law fixed, division
by W gives E[chi log b]/W=(sigma/2)E chi plus a nonnegative
condition-number term divided by W. Thus widening a logarithmic
amplitude window does not make this bound vanish. If the base
intensity is changed to keep the CPC floor condition at its largest
amplitude, the covariance moments and endpoint constants must also
be recomputed; they are not uniform by declaration.

The remaining useful test is an actual signed physical-current
identity in which KHG's raw gain or a bounded native coefficient
potential multiplies this boundary debt by a controlled small
factor, or pays its coarse edge. A generic radial-label potential
does not have a uniform ellipticity-only budget (APPROACHES A02).
No such factor or complete coefficient-current identity is proved
here. This note is an auxiliary interface, not a target theorem,
a native-history obstruction, or a proof that amplitude methods fail.
