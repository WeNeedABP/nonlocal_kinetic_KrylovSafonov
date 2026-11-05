# Audit of the large-power capped native barrier

Date: 2026-11-04. Auditor: `/root/kinetic_regularization`.
Source: `core_large_power_capped_native_barrier.md`, frozen Git blob
`c150a01ce3d432a1e09508da04ee05964069d077` (MCB).
Result: **NO_GAP_FOUND in the stated source-lemma scope**.

The audit reconstructed MCB from its full source and the full corrected
ATP note, frozen `37a3b5ea95e200f7536ecf76bb6f27d94f758088`.
The polynomial power cost is valid. It does not resolve the temporal
contact problem or the ratio-gradient cancellation calibration.

## 1. Uniform positivity and the actual receiving cap

For `M>=2>sigma`,

    Psi_M=V^sigma[1+(Y/V)^M]>=max(Y^sigma,V^sigma).

Thus ATP's additive time/phase range split gives positivity with K
independent of M. The second receiving range estimate can use the
fixed exponent `gamma=sigma/2`, because `alpha<sigma/8=gamma/4`.
The logarithm in the original range is absorbed into that strictly
larger phase exponent; no time-phase product is silently replaced
by a sum. ATP2 supplies the sum before this absorption.

Writing `R=Y+V>=V>=1`, the receiving phase factor satisfies

    (R+|q|)^gamma/(ell+Psi_M)
       <=C R^(gamma-sigma)(1+|q|/R)^gamma
       <=C(1+|q|/V)^gamma.

The time summand is bounded by one after the same division. Hence
MCB6 is uniform in M and in the horizon. At large marks the original
native deficit, rather than the artificial barrier, supplies the
integrable lower cap.

## 2. Explicit logarithmic derivative bounds

With `r=Y/V` and `f=r^M/(1+r^M)`, the exact derivatives of
`sigma log V+log(1+r^M)` give MCB7--8. The only possible small-Y
loss is controlled by

    f Y^(-j)=V^(-j) r^(M-j)/(1+r^M)<=V^(-j), j=1,2.

This remains true at M=2. The squared gradient term in the Hessian
uses `f(1-f)<=f`; the mixed products are bounded by the sum of the
two squared factors. Consequently

    |D_v log Psi_M|<=CM/V,
    |D_v^2 log Psi_M|<=CM^2/V^2,
    |D_v^2 Psi_M|<=CM^2 Psi_M/V^2,

with constants independent of M.

On the receiving ball of radius `c_*V/M`, the source and receiving
V are comparable. Integrating the first logarithmic derivative along
the receiving segment gives a bounded ratio of barrier values, with
an exponent of order one. This is the precise reason that the
second-difference estimate has no exponential dependence on M.

## 3. The power of M and the source signs

The small-mark barrier payment is exactly

    (M^2/V^2) integral_(|q|<=c_*V/M) |q|^2 nu(dq)
       <=C M^sigma V^(-sigma).

The paired logarithmic contact contributes at most `Cb^(sigma/2)`
adversely; its linear-gradient cosh is kept until after pairing.
The intermediate-mark rate between `c_*V/M` and V is
`O(M^sigma V^(-sigma))`. Beyond V, MCB6 and `gamma<sigma` give
`O(V^(-sigma))`. These are the displayed powers in MCB14.
No integral of the full artificial barrier generator is taken.

The exact identities

    T Psi_M=-(M/(1+t))chi Y^M V^(sigma-M),
    T(-log u)=L_k W/u-g/u-K alpha ell'/u-K alpha T Psi_M/u

give the favorable spatial term and the adverse time term with the
signs stated in MCB2. The bound `ell'<=C` is uniform for
`alpha/sigma<1/8`; positivity and `Psi_M>=V^sigma` then absorb
its debit into `CV^(-sigma)`.

For the sum logarithm, varying one velocity coordinate changes
only its own native field and its own barrier. The denominator is
Z throughout, and `K alpha Psi_i/Z` is uniformly bounded. The
other coordinate does not create a receiving contribution. Summing
the two original marginal row calculations proves MCB3 without an
unpaid factor or a substituted row.

## 4. Contact and limitation

The finite receiving-ball passage is justified after fixing the
contact compact, alpha and M. The original range cap provides an
integrable adverse tail majorant independent of the native classical
index. The index must still be taken after the compact has been
chosen; MCB does not exchange a future-time supremum with that limit.

The conclusion is an explicit `CM^sigma Delta^(-sigma)` source
price when both velocities are comparable to Delta. The favorable
phase transport may be retained. This source lemma alone does not
control the total velocity gradient of a proposed penalty and does
not exclude its future-time or parameter-optimization saddles.
