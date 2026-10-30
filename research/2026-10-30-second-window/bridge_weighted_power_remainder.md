# A finite weighted power budget for the non-Gaussian bridge remainder

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Status: proved density bound and quadratic power-error estimate; independent
audit requested. The signed incoming-velocity current is not estimated.

Inputs are [GTC](root_all_dimensional_gaussian_tilt_clock.md),
[BIE](bridge_intrinsic_coefficient_energy.md), and
[UFS](clock_universal_bridge_flux_score.md). This note pays one specific
term that the unweighted UFS estimate alone did not pay. It does not claim
that the entire power rectangle closes.

## BPR1. One actual bridge supplies velocity density at its own scale

At a fixed current common-clock mark q, condition on all frozen pre-jump
variables. They include its velocity v_0, its even row, and the transported
variance Q, with structural bounds `c q<=Q<=C q`.
Let u be the bridge fraction and let p_(omega,u) be the density of
`V=v_0+sqrt(Q)F(u,B_u)`.

The endpoint tilt is even, so `F(u,0)=0`. GTC gives uniform positive
bounds on the eigenvalues of `J=D F`; write them as a and b. Thus
`|F^(-1)(y)|>=|y|/b` and `det J>=a^d`. Also the tilted Brownian density
is at most `(Lambda/lambda)g_u`. The change-of-variables formula gives

    p_(omega,u)(v)<=C g_(C_* q u)(v-v_0),                 (BPR1)

where C and C_* are structural and common to every component. One can
first obtain variance `b^2 Q u`; replacing it by the structural larger
variance `C_*q u` changes the prefactor by a structural constant.
This is a pointwise density bound for all `0<u<1`, with no smoothness
assumption on the frozen row beyond the GTC construction.

Take any actual pre-jump probability law, with arbitrary correlations
between position, velocity and own-history row. Common convolution with
a positive full phase Gaussian covariance S gives the density m of the
observed current phase. Integrating BPR1 over that same prior yields

    m(z)<=C [G_(S+diag(0,C_*q u I_d))*mu_pre](z),
    ||m||_infinity<=C det(S+diag(0,C_*q u I_d))^(-1/2).    (BPR2)

This uses the actual bridge density as part of the smoothing. Bounding
only by the auxiliary Gaussian S would lose the following endpoint
uniformity.

## BPR2. A future transverse Gaussian direction

Work in the current physical phase coordinates (x,v). Let `h>0` and
`L_h=(-h I_d,I_d)^T`. Suppose the auxiliary covariance, which may depend
on u, satisfies

    S(u)>=b_0 L_h L_h^T,       1<=b_0<=2.                 (BPR3)

For example, b_0 can be the variance supplied by an interior point of
one future clock interval in a fixed finite size band. Additional current
or intervening clock covariance is positive and may be retained.
The two-by-two scalar determinant calculation gives

    det[b_0 L_h L_h^T+diag(0,C_*q u I_d)]
                         =(b_0 C_* q u h^2)^d.

Positive-matrix determinant monotonicity and BPR2 therefore imply

    ||m||_infinity <=C (q u)^(-d/2) h^(-d).               (BPR4)

In particular this bound is uniform as the REMAINING length of the
current bridge tends to zero, provided `u>=eta>0`. It uses no density
of the actual spatial marginal. The variance of the bridge already
traversed, q u, is what pays that endpoint.

## BPR3. The quadratic power-error budget

Let E_S be UFS's convolved non-Gaussian error density. For fixed
`eta in (0,1)`, UFS11 gives, for arbitrary measurable S(u)>0,

    q integral_eta^1 integral |E_S|^2/m dz du<=C.          (BPR5)

Set `p=1+delta`, `0<delta<1`. Since
`m^(p-2)|E_S|^2=m^delta |E_S|^2/m`, BPR4--5 give

    q integral_eta^1 integral m^(p-2)|E_S|^2 dz du
            <=C_(eta,structure) q^(-d delta/2) h^(-d delta).
                                                               (BPR6)

The bound is uniform over every admissible actual pre-jump law, its
history-dependent row, all remaining clock covariance, and every
u-dependent observation satisfying BPR3. For constant endpoint tilts,
E_S vanishes exactly, so BPR6 charges zero to purely Gaussian frozen
rows even when Q/q depends on state and mark size.

Let the common stable-clock intensity be
`nu(dq)=c q^(-1-theta)dq`, `theta=sigma/2 in (0,1)`, and define
`omega(q)=min(q,1)`. If

    d delta/2<1-theta,       d delta<1,                   (BPR7)

then BPR6 has the finite weighted integral

    integral_0^T dh integral_0^infinity omega(q)nu(dq)
       [q integral_eta^1 integral m^(p-2)|E_S|^2 dz du]
                         <=C_(T,eta,structure,delta).    (BPR8)

Indeed the current-mark integral is bounded by

    c integral_0^1 q^(-theta-d delta/2)dq
       +c integral_1^infinity q^(-1-theta-d delta/2)dq,

and the lag integral is `integral_0^T h^(-d delta)dh`.
All are finite under BPR7. There is always a structural delta>0 satisfying
these strict inequalities for every sigma<2 and finite d. If a further
current physical-time integration runs over a finite interval, its length
only multiplies the displayed bound.

Conditioning on a fixed clock and then using the actual Palm identity
preserves these bounds. The possible future terminal atom can be
restricted to a finite size band; its finite intensity and bounded
interior fraction add only a finite factor. The estimate concerns the
auxiliary observation containing that atom, not a replacement of the
actual future dynamics by Gaussian dynamics.

## BPR4. Exact remaining obligations

The quadratic expression in BPR6 is the error term that would appear
when the UFS error is paired with a velocity score and Young's inequality
is used. A matching favorable Fisher term must still be retained or
obtained in that use; BPR8 is not by itself an estimate of the complete
physical power derivative.

The universal incoming-velocity posterior in UFS13 remains. It survives
even for zero-error Gaussian frozen rows. The weighted frozen-prior
obstruction WOR is therefore compatible with BPR8 and is not resolved
by it. Starting each bridge at u=eta also leaves its incoming edge,
which must be matched to the actual chronological prior evolution.
No edge is discarded here and no raw spatial trace is asserted.

What has been paid is a genuine power-weighted, infinite-current-size
quadratic remainder from the non-Gaussian tilts, with a positive structural
power delta and without a final-current-fraction singularity. This
narrows the operational route to its signed incoming-current and edge
assembly rather than an unspecified non-Gaussian coefficient error.
