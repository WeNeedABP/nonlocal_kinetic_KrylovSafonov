# Increasing Gaussian amplitudes: an N-sized face and an equally large copy

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: exact fixed-prior Gaussian diagnostic. It identifies why the new sublinear prescribed-amplitude bound does not by itself pay the entire characteristic Gaussian copy. It is not a counterexample to an actual-law communication theorem.

## 1. The potentially useful N-sized face

The sublinear band theorem `mollification_sublinear_gaussian_amplitude_bridge.md`, blob `2ca5fc374ea577b8e3f6d1b3c46c62013cb0a367`, was read completely and independently audited at `586ae8d2a8b4057834851a795f7c221fc9a05543`. Its fixed-family conclusion is

    sum_(j=1)^N theta_j F(theta_j)<=C_beta M N^(1-beta),

for every fixed beta<1 and dyadic amplitudes. The potential differences in that theorem must belong to the SAME family.

There is a genuine way to produce an N-sized coarse/fine face: take increasing amplitudes `theta_j=2^j theta_0`, and choose the common fine age AFTER fixing the finite amplitude list. Every coarse Gaussian observation can have a fixed positive two-colour overlap, whereas all the fine observations can still resolve the original disjoint coloured measures. Thus the sum of their coarse/fine differences can be order N. This is stronger than merely observing that binary entropy is bounded.

The issue is that the complete Gaussian copy can also be order N. The example below has fixed labels, balanced masses, compact support, and the invertible full kinetic shear. It does not use a changing coefficient label or a spatial projection.

## 2. Exact kinetic Gaussian calculation

Work in one velocity dimension. Write `a=2/sigma>1` and use the complete HAO covariance convention: a heat matrix C means ACTUAL covariance `2C`. At age r,

    M_r(x,v)=(x+rv,v),
    Gamma_r=int_0^r s^(a-1) D_s D_s^T ds,
    D_s=(s,1)^T.

After undoing the determinant-one shear, the covariance is

    Sigma_r=M_r^(-1) Gamma_r M_r^(-T)
       =[[2r^(a+2)/(a(a+1)(a+2)), -r^(a+1)/(a(a+1))],
         [-r^(a+1)/(a(a+1)), r^a/a]].                       (I1)

These formulas are HAO(13), whose complete proof `76724138506cf16803e04fc7a75944d89e85531f` was reopened. In particular `Sigma'_r>0` for a>1.

Fix the two phase measures

    nu_0=(1/2)delta_(0,-1),  nu_1=(1/2)delta_(0,1).

Let `n_i=G_(theta Sigma_r)*nu_i`, `p=n_0+n_1`, `b=n_1/p`, and

    E_theta(r)=int p b(1-b),
    F_v(theta,r)=int p |partial_v b|^2.                     (I2)

This is exactly the Brier risk of the forward observations
`G_(theta Gamma_r)*(M_r)_#nu_i`, after the invertible shear.

The elementary inverse entries are

    (Sigma_r^(-1))_vv=2(a+1)r^(-a),
    (Sigma_r^(-1))_xv=(a+1)(a+2)r^(-a-1).                 (I3)

Equal Gaussian covariance and means differing only in the v direction imply that `grad b` is a scalar multiple of `Sigma_r^(-1)e_v`. Consequently all integrands share one nonnegative scalar factor. Differentiating the inverse entry in I3 gives

    (Sigma_r^(-1)e_v)^T Sigma'_r (Sigma_r^(-1)e_v)
                      =2a(a+1)r^(-a-1).                    (I4)

The exact heat identity and I3–I4 therefore yield

    E'_theta(r)=2theta int p grad b^T Sigma'_r grad b,
    theta r^(a-1) F_v(theta,r)
                         =((a+1)/a) E'_theta(r).             (I5)

The left side is precisely the HAO Gaussian copy direction: before undoing the shear, the derivative is in direction `D_r`; after undoing it, that direction is vertical. There is no covariance-direction estimate in I5: the ratio is exact for this pair.

## 3. The full copy has linear size in the amplitude count

The risk of an equal two-Gaussian mixture depends only on the Mahalanobis separation. Here it is a function of `theta r^a`, and

    E_theta(r)->0 as theta r^a->0,
    E_theta(r)->1/4 as theta r^a->infinity.                  (I6)

For example the first limit follows by classifying with the Gaussian likelihood ratio, whose error tends to zero; the second follows by rescaling to a common unit covariance and letting the standardized means coalesce. Both are elementary bounded-convergence statements.

Fix a macroscopic coarse age R>0 and choose theta_0 so that `E_(theta_0)(R)>=e_0>0`. Then every increasing dyadic amplitude has the same lower bound, by data processing under further common Gaussian convolution. For each finite N choose epsilon_N>0 such that

    theta_N epsilon_N^a<=s_0,

where s_0 is small enough to make every `E_(theta_j)(epsilon_N)<=e_0/2`. Integrating I5 gives the explicit lower bound

    sum_(j=0)^N int_(epsilon_N)^R
           theta_j r^(a-1) F_v(theta_j,r)dr
       =((a+1)/a)sum_(j=0)^N
                      [E_(theta_j)(R)-E_(theta_j)(epsilon_N)]
       >=((a+1)/(2a)) e_0 (N+1).                           (I7)

Thus an N-sized increasing-amplitude face is compatible with an N-sized copy under the strongest fixed-family assumptions. A purported `o(N)` bound for this entire copy based only on the auxiliary sublinear amplitude theorem is false.

The elementary scale accounting agrees with I7. Resolving the largest amplitude requires `log(1/epsilon_N)>=cN-O(1)`. A pointwise amplitude bound of order `N^(1-beta)/r`, integrated over that age range, does not become `o(N)`. The varying age transitions are not one additional free telescoping resource.

## 4. What remains open rather than disproved

This is a static observation calculation, not a kinetic solution with zero collision cost. In the actual problem the original stable current, its true row/coefficient labels, and the source-paid square-root bridges remain present. A successful increasing-amplitude proof could still absorb the copy by a genuine native coercive term or cancel it in a signed multi-parameter identity. I7 says that the bounded Gaussian observation potential alone cannot perform that absorption.

The full-phase inverse shear does remove the spatial-projection current identified in `duality_spatial_gaussian_amplitude_comparison_and_surviving_current.md`, current blob `c3c29f162c73219b5f4a898f085c817c734077d3`. It does not remove the Gaussian copy. Likewise the new current-weight feature freezing and the quantitative native history-risk estimates address their declared source/history terms; they do not change I5–I7.

The next useful test is an exact actual-current identity that compares the original mark contribution to this copy while retaining the q-dependent coefficient feature. An assumed same-amplitude Bernstein bound or an unrecorded change of the current law would not provide such a test.
