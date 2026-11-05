# Original transpose balance, Gaussian posteriors, and a projected-data obstruction

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: auxiliary candidate, author checked; separate review requested.
No full-target conclusion or physical-time bound is asserted here.

This note continues ARI after its actual-law obstruction. Projecting the
coefficient labels onto the ORIGINAL transpose defect does remove ARI's
large divergence-free label fluctuations. But observation creates a separate
density-ratio commutator. Its unsigned scale integral cannot be controlled
by projected spatial entropy and velocity second moment alone, even when the
original defect is identically zero. The leading signed integral nevertheless
cancels exactly in the microscopic example; that cancellation must be retained.

## PBC1. Exact posterior transpose-defect identity

Let rho>0 be a smooth probability density on phase space, and let S be
convolution by a positive probability density. For an increment w in velocity,
write ell_w=(0,w), b_w(z)=b(z,w), and

    p=S rho,       a_w=S(b_w rho)/p.

First restrict w to a symmetric finite-rate set, so all expressions below
are ordinary integrals. Let pi_z be the source posterior with density

    pi_z(du)=g(z-u)rho(u)du/p(z),
    R_w(u)=rho(u+ell_w)/rho(u).

Translation in the convolution gives exactly

    a_w(z+ell_w)-a_w(z)
      =E_(pi_z)[b_w(U+ell_w)-b_w(U)]
       +Cov_(pi_z)(b_w(U+ell_w),R_w)/E_(pi_z)R_w.       (PBC1.1)

Indeed a_w(z+ell_w)=E[b_w(U+ell_w)R_w]/E R_w, while
a_w(z)=E b_w(U). In particular, for an even-in-w coefficient and
nu(dw)=|w|^(-1-sigma)dw, define

    D b(u)=integral [b_w(u+ell_w)-b_w(u)]nu(dw),
    C_S(z)=integral [a_w(z+ell_w)-a_w(z)]nu(dw).

Then

    C_S(z)=E_(pi_z)D b(U)
       +integral Cov_(pi_z)(b_w(U+ell_w),R_w)/E_(pi_z)R_w nu(dw).
                                                               (PBC1.2)

D b is the original adjoint generator applied to 1: changing w to -w
converts the usual incoming b(u-ell_w,w) term to the displayed one.
Thus D b=0 does not imply C_S=0. Formula PBC1.2 identifies the exact
remaining ratio commutator without differentiating a merely measurable label.

For Gaussian observation with covariance Sigma, its posterior is an
exponential family. Whenever the displayed moments exist,

    partial_(z_i) a_w(z)=Cov_(pi_z)(b_w(U),(Sigma^(-1)U)_i).
                                                               (PBC1.3)

In a kinetic covariance, the velocity component of Sigma^(-1)U includes
the source position. A velocity-only source-score estimate cannot silently
replace this mixed score. PBC1.1--2 hold without Gaussianity; PBC1.3 is
the extra Gaussian identity.

## PBC2. A finite-shell obstruction with fixed projected marginal

Fix 0<sigma<2 and 0<lambda<Lambda. In dimension one define the kinetic
Gaussian covariance

    Sigma_h=[[h^(2+2/sigma)/3, h^(1+2/sigma)/2],
             [h^(1+2/sigma)/2, h^(2/sigma)]],       h>0,           (PBC2.1)

and let G_h be its probability convolution. Its determinant is
h^(2+4/sigma)/12>0. This is a Gaussian diagnostic family with the kinetic
scaling; it is NOT the stable triangular smoother used in ARI or SE.

There exist a fixed eta in (0,1), integers n_j chosen successively with
n_j>2n_(j-1), smooth positive probability densities rho_N on R^2, and
autonomous increment-even kernels b_N in [lambda,Lambda], such that:

    D b_N=0 identically,
    integral_R rho_N(x,v)dv=gamma(x) for every N,
    integral_R^2 v^2 rho_N(x,v)dx dv<=2,                         (PBC2.2)

where gamma is the standard one-dimensional Gaussian density. Put

    p_(N,h)=G_h rho_N,
    a_(N,h,w)=G_h(b_N(.,w)rho_N)/p_(N,h),
    C_(N,h)=integral [a_(N,h,w)(z+ell_w)-a_(N,h,w)(z)]nu(dw).

Then a constant c_*>0 independent of N satisfies

    integral_0^1 integral_R^2 p_(N,h)(z)|C_(N,h)(z)| dz dh
                                                       >=c_* N. (PBC2.3)

Every integral is finite for each fixed N. The kernels vary only on finitely
many velocity-jump shells, so the definition of C contains no unrecorded
infinite-rate passage. The initial projected spatial density, its entropy,
and the velocity second moment are uniformly controlled in this example.

This is a snapshot obstruction. The priors rho_N depend on N and are not
claimed to remain stationary actual kinetic laws. It does not refute a bound
that uses a signed physical-time identity or conditional-velocity entropy
endpoints. ARI separately addresses actual laws for the different positive
diagonal coefficient-error functional.

## PBC3. The balanced signed shell has a nonzero second multiplier

Use ARI2's even q, supported on 1<=|r|<2. Explicitly, with

    A=integral_1^(3/2)(1-cos r)r^(-1-sigma)dr,
    B=integral_(3/2)^2(1-cos r)r^(-1-sigma)dr,

take q=B/(A+B) on the inner subannulus and q=-A/(A+B) on the outer
subannulus, and extend evenly. Let

    Q(k)=integral q(r)(cos(kr)-1)|r|^(-1-sigma)dr,
    L_q F(y)=integral [F(y+r)-F(y)]q(r)|r|^(-1-sigma)dr.

Then Q(1)=0, but Q(2)!=0. To verify the latter, use

    1-cos(2r)=2(1-cos r)(1+cos r).

The q-weighted integral of (1-cos r) is zero. On [1,2], however,
1+cos r is strictly decreasing; its weighted average on [1,3/2] is
strictly greater than on [3/2,2]. Hence

    integral q(r)(1-cos r)(1+cos r)|r|^(-1-sigma)dr>0,

so Q(2)<0. This avoids a numerical nonvanishing assertion.

Set a0=(lambda+Lambda)/2, epsilon=(Lambda-lambda)/2, and, for the
finite range j=1,...,N, let

    I_j={1/n_j<=|w|<2/n_j},
    b_N(v,w)=a0+epsilon cos(n_jv)q(n_jw), w in I_j,
             a0,                               otherwise.      (PBC3.1)

The shells are disjoint and |q|<=1. Thus b_N has the required bounds
and evenness. The same exact adjoint calculation as ARI2 gives D b_N=0.

## PBC4. One microscopic mode creates a posterior mode-two defect

On a circle consider the source density 1+eta cos y and a Gaussian
observation whose variance in y is theta>0. Put a=exp(-theta/2). The
posterior expectation of cos y is exactly

    F_(theta,eta)(y)=
       [a cos y+(eta/2)(1+a^4 cos(2y))]/[1+eta a cos y].        (PBC4.1)

For eta small, uniformly for theta in any fixed compact subinterval of
(0,infinity),

    F=a cos y+(eta/2)[1-a^2+(a^4-a^2)cos(2y)]+O(eta^2).        (PBC4.2)

The remainder is uniform in y. Since L_q is a bounded operator on bounded
periodic functions, Q(1)=0 and constants are annihilated,

    L_q F=(eta/2)(a^4-a^2)Q(2)cos(2y)+O(eta^2).               (PBC4.3)

Choose theta=u^(2/sigma), u in [1/2,1]. The absolute value of the leading
coefficient divided by eta has a positive minimum on this compact set.
Fix eta>0 sufficiently small. It follows that, uniformly for u in that
interval,

    integral_(0)^(2pi) [1+eta a cos y]|L_q F(y)|dy/(2pi)
                                                            >=c0>0. (PBC4.4)

All constants may depend on sigma and the chosen q; they do not depend on
the eventual shell index or old source density.

## PBC5. Gaussian-envelope priors and exact observation formulas

Let gamma_2(x,v)=gamma(x)gamma(v). For a finite selected frequency list set

    P_N(v)=product_(j=1)^N [1+eta cos(n_jv)],
    Z_N=integral gamma(v)P_N(v)dv,
    rho_N(x,v)=gamma_2(x,v)P_N(v)/Z_N.                         (PBC5.1)

These densities are positive and smooth. P_N is a finite trigonometric
polynomial, with (1-eta)^N<=P_N<=(1+eta)^N. The x-marginal is exactly
gamma(x), with no dissociation assumption needed.

Gaussian conditioning makes the scale limits used below explicit. Put

    M_h=(I+Sigma_h)^(-1),     B_h=I-M_h,
    l_h(z)=(M_h z)_v.

For every real k,

    G_h[gamma_2(u)exp(ik u_v)](z)
       =gamma_(I+Sigma_h)(z)
          exp(-k^2 (B_h)_(vv)/2) exp(ik l_h(z)).               (PBC5.2)

This is the ordinary conditional characteristic function of a standard
Gaussian source under an independent Gaussian observation. It can also be
checked by completing the square in the convolution. Linearity extends it
to every finite P_N and to P_N cos(n_jv).

At h=u n^(-sigma), uniformly for u in [1/2,1],

    n^2 (B_h)_(vv) ->u^(2/sigma),
    (M_h)_(vv)->1,
    n(l_h(z)-v)->0 uniformly on compact z sets.                (PBC5.3)

For example B_h=Sigma_h+O(||Sigma_h||^2), Sigma_vv=h^(2/sigma),
and Sigma_xv=O(h^(1+2/sigma)); these estimates prove each assertion.

## PBC6. Inductive scale separation: new contribution and preservation

Keep any finite old list fixed, with P_old, rho_old and b_old. Add a new
integer frequency n tending to infinity, and append one factor
1+eta cos(nv) and its shell. Normalization satisfies Z_new->Z_old,
because gamma(v)P_old(v) has integrable smooth density, or directly by
its finite Gaussian Fourier expansion. Its second velocity moment likewise
converges to the old second moment.

### New microscopic interval

Set h=u n^(-sigma), u in [1/2,1]. On every compact z set, (PBC5.2--3)
and the finite old frequency list imply, uniformly in u,

    p_new,h(z)=rho_old(z)[1+eta a_u cos(nv)]+o(1),
    posterior expectation of cos(nU_v)
                             =F_(u^(2/sigma),eta)(nv)+o(1),  (PBC6.1)

where a_u=exp(-u^(2/sigma)/2). The same statements hold at
z+(0,r/n), uniformly for 1<=|r|<=2, with phase nv replaced by nv+r.
One way to reconstruct the errors is to expand P_old into its finitely
many Fourier modes k. In P_old times the new factor the frequencies are
k,k+n,k-n; after multiplying by cos(nv) they also include k+2n,k-2n.
Formula PBC5.2 gives their amplitudes. At the stated h, fixed k contributes
its original phase, k+/-n contributes a_u times that phase and exp(+/-inv),
and k+/-2n contributes a_u^4. Positivity of the fixed old polynomial and
1+eta a_u cos>=1-eta justifies division on each compact set.

Consequently the new shell's contribution to C divided by n^sigma is

    epsilon L_q F_(u^(2/sigma),eta)(nv)+o(1)                  (PBC6.2)

uniformly on compacts. Every old shell contribution is bounded absolutely
by 2Lambda times its finite jump rate, independently of n and h. Its
contribution after division by n^sigma therefore tends to zero.

For a fixed integrable old density, integration against rapidly oscillating
continuous periodic functions converges to their phase average. This follows
first for trigonometric polynomials by the Riemann--Lebesgue lemma, then by
uniform approximation. Restricting to a compact set carrying an arbitrarily
large fraction of rho_old and using PBC6.1--2 gives

    liminf_(n->infinity) integral_(n^(-sigma)/2)^(n^(-sigma))
       integral p_new,h |C_new,h| dz dh
      >=epsilon integral_(1/2)^1 integral_(0)^(2pi)
           [1+eta a_u cos y]|L_q F_(u^(2/sigma),eta)(y)|dy/(2pi)du
      >=epsilon c0/2=:c_new>0.                              (PBC6.3)

All quantities are nonnegative, so the compact lower bound passes to the
full integral by monotonicity. This constant is independent of the old list.

### Earlier microscopic intervals

On a fixed old interval h in [h0,h1] with h0>0, (B_h)_(vv) has a positive
minimum. Formula PBC5.2 suppresses all newly introduced frequencies n+k and
2n+k exponentially in n^2, uniformly in z and in any fixed number of z
derivatives after dividing out the common Gaussian envelope. Denominators
are bounded below by the positive minimum of the fixed old polynomial.

Thus every old posterior coefficient and p_new,h converge to their old
versions, and the new posterior expectation of cos(nU_v) converges to the
constant eta/2. Its error and all fixed derivative errors are a polynomial
in n times exp(-c n^2). Applying the new finite-shell operator costs at
most C n^sigma in the uniform norm, so its entire C contribution tends
to zero uniformly. The common Gaussian density envelope and convergent
normalizers justify L1 convergence in z. It follows that each old interval's
integral of p|C| converges to its value before adding the new frequency.

### Selection of one infinite sequence

At stage j choose n_j sufficiently large that:

- n_j>2n_(j-1), n_j>=2, and the new h interval lies below all old ones;
- its new interval integral is at least c_new/2;
- the sum of the losses in all earlier interval integrals is at most
  c_new 2^(-j-3);
- the change in the velocity second moment is at most 2^(-j).

The two preceding limits and moment convergence make this finite list
simultaneously achievable. Choose the moment tolerances smaller if needed
at the first stage so that the total moment increase is at most one.
Starting from the standard Gaussian's second moment one gives the bound
two in PBC2.2. For each final N the disjoint intervals have total integral
at least (c_new/2)N-c_new/8, hence at least (c_new/4)N after a harmless
constant reduction. This proves PBC2.3. Only finitely many modes are present
at every stage; no infinite-product law or limit kernel is asserted.

## PBC7. The leading signed cancellation survives

For finite-rate labels, change of variables gives the exact identity

    integral p(z)C_S(z)dz
       =integral nu(dw) integral a_w(z)[p(z-ell_w)-p(z)]dz.    (PBC7.1)

Evenness in w permits replacing -ell_w by +ell_w after w integration.
This signed expression is not the nonnegative quantity in PBC2.3.

In the microscopic model of PBC4, p_theta=1+eta a cos y and
C=epsilon L_q F. The signed shell operator is self-adjoint on the circle,
and Q(1)=0. Therefore

    integral p_theta L_q F dy
       =integral F L_q p_theta dy=0,                         (PBC7.2)

although the integral of p_theta|L_q F| is uniformly positive by PBC4.4.
The principal divergent contributions in the multiscale construction are
therefore invisible to this signed pairing. PBC2.3 does not refute a
signed transport/entropy inequality; it shows why absolute values at the
posterior-balance step discard potentially decisive cancellation.

## Exact continuation point

PBC1 supplies the ratio commutator requested by the transpose-defect route.
PBC2--6 rule out paying its unsigned scale integral using only original
balance, projected spatial density/entropy and a velocity second moment.
PBC7 preserves a concrete cancellation that such a signed proof must exploit.

The next positive obligation is to control the physical-time integral of
the signed expression PBC7.1, together with the exact kinetic smoothing
transport terms, without replacing it by PBC2.3. Any terminal conditional
velocity entropy must remain explicit: the priors here can contain large
microscopic conditional information while their x marginal is fixed.
