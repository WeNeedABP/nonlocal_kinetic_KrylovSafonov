# Spatially projected positive label charge still grows on actual bounded laws

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: complete auxiliary candidate, author checked; independent audit pending.
This is a concise extension of audited ARI, not a target counterexample or a
signed entropy-flux obstruction.

## SLC1. Precise statement

Fix d=1, sigma in (0,2), 0<lambda<Lambda and T in (0,1]. There are one
fixed smooth compactly supported probability seed, finite-shell admissible
kernels k_N, and their actual kinetic forward laws mu_(N,t), such that

    sup_(N,0<=t<=T)||dmu_(N,t)/dx dv||_infinity<infinity,
    sup_(N,0<=t<=T)||m_(N,t)||_(L^(1+p)(dx))<infinity
                               for each fixed 0<p<sigma,   (SLC1.1)

where m is the spatial marginal density. The kernels have exact velocity
transpose balance at every x. Nevertheless the following positive posterior
charge, involving ONLY spatial edges, satisfies

    integral_0^T integral_0^1 integral_(R\{0})
      J_(h,w)^x(mu_(N,t),k_N(.,w)) nu(dw) dh dt>=c T N.     (SLC1.2)

Here nu(dw)=|w|^(-1-sigma)dw, S_h is convolution by the centered kinetic
Gaussian with covariance

    [[h^(2+2/sigma)/3, h^(1+2/sigma)/2],
     [h^(1+2/sigma)/2, h^(2/sigma)]],

P_h=S_hmu, A_(h,w)=S_h(k_N(.,w)mu)/P_h, ell_(h,w)=(h w,0), and

    J_(h,w)^x(mu,a)=integral min(P_h(z),P_h(z+ell_(h,w)))
                       |A_(h,w)(z+ell_(h,w))-A_(h,w)(z)|^2 dz.

This charge is unchanged if any function of velocity alone is subtracted
from each posterior A_(h,w). Thus removing a velocity-only conditional mean
does not repair a proposed bound of this positive charge by spatial-marginal
entropy or a fixed density/moment budget.

## SLC2. Balanced construction and actual laws

Use the signed even profile q(r), supported on 1<=|r|<2, from ARI2, normalized
so |q|<=1, with

    integral q(r)(cos r-1)|r|^(-1-sigma)dr=0,
    integral q(r)^2|r|^(-1-sigma)dr>0.

Let n_j=2^j, m_j=n_j^(1+sigma), a0=(lambda+Lambda)/2 and
epsilon=(Lambda-lambda)/2. On the jth disjoint shell set

    k_N(x,v,w)=a0+epsilon cos(n_j v+m_j x)q(n_jw), j=1,...,N;

set it equal to a0 elsewhere. Increment evenness and the stable bounds are
immediate. For fixed x, the transpose calculation is identical to ARI:
the sine term integrates to zero by evenness, and the cosine term vanishes
by the displayed profile balance. Thus L_(N,x)^*1=0 exactly. The additional
spatial frequency changes none of this calculation.

The finite nonnegative proposal plus additive stable construction in ARI3
therefore gives an actual process. The collision and transport both preserve
Lebesgue measure; finite uniformization and the L1 bounded-perturbation
argument give the same uniform L-infinity density bound as ARI.

For clarity about the real-space seed, start with a normalized broad rectangle
[-L_x,L_x]x[-L_v,L_v], choosing L_v large and L_x much larger than T L_v.
Uniform stable maximal tail bounds control velocity displacement, and
|X_t-X_0|<=T(|V_0|+sup_(r<=T)|V_r-V_0|) controls position. The proportion
of the initial rectangle close to its boundary and the exit probability can
both be made small independently of N. Since the density never exceeds the
initial flat level, its L1 distance from the flat rectangle law is exactly
twice its mass outside the rectangle. Mollify this same seed once and use
L1 contraction. Thus the actual laws remain uniformly L1-close, by any fixed
chosen error eta>0, to the same flat reference for all t<=T and all N.

Stable maximal tails also give uniform velocity moments of every order
0<p<sigma. If rho<=M0 and M_p(x)=integral |v|^p rho(x,v)dv, splitting
the marginal integral at velocity radius R and optimizing gives

    m(x)<=C_p M0^(p/(1+p)) M_p(x)^(1/(1+p)).

Integrating its (1+p)th power proves the second bound in SLC1.1. This in
particular bounds integral m log(1+m) uniformly. All constants may depend
on the one fixed rectangle/seed, but not on N.

## SLC3. The shell lower bound

For the perfectly flat reference away from its boundary, Gaussian smoothing
multiplies cos(m_j x+n_j v) by exp(-Q_j(h)/2), where

    Q_j(h)=m_j^2 h^(2+2/sigma)/3
                  +m_j n_j h^(1+2/sigma)+n_j^2 h^(2/sigma).

Write h=u n_j^(-sigma), with u in [1/2,1]. Then
Q_j(h)=u^(2+2/sigma)/3+u^(1+2/sigma)+u^(2/sigma), uniformly bounded.
For w=r/n_j in the shell, the pure spatial edge changes the phase by

    m_j h w=u r.

Since 1<=|r|<2, sin^2(u r/2) is bounded below by a positive constant.
Averaging the squared cosine difference over the fixed interior rectangle
therefore gives a positive lower bound times epsilon^2 q(r)^2. One can
choose its velocity side to have length an integer multiple of 2pi, making
the phase average exact for every integer n_j, independently of x.

Boundary errors in the Gaussian convolution are uniformly small when the
rectangle is broad: numerator errors are bounded by Lambda times Gaussian
tail mass, independent of the oscillation frequency. The shifts |h w|<=1
stay in a fixed interior collar. Thus, for a structural c>0,

    integral_(n_j^(-sigma)/2)^(n_j^(-sigma))
       integral_(jth shell) J_(h,w)^x(mu_flat,k_N)nu(dw)dh>=c.

The Jacobian factors cancel: nu(dw)=n_j^sigma |r|^(-1-sigma)dr and
dh=n_j^(-sigma)du. The h windows lie in (0,1); they need not be disjoint
because the w shells are disjoint.

Finally ARI4's elementary posterior-edge Lipschitz estimate applies to ANY
fixed translation, hence to ell_(h,w):

    |J_(h,w)^x(mu,a)-J_(h,w)^x(mu',a)|
                       <=16||a||_infinity^2 ||mu-mu'||_1.

Its integrated error on each shell window is at most C eta. Choose eta so
this is less than half the flat lower bound, sum the N shells, and integrate
physical time. This proves SLC1.2 for actual laws from the same smooth seed.

## SLC4. Exact limitation

All these kernels satisfy the balanced all-order Holder subclass BAH. Their
large positive spatial label charge therefore cannot be necessary for a
regularity estimate. Exact balance still permits signed cancellation. SLC
only excludes replacing that signed problem by the displayed nonnegative
spatial-edge budget, even after a velocity-only posterior mean is removed.
It says nothing against a signed projected-entropy commutator estimate.
