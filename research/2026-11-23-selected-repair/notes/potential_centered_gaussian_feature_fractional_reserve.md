# A finite-parameter fractional reserve for centered Gaussian features

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **GGR37**.
Status: proved quantitative constant-floor theorem for a centered Gaussian
prior and centered Gaussian feature measure. Arbitrary mixtures, noncentered
features, the selected rough row, and the native theorem remain open.

## 1. Exact question and sources

Read GBF37, exact `5dbd13c471136738fe1439a6da5b4061959399d9`, audited
at `0679d6fd79ca4ca02fbd9bacde227825ab75d37c`; GMS37, exact
`6f0eb981f1b7ba3c1fdb9c21ef385a3876acd494`; and DGI37, exact
`332f359e6954bc7e5f8a635f168da36dcbecfbbf`, audited at
`319abc5b9ed85fb877ac8f9a1a01f18ec5c65ecd`.

GRD37, `ab8c9c389379817e742eb178ebe9ea26b749ebf0`, rules out an
undefective relaxed Fisher comparison for arbitrary Gaussian-observed
features. Its oscillatory features are outside the class below. This
note proves the desired positive comparison at EVERY fixed p, with
uniform constants, for a distinct nonoscillatory Gaussian class. It is
more than a quadratic perturbation or a p->0 calculation, but it is
not a reduction of the general problem to that class.

The auxiliary receiving minimization is precisely GBF's relaxation.
Thus every true receiver has at least the current estimated here, plus
GMS's nonnegative true-receiver surplus. No physical row or actual prior
is changed by making this analytic lower estimate.

## 2. Gaussian data and the actual source identity

Whiten the observation covariance Gamma first. In these coordinates
K is the standard Gaussian on R^n, and the physical mark map satisfies

    L^T L=kappa^2 I_d.

Fix a finite centered Gaussian prior mu of positive mass and covariance
Sigma>0. Let nu be a centered Gaussian measure with covariance Omega>0
and positive mass, satisfying nu<=mu. Equivalently, Omega<=Sigma and
its mass is small enough that the Gaussian density ratio is at most one.
Set `u^k=dnu/dmu`, with k=c/p, c>=2, and 0<p<=1/4. This is a genuine
bounded smooth feature 0<u<=1 on the same original prior.

No intrinsic floor is needed in this positive Gaussian class. Put

    P=K mu, a=K nu, R=a/P,
    f=R^(p/2), Z=u^(c/2), m=2/p,
    I=int P f^2,
    V_L=p(1-p)int P R^p |L^T grad log R|^2.              (G1)

Then `K(Z^m mu)=P f^m` exactly. The conditional L^m norm-square
loss and receiving relaxation are GBF's ORIGINAL objects.

Write

    V=I_n+Sigma, W=I_n+Omega,
    G=W^(-1)-V^(-1)>=0,
    R(y)=C exp(-y^T G y/2),
    M=(V^(-1)+pG)^(-1).                                 (G2)

Here C>0 is the actual Gaussian density ratio at the origin; nu<=mu
implies R<=1. Also

    0<=G<=W^(-1)<=I_n.

The probability with density P R^p/I is centered Gaussian with covariance
M. Consequently

    V_L=p(1-p) I tr(L^T G M G L)
                 <=I tr(L^T G L)<=d kappa^2 I.           (G3)

For the first inequality, `M^(-1)>=pG` implies `p G M G<=G`.
This assertion holds by approximation also when G is singular; no inverse
of G needs to be inserted in the formula.

## 3. The complete relaxed mark current has two exact Gaussian exponents

Put

    T=(1-p)G,
    H=T(I_n-T)^(-1),
    S=(Omega^(-1)-H)^(-1),
    epsilon=p/(2-p), r=(1-p)/(2-p),
    A=pG-p^2 G M G,
    E=epsilon H-epsilon^2 H S H.                         (G4)

All matrices here are symmetric. Their displayed products are symmetric
because T commutes with G, and the remaining products have matching
factors on both sides. No commutation of Omega with Sigma is assumed.

The Gaussian backprojection of the old negative decision power is

    B(z)=K*[f^(2-m)](z)
         =C^(p-1) det(I_n-T)^(-1/2) exp(z^T H z/2).      (G5)

The source/output identity implies int B dnu=I. Its normalized source
weight B nu/I is therefore centered Gaussian with covariance S.
Positivity and finiteness of S are proved in Section 4.

For an arbitrary shift h, completing the two Gaussian squares gives

    int P(y)f(y+h)^2dy=I exp(-h^T A h/2),
    int nu(dz) B(z)^(1+epsilon) B(z+h)^(-epsilon)
                              =I exp(-h^T E h/2).       (G6)

Thus the FULL relaxed oriented mark current is exactly

    Bcal(h)=I[1+(1-p)exp(-h^T A h/2)
                         -(2-p)exp(-h^T E h/2)].         (G7)

It is nonnegative by GBF's sourcewise convex minimization, with all mean
branches included. This sign does not require a Fourier or small-mark
approximation. For the physical direction take h=Lw.

There are two useful consequences. First, A>=0, as follows directly
from `p G M G<=G`. Second, the Hessian of the nonnegative function G7
at its zero h=0 gives

    (2-p)E-(1-p)A>=0, or E>=r A.                         (G8)

The stronger local Young-square lower bound in GBF G13 yields

    D:=(2-p)E-(1-p)A
              >=[p^2(1-p)/2]G M G.                     (G9)

Indeed, `Bcal(h)>=(1-p)int P(f(.+h)-f)^2`; its quadratic
coefficient on the right is `(1-p)p^2 I G M G/4`. Comparing with
the coefficient I D/2 in G7 proves G9. In particular

    tr(L^T D L)>=p V_L/(2I).                             (G10)

These exact centered Gaussian formulas, rather than a blanket Gaussian
extremizer assertion, are what will permit the finite comparison.

## 4. A matrix lower bound that keeps the fractional scale

Since `G<=W^(-1)`, inversion of positive matrices gives

    H=(I_n-(1-p)G)^(-1)-I_n
              <=(1-p)(Omega+p I_n)^(-1).                (G11)

Therefore the positive matrix `Omega^(1/2) H Omega^(1/2)` has norm at
most 1-p. The same is true of `Y=H^(1/2)Omega H^(1/2)`, by the
equality of the nonzero spectra of the two products. In particular
Omega^(-1)-H is positive and S in G4 is well defined. The exact
resolvent relation gives

    H^(1/2) S H^(1/2)=Y(I_n-Y)^(-1)<=(1-p)I_n/p.         (G12)

Insert G12 into E. Since epsilon=p/(2-p),

    E>=epsilon[1-epsilon(1-p)/p]H
       =p H/(2-p)^2
       >=p(1-p)G/(2-p)^2
       >=(3p/16)G.                                     (G13)

This proof is valid for noncommuting original covariance matrices.
The last simple constant uses p<=1/4; it is not an asymptotic claim.

## 5. The full stable reserve, with every mark included

Normalize the even stable mark measure by
`int(1-cos(w.xi))nu_sigma(dw)=|xi|^sigma`, and let beta=sigma/2.
For a positive semidefinite d-by-d matrix Q define

    T_beta(Q)=int[1-exp(-w^T Q w/2)]nu_sigma(dw)
             =E|Q^(1/2)Z_d|^sigma, Z_d~N(0,I_d).        (G14)

The second equality is the Gaussian characteristic function followed
by positive Fubini. Thus T_beta is increasing in the Loewner order
and homogeneous of degree beta. Equivalently,

    T_beta(Q)=E|Z_d|^sigma
                  * E_(theta uniform sphere)(theta^T Q theta)^beta.

Let A_L=L^T A L and E_L=L^T E L. Combining the finite expressions
in G7 before integration gives the exact full stable value

    J_sigma=I[(2-p)T_beta(E_L)-(1-p)T_beta(A_L)].         (G15)

Every term in G14 is finite for 0<sigma<2; this passage neither drops
large marks nor separates an infinite frozen Euler current.
By G8, A_L<=E_L/r, and therefore

    J_sigma>=I(2-p)[1-r^(1-beta)] T_beta(E_L).            (G16)

The bracket is a strictly positive fractional concavity gap. In
particular `r<=1/2`, so it is at least `1-2^(beta-1)`.
G13 then gives

    T_beta(E_L)>=(3p/16)^beta T_beta(L^T G L).

Because `0<=L^T G L<=kappa^2 I_d`, the spherical form of G14 implies

    T_beta(L^T G L)
       >=[E|Z_d|^sigma/d] kappa^(sigma-2) tr(L^T G L).  (G17)

Indeed x^beta>=kappa^(sigma-2)x for 0<=x<=kappa^2.
Using G3, we have proved the uniform finite-parameter theorem

    J_sigma>=C_(d,sigma) p^beta kappa^(sigma-2) V_L,      (G18)

where one valid explicit constant is

    C_(d,sigma)=(7/4)[1-2^(beta-1)](3/16)^beta
                                      *E|Z_d|^sigma/d.

The constant is independent of p<=1/4, the masses, and the original
centered Gaussian covariances. In particular, there is NO Cp defect
in this Gaussian class. A constant physical row a_floor multiplies
both J_sigma and the resulting reserve by a_floor.

## 6. An explicit broad-Gaussian comparison at finite p

There is also a direct answer to the finite Gaussian interface. Fix
b>0 and let the physical mark W_b have covariance

    t I_d, t=b/(p kappa^2).

Then

    E Bcal(LW_b)
        >=min(1/(2d), b/256) kappa^(-2) V_L.             (G19)

To prove it, set `Phi(Q)=det(I_d+tQ)^(-1/2)` and `F(Q)=1-Phi(Q)`.
Gaussian integration of G7 gives

    E Bcal/I=1+(1-p)Phi(A_L)-(2-p)Phi(E_L)
                     =(2-p)[F(E_L)-rF(A_L)].            (G20)

If `Phi(E_L)<=1/[2(2-p)]`, the first expression in G20 is at least
1/2. The bound V_L<=d kappa^2 I from G3 proves the first constant
in G19 in that case.

Otherwise Phi(E_L)>1/4, so det(I_d+tE_L)<16. Every eigenvalue of
I_d+tE_L is then at most 16. The function F is concave on the
positive matrix cone: Phi is convex because negative log determinant
is convex and the exponential is convex and increasing. Since F(0)=0,
`F(r A_L)>=r F(A_L)`. Also G8 gives r A_L<=E_L. Along the line
Q_s=r A_L+s(E_L-r A_L),

    dF(Q_s)/ds
       =(t/2)Phi(Q_s) tr[(I_d+tQ_s)^(-1)(E_L-rA_L)]
       >=(t/128)tr(E_L-rA_L).                            (G21)

Here Q_s<=E_L ensures both Phi(Q_s)>1/4 and
`(I_d+tQ_s)^(-1)>=I_d/16`. Thus G20, G21, and G10 give

    E Bcal >=I(t/128)tr[(2-p)E_L-(1-p)A_L]
                     >=b V_L/(256 kappa^2),             (G22)

as required. The physical mark is independent of hidden output noise;
no output-dependent receiving choice is used.

One can also obtain the scale in G18 from G19 by lower-bounding the
stable density by a structural multiple of the Gaussian density of
variance b/(p kappa^2). The direct proof G14--G18 has the advantage
of displaying the exact fractional concavity gap and all marks.

## 7. Scope and the remaining general-prior task

This proves the desired fractional Fisher reserve for a full finite
Gaussian prior/feature class, not merely for a Fourier mode or a
small-amplitude approximation. It includes arbitrary covariance
contrast and arbitrary noncommuting positive covariance matrices.
It is also a same-prior statement: the Gaussian weighting nu is the
actual bounded feature measure, and the current is exactly GBF's
relaxed current for that experiment. Every true receiver only adds
its stated nonnegative surplus.

Centeredness is used in G6--G7, where the translation current becomes
a difference of TWO centered Gaussian exponentials. Arbitrary mixtures
and noncentered feature means do not have that formula and are not
covered by this proof. No unproved Gaussian-extremizer principle is
invoked to extend it. The original source-dependent optimized row,
its material price and curvature allowance, actual native cohort
construction, endpoint parameter order, and the full unrestricted
regularity result remain separate obligations.
