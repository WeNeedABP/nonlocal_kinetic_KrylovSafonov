# A rare-color symmetric predictor has square-root first absolute loss

Date: 2026-11-17 UTC. Author: `/root/fourier_contrast`.
Identifier: **RAL26**, version 1.
Status: complete snapshot calibration; independent audit required.

Uniform conical features and the optimal symmetric matrix predictor
do NOT imply that the first absolute prediction loss is bounded by
a constant times scalar Brier risk. The Euclidean deviation term
retained in NCM26 is order one in this example and must not be
discarded. This is finite-dimensional snapshot algebra, not an
actual native kinetic counterexample.

## 1. Exact compact bounded-chart example

Fix 0<a<1 and 0<b<1, and write A=ab and D_p=1+A^2 p(2-p).
Let the color masses be P0=1-p and P1=p, with 0<p<=1/4.
Use the normalized chart

    psi(v)=(1,a beta(v))/sqrt(1+a^2),    beta(v)=v/<v>.

Under color zero take beta=+b sqrt(p) and beta=-b sqrt(p)
with equal conditional probabilities. Under color one take beta=b.
All physical velocities are in the fixed compact interval

    |v|<=b/sqrt(1-b^2).

To compute W, omit the common feature normalization for a moment.
The color feature matrices are exactly

    M0=(1-p) diag(1,A^2 p),
    M1=p [[1,A],[A,A^2]],
    M = [[1,Ap],[Ap,A^2 p(2-p)]].

Their total determinant is 2A^2 p(1-p)>0. Solving
MW+WM=2M1 gives

    W=[[x_p,y_p],[y_p,z_p]],

    x_p=p[2+A^2 p(1-p)]/(2D_p),
    y_p=A p(3-p)/(2D_p),
    z_p=[1-p+2A^2 p]/(2D_p).                            (RAL1)

Direct substitution into the three scalar Sylvester equations
verifies these formulas. Multiplying all M_i by 1/(1+a^2)
does not change W. As p decreases to zero,

    x_p=p+O(p^2),
    y_p=(3A/2)p+O(p^2),
    z_p=1/2-p/2+O(p^2).                                 (RAL2)

In particular z_p>=1/4 for p<=1/4. This also follows directly
from z_p>=(1-p)/[2(1+2p)].

Let

    L1(p)=sum_i P_i E_i |(iI-W)psi(V)|,
    B(p)=p(1-p).

The second components of W(1,+/-A sqrt(p)) are
y_p+/-z_p A sqrt(p). Hence

    L1(p)
      >= (1-p) z_p A sqrt(p)/sqrt(1+a^2)
      >= [3A/(16sqrt(1+a^2))]sqrt(p).                   (RAL3)

The first inequality uses
(|u+t|+|u-t|)/2>=|t| and keeps only the common color.
Therefore L1(p)/B(p) tends to infinity.

The exact leading order is

    L1(p)=[A/(2sqrt(1+a^2))]sqrt(p)+O(p).               (RAL4)

Indeed each common-color error vector, divided by sqrt(p),
tends to (0,+/-A/2)/sqrt(1+a^2), while the rare-color contribution
is bounded by a constant times p. Thus this is genuinely a
square-root first-loss scale, not merely a loose Cauchy bound.

The quadratic matrix risk remains comparable to B by SMB26.
For example before normalization,

    R(p)=p(1+A^2/2)+O(p^2).

There is no contradiction between that order-p square loss and
the order-sqrt(p) first absolute loss.

## 2. The negative Euclidean term stays large

For this same predictor, NCM's Euclidean loss is

    T(p)=(1-p)Tr(W^2)+p Tr((I-W)^2)
        =Tr[(W-pI)^2]+2p(1-p).

By RAL2,

    T(p)->1/4.                                         (RAL5)

Also T(p)>=(1-p)z_p^2>=3/64 for p<=1/4.
The problematic first loss is therefore accompanied by a
nonvanishing negative deviation term in NCM16. The example
rules out an estimate by risk ALONE; it does not rule out a
bound that spends a suitably controlled part of T.

## 3. The same failure for the translation-covariant trigonometric feature

The issue is not limited to variable-length chart features.
Fix 0<a<1 and use the normalized one-dimensional trigonometric
feature

    psi(v)=(1,a cos v,a sin v)/sqrt(1+a^2).              (RAL6)

Let delta_p=arcsin(sqrt(p)). Give color zero the velocities
+delta_p and -delta_p with equal conditional probabilities,
and color one the fixed velocity pi/2. The masses remain 1-p,p.
All velocities again lie in a fixed compact interval.

Omit the common normalization when computing W. Put

    L_p=1+a^2(1-p),
    u_p=(1,a sqrt(1-p),0),
    e0=u_p/sqrt(L_p),  e1=(0,0,1),
    e2=(-a sqrt(1-p),1,0)/sqrt(L_p).

This is an orthonormal frame. The common-color features are

    sqrt(L_p)e0 +/- a sqrt(p)e1.

The rare-color feature has coordinates (c_p,b_p) in
e0 plus the span of (e1,e2), where

    c_p=1/sqrt(L_p),
    b_p=(a,-a sqrt(1-p)/sqrt(L_p)).

The total matrix has block form

    M=[[m_p,p c_p b_p^T],
       [p c_p b_p,p A_p]],

    m_p=(1-p)L_p+p c_p^2,
    A_p=(1-p)a^2 e1 e1^T+b_p b_p^T.                    (RAL7)

The rare-color matrix is p(c_p,b_p)(c_p,b_p)^T.
Each total matrix is positive definite. Write the symmetric
predictor in this frame as

    W=[[x_p,y_p^T],[y_p,Z_p]].

Its scalar and cross-block Sylvester equations, together with
0<=W<=I and m_p bounded below, first give

    x_p=O(p),    y_p=O(p).

After division by p, the last block equation is

    A_p Z_p+Z_p A_p
       =2b_p b_p^T-c_p(b_p y_p^T+y_p b_p^T).

Let k=(1+a^2)^(-1/2). Then A_p tends to the positive definite
matrix

    a^2 [[2,-k],[-k,k^2]].

The Sylvester inverse is continuous on this fixed positive
definite limit, so

    Z_p -> Z0=(1/(2+k^2))[[1,-k],[-k,1+k^2]].           (RAL8)

The last formula follows by direct substitution into the
limiting two by two equation. In particular

    |Z0 e1|=sqrt(1+k^2)/(2+k^2)>0.

The average common-color error therefore has leading order
a sqrt(p)|Z0 e1|/sqrt(1+a^2). The rare-color contribution is
only O(p). Consequently

    L1(p)
       =[a sqrt(2+a^2)/(3+2a^2)]sqrt(p)+o(sqrt(p)),      (RAL9)

whereas B(p)=p(1-p). The corresponding Euclidean loss tends to

    Tr(Z0^2)=1-2/(2+k^2)^2>0.                          (RAL10)

Thus the translation-covariant feature proposed in TCM26 does
not acquire a risk-only first-absolute-loss bound by virtue of
its orthogonal rotation representation.

## 4. Posterior realizability and exact limitation

These calculations concern the finite colored feature distribution
at one observation point. If an exactly copied-posterior
realization is desired, fix any strictly positive copy kernel,
one positive observation age and one observation point y.
Place the finitely many velocity atoms above at compact spatial
points. Give each prior atom weight proportional to its desired
posterior weight divided by
k_tau(y-x-tau v), then normalize the total prior.

At that observation point the conditional colored feature law is
exactly the one used above. The common output-mass normalization
cancels from the ratio L1/B. Positivity and continuity of the
kernel on these compact locations keep all finite weights legal.
This does not make the prior a genuine NLA/HVR source or an
actual near-binary harmonic reward law. No such dynamic claim
is needed for the snapshot obstruction.

The failed estimate is specifically

    E |(I I_n-W)psi(V)| <= C B

with C depending only on a uniform cone constant and feature
dimension. It fails for an OPTIMAL bounded symmetric W,
positive definite moment matrices and compact velocities.
A valid full-current payment must keep additional information,
such as the separately retained Euclidean deviation T, a
signed cancellation, or actual source chronology.

Source: SMB26 v1
`fourier_symmetric_matrix_bayes_predictor_and_cone_risk.md`,
`d90b6f4e2c44ac36c162b1fb3c7a360c02d1bb42`;
NCM26 v1
`native_bounded_cone_matrix_risk_and_complete_kinetic_ledger.md`,
`6f0089762906965e7e1f3752547c47d74484abe1`.
This calibration was requested by native_information and root.
It does not refute NCM's retained ledger or the mathematical target.
