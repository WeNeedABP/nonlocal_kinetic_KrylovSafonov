# Audit of the intermediate-power law, clocks and native stopping criterion

Date: 23 November 2026 UTC. Auditor: `/root`.

Exact candidates read in full:

- IPJ37, `dbab1a19e0c740898338632ca84c38be0a37c33e`.
- IPG37, `fe04cee6ec0958b87c7891d4e7f4e89cbffe5197`.
- IPC37, `ff35328607ae43c0376ae683ae6e15cd910d6eae`.

Verdict: **NO_GAP_FOUND at the stated fixed-stage, frozen-current,
native-endpoint and conditional-closing scopes.** The complete shared
receiving/copy inequality IPC C16 remains an extra premise. This is a
written reconstruction, not formal verification of the original PDE.

## 1. The actual positive gap and source law

The auditor reread IPF35 `70e26e371c0f9e102cdb6995ff78046a0bc8a26f`.
For c=r(1-p)+kp, the concave homogeneous observed integrand evaluated
on the disjoint source vector equals u_0^c+u_1^c exactly. Its old Euler
supporting plane therefore gives a nonnegative source loss L. Integrating
against the same Gaussian/prior yields Z=N-U_c. Subtracting its source-only
term inside a paired Gaussian increment is legal because that increment
has integral zero.

The pointwise Gaussian inequality K(e-h)+K(e+h)>=2 exp(-|h|_Gamma^2/2)K(e)
then gives the sourcewise negative bound C min(kappa^2|w|^2,1)C_K(z).
Stable integration has a finite constant for each 0<sigma<2. No p or k
factor is lost in this argument. It is a bound on the negative part;
the full frozen current can have an infinite positive part.

The fixed-c power ledger genuinely pays the baseline's all-mark raw
curvature. Pair the power chain rule before using the triangle inequality:
J_c <= (c/H)sum u_i^(c-1)J_i + sum B_c^1. Since delta<=a<=q, MPB bounds
the time integral by E_c/delta. This proves the bounded-box comparison
between an actual Z optimizer and the N objective on that very history.
It does not identify their optimizer laws.

The scalar source estimate retains the real condition kp>=1. The base
test is bounded by (1-p)2^(1-p); each colored source term uses Holder and
p-1/k>=0. Their sum is at most 2cM/H, with c fixed as p decreases.

The fixed epsilon I covariance is constant in the terminal/free chart,
so it creates no boundary-copy event. Own-height bounds provide a positive
colored feature mass at each fixed k,H. Compact active support plus the
floor gives the required finite-stage Gaussian-ratio bounds. Regularizing
with a reference density using the SAME realized covariance is essential.
The resulting construction does not rely on exponential inverse-covariance
moments of the unfloored RTO law. The note correctly chooses epsilon after
a positive fine age and does not claim an unregularized optimal-law limit.

## 2. Uniform p in the two-slot passive calculation

The auditor read GFC28 `2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd` and
its audit `144bbd75bcbd0bdc388fdfd593f704d264a906b4`. IPG uses its same
entropy Young inequality but with two independent positive slots of weights
1-p,p. Dependence of their source measures is immaterial.

The translated current is exactly G2: a shift moved onto R/P_j produces
exp(z_j), and the weighted z_j sum is zero. Expanding exp(z)-1 and adding
the common Gaussian semiconvexity constant is valid because the coefficients
sum to zero. The coefficient of the base-slot logarithm has size pD and
the other has size at most D. This gives the displayed pD T_h term.

The change-of-variables identity for C_j keeps its factor m. With
K_h=-int R delta_h^2 log R, translation entropy gives 0<=K_h<=b_h E.
The two-slot expression for T_h has W=2-p. Moreover
(1-p)D_0+D_1<=D_h/p. Choosing eta=min(1,lambda/(2D)) thus consumes
at most lambda D_h/4, uniformly in p. The remaining cost is Cp b_h E.

For large marks the concave homogeneous tangent dominates the incoming
slot vector. Dividing by R gives A_0[(A_1/A_0)^p-1]-p(A_1-A_0).
Both positive row bounds and exp(x)>=1+x give a uniform Cp E debit.
Combining small and large marks proves the full Cp kappa^sigma E clock.
This argument controls the observation-integrated negative part, not a
sourcewise selected negative part. A residual row with zero lower bound
cannot use the same uniform constant.

N is increasing when an independent covariance is added, whereas kappa
decreases. The stated association applies because the physical row is
chosen after averaging the raw test, hence does not depend on the revealed
covariance. The inverse-clock estimate has size C/(c_obs tau), which is
retained. There is no unproved improvement from CpN to CpZ.

## 3. Native fine floor and coarse p-scale covariance

The auditor reread NCF35 `6e9d78fadc0ca0422e358a267e57f2a5f27a593c`.
IPC's exact decomposition Z=W+C_cross is correct. Holder gives W>=0,
and a_i<=b_i gives W<=int sum(u_i^r-u_i^c)<= (c-r)M_D/H. Opposite-color
subadditivity bounds C_cross by the two unequal-exponent overlaps.

In C5 each posterior Holder estimate cancels its literal slot power after
multiplication by R_ij. The noise exponents p and 1-p, and the height
exponents kp and r(1-p), are retained. The latter have a positive lower
bound uniform in small p. NCF's active-pair exclusion justifies its
logarithmic height bound at every scale used here. Minimizing the remaining
noise expression produces the displayed (q/2)log(2(1+q/(2theta p))) cost.
Its exponent is O(1/H), giving logarithmic fine age O(H log H+log(1/p)).
The within-color O(1/H) term is kept as a floor; it has not been discarded
from a differentiated functional.

With c_obs=c_* p^beta, substitution of variance marks a=pb makes the
Poisson measure independent of p. The capped covariance divided by p is
bounded below by its fixed-p_0 version and above by the finite almost-sure
uncapped stable covariance. Two separated time windows give positivity.
Thus a compact positive matrix band has probability bounded below. No
finite first moment of the uncapped stable mass is required.

For covariance p Sigma the exact Gaussian overlap exponent is independent
of p in the limit: p(1-p)|Delta z|^2_(p Sigma)^(-1)/2 equals
(1-p)|Delta z|^2_Sigma^(-1)/2. Its tilted output lies predominantly on the
opposite source side. The scalar lower bound used in C14--C15 is uniform
for p<=1/4. Choosing the native approximation after fixed H,p preserves
both its saturated entrance weights and the strict coarse lower bound.

## 4. The closing implication and its remaining premise

Assuming the COMPLETE C16, the associated inverse clock costs
p/c_obs=p^(1-beta). The first crossing of B/H occurs before the explicit
positive fine age; hence its integrated clock is bounded by
C p^(1-beta)[H log(CH)+log(1/p)]. Choose H large, then p small, then the
fine age, the covariance floor, and finally the native stage. All choices
have the stated order, and p^(1-beta)log(1/p) tends to zero for every
fixed sigma<2. The contradiction is conditional on C16.

IPG is only the frozen-height leading current. It neither compares live
receiving powers to that current nor pays the literal changed-decision
copy. A proposed proof of C16 must keep the upper cap, both paired mean
branches, the genuine delta J source, every receiving tail, and all
baseline/source measures. Positive frozen reserves may be infinite while
the actual live current is finite; any cancellation or allocation must
first be made on finite annuli or with a legal common regularization.
The new notes explicitly leave this mathematical obligation open.
