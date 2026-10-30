# The selector feature obstruction also occurs at exact STF gauge anchors

Date: 2026-10-30. Author: /root/sharp_current.
Status: geometric addendum, author reconstructed. The frozen LSF source
is unchanged. No PDE or actual occupation is constructed.

LSF `current_lacunary_selector_feature_obstruction.md`, frozen
68e877f310801d9240768d572b30389b74f45a3b, explicitly used the sum metric

    d_sum=|v-v'|+|x-x'|^(1/(1+sigma)).

STF/STE's EXACT same-time normalization instead uses

    rho0=(|v-v'|^8+|x-x'|^(8/(1+sigma)))^(1/8).

Since rho0<=d_sum<=2^(7/8)rho0, LSF has a 1+O(alpha) bound in the
STF gauge, not necessarily constant one. That precision is sufficient
for logarithmic estimates, but the two exact normalizations must not be
identified. The following variant has constant ONE in rho0^alpha.
It preserves the row matrix and both full branch-plane curvature bounds;
it does not preserve LSF's global pointwise curvature bound off those
planes.

## LEG1. Smooth profiles separated from the anchor velocity

Use LSF's superlacunary frequencies, with its sign-pattern construction
performed inside a fixed interval, say [2,3], instead of [0,1]. Choose
smooth compact functions chi,g with

    chi=1 on [3/2,7/2],       supp chi subset (1,4),
    0<=chi,g<=1,       g=1 on supp chi,       g=0 near 0.

Let

    P_N(v)=chi(v) sum_(n<=N) eta_n^-beta cos(eta_n v),
    max(1,sigma)<beta<2.

Choose a fixed C0>0 larger than sup_N||P_N||_infinity. Then
|P_N(v)|<=C0 g(v). The profiles have uniform C1 and full absolute
sigma-curvature bounds. To check the cutoff contribution, expand the
second difference of chi times each cosine. The pure oscillation term
has integral at most C eta_n^(sigma-beta), the cutoff term at most
C eta_n^-beta, and the cross term is bounded by
C eta_n^-beta int min(1,|w|)min(1,eta_n|w|)nu(dw).
This last integral is at most C(1+eta_n^sigma), for example by splitting
at eta_n^-1 and one. The lacunary sums remain uniformly finite.

On all sampled v_i in [2,3] and marks w_n=pi/eta_n, both received
points remain in the plateau chi=g=1 once eta_1 is large. Thus the
exact saturated Hadamard calculations of LSF3--4 remain unchanged.

## LEG2. Exact two-plane data and their extension

On the two spatial planes prescribe

    u_0(v)=alpha[C0 g(v)+P_N(v1)],
    u_1(v)=1+alpha[-C0 g(v)+P_N(v1)],

where in dimensions above one the cutoffs also depend only on v1.
For small alpha, u0 lies in [0,C alpha] and u1 in [1-C alpha,1].
Their values at v=0 are exactly zero and one.

Within either plane, uniform C1 and bounded-range estimates give

    |u_i(v)-u_i(v')|<=|v-v'|^alpha

for all sufficiently small alpha, uniformly in N: use alpha L b<=b^alpha
when b<=1 and the bounded range when b>=1.

Across the two planes, for ANY v,w,

    u1(v)-u0(w)
       =1-alpha C0[g(v)+g(w)]+alpha[P_N(v1)-P_N(w1)]<=1.

The reverse difference is negative for small alpha. Their rho0 distance
is (1+|v-w|^8)^(1/8)>=1. Hence these entire two-plane data satisfy
the exact rho0^alpha modulus with constant one.

The metric rho0 is the ell8 product of the Euclidean velocity metric
and the snowflaked Euclidean spatial metric, so it is a genuine metric;
rho0^alpha is a metric too. The McShane infimum extension from the union
of the two planes is therefore continuous, agrees with all the data,
and has the exact global modulus. Clipping it to [0,1] preserves every
prescribed value and that modulus.

Its original two same-velocity anchors are exact. On each entire branch
plane its full velocity curvature is O(alpha), uniformly in N, because
every receiver stays on that same prescribed plane. NCF's repaired G
is affine there and has the same bound. No such curvature assertion is
made at intermediate spatial states of the extension.

## LEG3. The row lower bound is unchanged and has open sample patches

At the sampled branch states and marks, g is constant and chi equals one,
so D_w u0=D_w u1=alpha D_w P_N. The common SSN selector equals +1 on
the low branch and -1 on the high branch. Its sampled matrix is again

    [m J+a H_N; m J-a H_N].

The strict soft-threshold margin and continuity of the extended field
make each sampled equality persist on open state/mark neighborhoods.
The same paired-factor argument gives R_H>=a sqrt(N), including for
an almost-everywhere bounded Hilbert factorization.

Thus the raw selector-factor obstruction is not an artifact of using
the sum metric. What is retained in this exact-gauge variant is precise:
global sharpness, exact anchors and bounded range, full curvature on
both complete branch velocity planes, and unbounded row-feature cost.
Neither this variant nor LSF has the original ancient martingale or
actual tagged-occupation hypothesis needed for a target counterexample.
