# Noncentered Gaussian features retain the full fractional reserve

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **GNR37**.
Status: proved finite-parameter Gaussian-class continuation of GGR37.
No arbitrary-mixture or selected-current extension is asserted.

## 1. Exact sources and the additional issue

Read GGR37, `potential_centered_gaussian_feature_fractional_reserve.md`,
exact `fe0bb1b966915d4aeee36a0d33b59610b4269430`; GBF37, exact
`5dbd13c471136738fe1439a6da5b4061959399d9`, audited at
`0679d6fd79ca4ca02fbd9bacde227825ab75d37c`; and GMS37, exact
`6f0eb981f1b7ba3c1fdb9c21ef385a3876acd494`.

After reading GGR, the root suggested retaining the exact linear
Gaussian exponents and the resulting paired cosh terms. The calculation
below completes that suggestion. The mean-score part of the Fisher can
be arbitrarily large relative to the observed mass. It is paid directly
by the positive cosh difference, not bounded by the centered covariance
estimate or discarded as an error.

## 2. The same Gaussian feature class with arbitrary admissible means

Whiten the observation covariance to I_n and use a physical map L with
`L^T L=kappa^2 I_d`. Translate the common source mean to zero. Let mu
be centered Gaussian with covariance Sigma>0, and let nu<=mu be a
positive Gaussian feature measure with covariance Omega>0 and an
arbitrary admissible mean m_nu. Its mass is small enough for the stated
measure domination. In particular Omega<=Sigma.

Keep GGR's parameters 0<p<=1/4, k=c/p, c>=2, and the exact bounded
feature `u^k=dnu/dmu`. Put

    V=I_n+Sigma, W=I_n+Omega,
    G=W^(-1)-V^(-1), l=W^(-1)m_nu,
    R(y)=(K nu)/(K mu)=C exp(-y^T G y/2+l^T y),
    f=R^(p/2), I=int P R^p, P=K mu,
    M=(V^(-1)+pG)^(-1), y_bar=p M l,
    v=l-G y_bar.                                        (N1)

The normalized output weight P R^p/I is Gaussian with mean y_bar
and covariance M. The exact physical directional Fisher splits as

    V_L=V_cov+V_mean,
    V_cov=p(1-p) I tr(L^T G M G L)<=d kappa^2 I,
    V_mean=p(1-p) I |L^T v|^2.                           (N2)

Only V_cov has the displayed centered bound. The proof below does not
impose a bound on V_mean/I.

If G is singular, the bounded ratio R<=1 forces l to vanish on its
kernel; otherwise R would grow without bound along a null direction.
Thus no inverse of G or hidden positive-definiteness assumption is
needed. The convolution of R^(p-1) is finite because
`I_n-(1-p)G` is positive; its linear exponent is harmless in a Gaussian
integral. GGR's positivity of `Omega^(-1)-H` likewise retains every
source Gaussian tail with the shifted finite mean.

## 3. Exact linear exponents and their forced relation

The matrices A,E,H,S of GGR depend only on the covariances and p:

    H=(1-p)G[I_n-(1-p)G]^(-1),
    S=(Omega^(-1)-H)^(-1), epsilon=p/(2-p),
    A=pG-p^2G M G,
    E=epsilon H-epsilon^2H S H,
    r=(1-p)/(2-p).                                      (N3)

They retain all of GGR's matrix inequalities, including

    0<=A<=pG<=p I_n,
    E>=r A,
    (2-p)E-(1-p)A>=[p^2(1-p)/2]G M G.                  (N4)

For example the last two inequalities can be applied to the centered
Gaussian experiment with exactly the same two covariance matrices and
any sufficiently small admissible colored mass. Hence their use in N4
does not silently discard a noncentered linear term.

Completing the Gaussian square now gives

    I_h/I=exp(b^T h-h^T A h/2), b=p v,
    Ccal_h/I=exp(b_E^T h-h^T E h/2).                     (N5)

The actual b_E is the linear exponent obtained by integrating the old
backprojection against its original weighted source Gaussian. It obeys

    b_E=r b.                                            (N6)

One exact way to verify N6 is to use the source-completed relaxed value
`Bcal(h)=I+(1-p)I_h-(2-p)Ccal_h`. This is a differentiable nonnegative
function of every h, by GBF's joint-convex minimization, and it vanishes
at h=0. Its first variation is therefore zero, giving
`(1-p)b-(2-p)b_E=0`. This is the same old-output Euler cancellation
that underlies GBF, not a symmetry assumption about the means.

For completeness, in the explicit backprojection
`B(z)=B_0 exp(z^T H z/2-d_0^T z)`, the vector is
`d_0=(1-p)[I_n-(1-p)G]^(-1)l`. The normalized source weight B nu/I
has mean `z_bar=S(Omega^(-1)m_nu-d_0)`, so direct Gaussian integration
gives `b_E=epsilon(d_0-H z_bar)`, equivalently N6.

Because the physical mark measure is even, use the paired oriented
value. With

    a_h=h^T A h/2, e_h=h^T E h/2, x_h=b^T h,

its exact normalized expression is

    j(h)=[Bcal(h)+Bcal(-h)]/(2I)
       =1+(1-p)exp(-a_h)cosh(x_h)
                         -(2-p)exp(-e_h)cosh(r x_h).     (N7)

It is nonnegative. The complete finite receiving relaxation remains in
N7, not just a centered or frozen-sender part.
For each fixed parameter tuple it is smooth at zero and vanishes there
to second order. Also `0<=Bcal(h)<=I+(1-p)I_h<=2mu(1)` because R<=1.
Thus the full stable integral is finite for 0<sigma<2, including both
small and large marks.

## 4. On one normalized ball the mean is favorable

Write `s=sqrt(p) kappa w`, h=Lw. On |s|<=1, N4 gives
`a_h<=1/2`. For 0<=r<=1 the power series proves

    cosh(r x)-1<=r^2[cosh(x)-1].                         (N8)

Define the centered value with the same covariance matrices by

    j_0(h)=1+(1-p)exp(-a_h)-(2-p)exp(-e_h).

Subtract it from N7 and use N8. Since e_h>=0 and r<=1/2,

    j(h)-j_0(h)
       >=(1-p)[exp(-a_h)-r exp(-e_h)] [cosh(x_h)-1]
       >=c_0[cosh(x_h)-1]>=c_0 x_h^2/2,                 (N9)

where the fixed positive number
`c_0=(3/4)[exp(-1/2)-1/2]` works for every p<=1/4.
No bound on x_h or the mean displacement is used.

The centered value has a second useful pointwise lower bound. Put
`D=E-rA>=0`. Then

    j_0(h)=(2-p){(1-r)+r exp(-a_h)-exp(-r a_h)
                   +exp(-r a_h)[1-exp(-(e_h-r a_h))]}
       >=c_1 min(h^T D h,1),                            (N10)

uniformly on |s|<=1. Convexity of the exponential makes the first
three terms nonnegative, and r a_h<=1/4 controls the remaining factor.
Thus the same normalized ball retains BOTH the covariance part and
an honest positive quadratic mean part.

## 5. Integrate a fixed normalized annulus

Let `A_0={s:1/2<=|s|<=1}`. The root suggested the following direct
lower-matrix simplification, which avoids an unnecessary upper bound
for the actual matrix D. Define

    D_0=[p^2(1-p)/(2(2-p))]G M G<=D.                    (N11)

Since `p G M G<=G<=I_n`, we have `D_0<=p I_n/4`. On |s|<=1,
`|h|^2=|s|^2/p`, and consequently

    h^T D_0 h<=1/4,
    min(h^T D h,1)>=h^T D_0 h.                          (N12)

The spherical second moment of the stable measure on A_0 is a fixed
positive multiple of the identity. Thus N10, N12, and the stable
scaling `nu_sigma(dw)=p^(sigma/2)kappa^sigma nu_sigma(ds)` show that
the normalized annulus alone pays

    int_(w:s in A_0) I j_0(Lw)nu_sigma(dw)
                  >=c_(d,sigma)p^(sigma/2)kappa^(sigma-2)V_cov. (N13)

For the mean term, N1 and N5 give

    x_h=sqrt(p) kappa^(-1)(L^T v).s.

The spherical second moment on A_0 is a fixed positive multiple of
the identity. Hence N9 pays, on the very same annulus,

    int_(w:s in A_0) I[c_0 x_h^2/2]nu_sigma(dw)
                  >=c_(d,sigma)p^(sigma/2)kappa^(sigma-2)V_mean. (N14)

The harmless factor 1/(1-p) from N2 is bounded and favorable.
All other physical marks have nonnegative relaxed current and can be
retained. Combining N13--N14 proves

    int Bcal(Lw)nu_sigma(dw)
                  >=c_(d,sigma)p^(sigma/2)kappa^(sigma-2)V_L. (N15)

The constant is independent of the two admissible Gaussian means,
covariances, masses, and p<=1/4. In particular no mean-score defect
or exponentially large floor constant has entered.

If W_b is Gaussian with covariance b/(p kappa^2)I_d, its normalized
mark s is Gaussian with fixed variance b. Repeat the two annulus
arguments with that density to obtain

    E Bcal(LW_b)>=c_(b,d)kappa^(-2)V_L.                  (N16)

This supplies a positive finite-Gaussian comparison for the entire
Gaussian prior/feature class, not only its centered subclass. The
constants in N16 are not claimed to equal GGR's sharper displayed
centered constant.

## 6. Exact limits of the extension

The theorem concerns one positive Gaussian prior and one positive
Gaussian feature measure dominated by it, at fixed finite p. It also
applies slot by slot whenever each slot has that structure. It does
not claim that two overlapping Gaussian feature densities are the
disjoint native cap fields of the main problem. The original actual
receivers remain above this relaxed value by their exact surplus.

For arbitrary Gaussian mixtures, log R is not one quadratic polynomial,
and N5 is no longer a two-exponential formula with common matrices.
The cosh comparison above cannot be applied independently to mixture
components while keeping the original posterior. Mixture-label score
covariances are real additional terms. Moreover GRD already shows that
an undefective Gaussian-extremizer principle for the unrestricted relaxed
Fisher ratio would be false. A defect-aware mixture comparison therefore
needs a separate proof, alongside the selected rough-row and source-price
obligations. N15--N16 do not by themselves close DGI or the native theorem.
