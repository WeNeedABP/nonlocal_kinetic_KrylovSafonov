# Full natural-row positive determinant budget and the exact ridge divergence cost

Date: 2026-11-17 UTC. Author: /root/fourier_contrast.
Identifier: **NPB26**, version 2, frozen for independent audit.
Version 2 adds the exact inherited NML moment provenance only.
Status: proved application of the sourced compensated-integrability
theorem. The negative determinant budget remains OPEN.

This supplies the positive determinant side of the NME/MPE interface
for the SAME full natural row. The external compensated-integrability
theorem is inherited from PWI and was checked again in its primary
source. No conditional covariance floor or spatial density is inferred.

## 1. Actual moment hypotheses and external theorem

Fix a normalized ordinary conservative natural continuation on a
deterministic interval [S,T], with X'=V and the same complete row

    Q=q g(v+w)/g(v),       g=c<v>^(-d-sigma),
    lambda<=q<=Lambda,    q(v,w)=q(v,-w).

All physical marks and the canonical natural drift remain. Suppose

    d+2sigma>2.

The genuine eta product birth and the full natural Lyapunov argument
supply uniform second moments and hence finite first moments at both
true endpoints. Also |L_Q V|<=C<V>, so

    D_0=2+E|V_S|+E|V_T|+int_S^T E|L_Q V|dt <infinity. (NPB1)

The fixed-strip native moments bound D_0 structurally. No third moment
is needed for the positive budget in this note; NME's separate entropy
flux calculation retains its stronger moment hypothesis.

External input: Denis Serre, `Compensated integrability. Applications
to the Vlasov--Poisson equation and other models in mathematical physics`,
arXiv:1803.02641v3,
https://arxiv.org/pdf/1803.02641v3,
Theorem 2.2 and its measure-valued extension on printed page 6; the
determinant-measure convention is on printed page 5. These exact
statements were reopened and read during this run.

In dimension n>=2, the theorem and its whole-space cutoff reduction
give, for a finite positive symmetric n-by-n matrix measure A with
finite row divergence,

    ||(det A)^(1/n)||_(L^(n/(n-1)))
                            <=C_n ||Div A||_TV.        (NPB2)

The determinant measure uses any common dominating positive measure
and is independent of that choice. The theorem guarantees that it
has the stated Lebesgue density. NPB2 is an external theorem, not a
consequence of a formal determinant computation.

The same exact input and cutoff reduction were already recorded in
PWI, blob `1d762b3b0f152ea96e8d4ef8a0125599f144223c`, which was
read in full.

## 2. Unweighted actual spacetime block measure and true boundaries

Let mu_t(dx,dv) be the actual phase law. Define its time-retaining
spacetime moment measures on S<t<T,

    rho=dt int mu_t(dx,dv),
    j=dt int v mu_t(dx,dv),
    P=dt int v tensor v mu_t(dx,dv),

and extend them by zero outside this interval. The positive symmetric
(d+1)-by-(d+1) matrix measure is

    A_0=[[rho,j^T],[j,P]]
        =dt int (1,v) tensor (1,v) mu_t(dx,dv).       (NPB3)

It has finite total mass by the second moment. The exact uncolored
moment equations give row divergence consisting of

    interior: (0, dt int L_Q V mu_t(dx,dv)),
    initial face:  delta_S tensor (rho_S,j_S),
    terminal face: -delta_T tensor (rho_T,j_T).       (NPB4)

Here rho_S,rho_T are the actual spatial endpoint probabilities and
j_S,j_T their true first-velocity moment measures. Formula NPB4 fixes
the endpoint signs after extension by zero. Their total variations
give ||Div A_0||<=D_0. No artificial stopping, velocity cutoff, or
new endpoint law has been introduced.

To see the whole-space use of NPB2 directly, multiply A_0 by smooth
nonnegative spacetime cutoffs chi_R equal to one on a growing ball,
with |grad chi_R|<=C/R. The added divergence is bounded by
C||A_0||/R. Apply the bounded-domain theorem in a larger ball, where
the cut tensor has zero exterior normal trace, then pass by Fatou.
The true time faces in NPB4 remain inside that finite divergence.

For clarity, disintegrate the unsmoothed occupation over (t,x) as
rho(dt,dx)pi_(t,x)(dv). Its conditional covariance Sigma_0 has finite
entries rho-almost everywhere. The determinant measure is

    (det A_0)^(1/(d+1))
             =(det Sigma_0)^(1/(d+1)) rho.            (NPB5)

If rho=r dt dx+rho_s is its Lebesgue decomposition, NPB2 implies

    int r^(1+1/d)(det Sigma_0)^(1/d)dt dx
                                  <=C_d D_0^(1+1/d),
    det Sigma_0=0   at rho_s-almost every point.       (NPB6)

This is a weighted statement, including the singular determinant
conclusion. It does not exclude rho_s, because conditional covariance
can degenerate on that part. It is the unweighted-velocity full-natural
application of PWI's already established matrix mechanism.

## 3. Spatial observation and positive covariance ridge

Use NME's actual observation

    K_a=k_(epsilon_0)*gamma_(2a),       epsilon_0>0, a>=0.

Convolve A_0 only in the physical spatial coordinates. On S<t<T let
m,j_a,P_a be the resulting densities and set

    u=j_a/m,       Sigma=P_a/m-u tensor u,
    C=Sigma+zeta Id,       zeta>0.

The positive ridged spacetime tensor is

    A_zeta=[[m,j_a^T],[j_a,P_a+zeta m Id]].            (NPB7)

It is again extended by zero outside the SAME true time interval.
The convolution preserves positivity and does not increase the
total variation of the divergence or the true endpoint columns.

The added block has zero first row AND zero first column. Its ONLY
new row divergence is the spatial vector

    (0,zeta grad_y m)  on S<t<T.                     (NPB8)

In particular it adds no time-endpoint trace. This would not be true
for an arbitrary change of the spacetime tensor.

The observation derivative satisfies

    int |grad_y m(t,a,y)|dy
       <=||grad K_a||_1
       <=C/epsilon_0,

uniformly in a. For a>0 one may alternatively use C/sqrt(a).
Consequently

    ||Div A_zeta||_TV
       <=D_0+C_d (T-S)zeta/epsilon_0.                 (NPB9)

Every receiving tail remains in D_0. The estimate does not replace
the actual moment law by a reference velocity distribution.

## 4. Exact positive determinant budget

The block determinant is exactly

    det A_zeta=m^(d+1)det C.

Apply NPB2 in spacetime dimension d+1 to NPB7--9. With q_*=1+1/d,

    BOX:
    int_S^T int m^(q_*) (det C)^(1/d)dy dt
       <=C_d [D_0+C_d(T-S)zeta/epsilon_0]^(q_*).      (NPB10)

Thus the positive budget is uniform over a>=0 and
0<zeta<=L epsilon_0, for any fixed L. No lower bound on Sigma
has been used. All constants retain the actual endpoint and drift
budgets of NPB1.

A compact time cutoff could be used instead of the sharp interval,
but then its exact derivative contributes the corresponding first
moment term to Div. For an injected or recent population, the actual
moment source likewise contributes to Div and must be retained.
NPB10 has not erased such a source by calling it conservative.

## 5. Conditional negative-budget interface

At q_*=1+1/d, NME's inverse-pressure production has the power

    B_minus=int_S^T int m^(q_*) (det C)^(-3/(2d))dy dt.

If, in addition to the unconditional NPB10, this B_minus is uniformly
bounded along a sequence of actual observations, exact Holder gives

    int_S^T int m^(q_*)dy dt
                 <= B_plus^(3/5) B_minus^(2/5),       (NPB11)

where B_plus is the left side of NPB10. The determinant powers cancel
because (3/5)(1/d)+(2/5)(-3/(2d))=0.

This is the inherited MPE interpolation with its positive side now
paid under the full natural row. The negative side is NOT proved:
NME retains the signed third-pressure flux and the complete ridge
and auxiliary-noise terms.

To infer an unsmoothed time-retaining spatial L^(q_*) density, one
would need a uniform bound such as NPB11 while BOTH actual spatial
smoothing scales tend to zero, for example epsilon_(0,n)->0 and
a_n->0, with zeta_n<=L epsilon_(0,n). Weak compactness in L^(q_*)
and the distributional convergence of the probability observation
kernels then identify the limit with the actual spatial occupation.
Keeping a>0 fixed proves a property of an already smoothed law and
does not meet that obligation.

No comparison of two initial laws or common-measure overlap follows
from this density interface alone.

## 6. Provenance and continuation

PWI already supplies the positive-matrix determinant mechanism and its
precise external theorem. MPE, blob
`2cfd792ddee298a6fb368978e95f2f5f427ad6a4`, already supplies the
positive/negative determinant interpolation and its open pressure
obligation. NVR/BCV supply the actual natural full-tail first/second
moment and drift estimates. The scoped additions recorded here are
the unweighted full-natural block matrix with its actual time faces
and the exact zeta grad m divergence cost for the positive ridge.

This does not upgrade the entire phase law to a density. It does not
assume a conditional covariance floor. The next useful action is to
pay NME's negative determinant production with its full signed
third-pressure, noise, and endpoint terms; the positive determinant
budget is now explicit.

### Inherited moment provenance added in version 2

The complete earlier NML v2,
`research/2026-11-13-continuation/notes/sharper_natural_path_moments_and_fixed_dimension_lift.md`,
blob `4e3c82f3e99140dcb5623cce6f500514d923e758`, was also read in full.
NML9--13 already give the sharp full natural path-supremum moments
p<d+2sigma, including fixed count weights. BCV's displayed Lyapunov
calculation is an independent reconstruction of that inherited input.
No moment-range or fixed-dimensional lifting novelty is claimed here.
NML's exact stopped likelihood and dimension-lift scope remain as stated
there; the present matrix application does not identify a projected
higher-dimensional natural posterior with a lower-dimensional one.
Version 1 is preserved at blob
`1aff6da9550216b94bb85c7d022890844f31ba98`; no mathematical formula
or conclusion is changed in version 2.

Storage: GitHub blob only; parent owns tree and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
