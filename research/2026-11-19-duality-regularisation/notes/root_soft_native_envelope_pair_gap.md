# A logarithmic pair gap for fixed-metric native envelopes

Date: 2026-11-19 UTC. Author: `/root`.

Status: auxiliary geometry lemma; independent audit requested. It
supplies a quantitative premise for a dual Laplace test. It does not
pay the reference-law source defect or close the exact target.

## 1. Inputs and parameter order

I read the complete native sum/difference calculation in
`mollification_focusing_union_colour_retention.md`, blob
`24a8a7425d007f8800d4ca643237b09bca4a0370`, and the constant-metric
specialization in `mollification_static_metric_one_sided_retention.md`,
version 2, blob `a58053936244ec28ab656f8e226518220c6d3d8b`.
The sum and difference inequalities, not a new normalization of the
profile, are the inputs below.

Fix the physical horizon T and put `c=T-t`. Use a fixed forecast metric

    H_Q=Q diag(I,(1+T^2)I),   Q>=1.

For the original nonnegative fields `g_(i,alpha,j)` define their
separate inf-envelopes U_i using that metric and put `W_i=min(U_i,M)`.
The original guard and the cap are chosen before the classical
limit. On the fixed compact containing every contact with height
and penalty at most M, assume the exact native inequalities

    g_0(z)+g_1(z)>=[2exp(-c_delta alpha)-1]/alpha,
    |g_i(z)-g_i(z')|<=[d0(z,z')^alpha+2delta_j]/alpha
                              +C_B |z-z'|,
    delta_j ->0 at each fixed alpha.                    (G1)

All constants in this note refer to the declared compact and guard.
If a family of Q is used, uniformity of the constants must be checked
for that family. The lemma itself fixes Q first. The metric imposes,
for two contacts at one output with total penalty P,

    |z_0-z_1|<=C_T sqrt(P/Q),
    d0(z_0,z_1)<=C_T (P/Q)^a,
    a=1/[2(1+sigma)],                                (G2)

whenever P/Q<=1. These are original physical distances: the forecast
shift is undone in both coordinates.

## 2. Uniform logarithmic gap at each fixed precision

There are constants `Q_0>=1` and `C_0` depending on the displayed
geometric constants, but not on alpha or j, with the following
property. For each fixed Q>=Q_0 choose

    Hgap=a log Q-C_0>0,        M>Hgap.

For all sufficiently small alpha, and then all sufficiently large
original j, one has at every output and every declared time

    W_0(t,z)+W_1(t,z)>=Hgap.                         (G3)

The size requirement on alpha is permitted to depend on the already
fixed Q and on the source compact. This is the original j-first
limit at fixed alpha, followed by the outer alpha limit.

Proof. It is enough to rule out an output with `W_0+W_1<Hgap`.
Neither envelope is then capped. Choose exact contacts, or first
arbitrarily close contacts and pass their error to zero. Write
`P=P_0+P_1`. Nonnegativity gives `0<=P<Hgap`, and the guard confines
both original contacts to the declared compact. For Q_0 large,
`Hgap/Q<=1`.

Let `Pbar=max(1,P)`. Equations G1--G2 give

    U_0+U_1 >= P
       +[2exp(-c_delta alpha)-1
                       -(C_T(Pbar/Q)^a)^alpha-2delta_j]/alpha
       -C_B C_T sqrt(Hgap/Q).                       (G4)

Replacing P by Pbar only in the distance bound avoids a singular
logarithm at P=0. At this FIXED Q, the number Pbar lies in the
compact interval `[1,max(1,Hgap)]`. Thus the bracket in G4 converges
uniformly, j first and then alpha, to

    a log Q-a log Pbar-log C_T-2c_delta.

Choose the total error in this convergence at most one. Also enlarge
Q_0 if needed so `C_B C_T sqrt(Hgap/Q)<=1`. Since

    P-a log(max(1,P))>=0   for all P>=0

(here `0<a<1`), G4 proves

    U_0+U_1>=a log Q-log C_T-2c_delta-2.

Take `C_0>log C_T+2c_delta+2`. This contradicts the assumed strict
inequality. Compact-uniform versions of G1 give the statement
uniformly in t. If one starts with approximate contacts, their
additive error is absorbed in the strict choice of C_0. This proves
G3 without asserting terminal contact fidelity. All original
receivers remain in the source construction.

## 3. Soft cross products before taking an envelope

At two original contacts of distance `0<d0(z,z')<=1`, G1 gives

    g_0(z)+g_1(z') >=
        [2exp(-c_delta alpha)-1-d0(z,z')^alpha-2delta_j]/alpha
                           -C_B |z-z'|.             (G5)

For each fixed such pair and fixed kappa>0, define
`h_i=exp(-kappa g_i)`. Taking the prescribed limits in G5 gives

    limsup h_0(z)h_1(z')
          <=exp[kappa(2c_delta+C_B|z-z'|)] d0(z,z')^kappa. (G6)

This is a soft two-field relation, with an explicit power, inherited
from the sharp native modulus. It is not an individual Holder bound
for either field, nor an estimate under a freshly reweighted law.
Near zero distance the finite-alpha version G5 is the formula to
use; no uniform-in-distance logarithmic expansion is assumed.

## 4. Exact dual Laplace gate and its unresolved cost

The constant-upper-reference note
`duality_upper_reference_exponential_doob_source.md`, blob
`f703ca48fd31206e10fc6d41f8283c43878b4954`, proves that each W_i with
its legitimate original source satisfies

    E_(P_i) exp(-kappa W_i(t0))>=exp(-A_i),

at an own zero entrance. If the two explicit reference endpoint laws
have common mass b, G3 implies

    exp(-A_0)+exp(-A_1)
                        <=2-b(1-exp(-kappa Hgap)).    (G7)

A contradiction would follow from the strict reverse of G7. This
statement does not require identifying the two Doob-transformed
laws: both expectations in the comparison use their declared
constant reference laws.

The cost still contains the actual stable curvature debit. With
`K_*<=Q(1+2T^2)` and fixed contrast it has order
`T(kappa Q)^(sigma/2)`, besides `kappa ST`. Thus G3 supplies a
logarithmic separation in Q while a crude source bound is a power
of Q. The lemma does not make this tradeoff disappear. A
contact-sensitive source, a paid regularization rectangle, or a
stronger source/communication comparison remains necessary.
