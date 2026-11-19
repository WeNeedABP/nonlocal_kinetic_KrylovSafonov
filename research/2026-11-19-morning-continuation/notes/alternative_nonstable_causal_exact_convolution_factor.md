# A nonstable causal observer with an exact non-ID amplification factor

Date: 2026-11-19 UTC. Author: `/root/alternative`; causal birth-profile
construction proposed by `/root`, and the uniform tilted comparison was
independently reconstructed by `/root` before this write-up.
Identifier: **NQF32**, version 1.
Status: complete auxiliary candidate proof; independent audits requested.
This is not a native signed-current estimate or a resolution of the target.

## 1. Statement and the escape from CPO32

Let d>=1, 0<sigma<2, and kappa>1. Write

    nu(dw)=|w|^(-d-sigma)dw,    D_u w=(u w,w),
    S_h(x,v)=(h^(1+1/sigma)x,h^(1/sigma)v).

For a>0 and c>0 define the symmetric phase Levy measure

    M_h^(a,c)=a int_0^h int 1{|w|<=c s^(1/sigma)}
                                  delta_(D_(s-h)w) nu(dw)ds,       (NQF1)

and the probability kernel K_h^(a,c) with that Levy measure and no
Gaussian part or drift. There are finite constants L>1 and T_0>0,
depending only on d,sigma,kappa, such that if

    a c^(-sigma)>=T_0,                                            (NQF2)

then, for every h>0, there is a strictly positive smooth probability
density J_h with

    K_(Lh)^(a,c)=K_h^(kappa a,c)*J_h.                              (NQF3)

The factor J_h is not infinitely divisible. The observer has exact
ordinary kinetic scaling K_h=(S_h)_*K_1, and it has a nonnegative
auxiliary-age generator paid exactly by physical transport after
subtracting the vertical row

    b_h(w)=a 1{|w|<=c h^(1/sigma)} <= a.                           (NQF4)

Thus a may be fixed below the available physical ellipticity, and c
may then be chosen sufficiently small to satisfy (NQF2). The same
choice can cover any fixed amplitude interval [a_min,a_max] with
a_min>0 by imposing a_min c^(-sigma)>=T_0.

CPO32, blob `b9ad9bbab59ea8975b871e7d8005a2a24c18ca71`, requires stable
homogeneity to infer Levy-measure order from an arbitrary probability
factor. The normalized law in (NQF1) is not stable. The proof below
establishes the arbitrary factor directly and retains the negative
part of its formal Levy exponent; it does not claim Levy domination.
Root's numerical experiment `../experiments/tempered_causal_convolution_factor.py`
motivated the test but is not used in the proof.

## 2. Exact scaling and physical payment

Let mu_h=M_h^(1,1), and put

    F_h(k)=int [1-cos(k dot e)]mu_h(de),    k=(xi,eta) in R^(2d).

Changing s=h r and w=h^(1/sigma)z gives

    F_h(k)=F_1(S_h^T k).                                          (NQF5)

Changing w=c z separately gives the exponent of (NQF1) as

    a c^(-sigma) F_h(c k).                                       (NQF6)

Consequently (NQF3) reduces, for every h simultaneously, to positivity
of the inverse Fourier transform of

    phi_t(k)=exp[-t D(k)],
    D(k)=F_L(k)-kappa F_1(k),    t=a c^(-sigma).                   (NQF7)

All jumps of mu_L and mu_1 are bounded. Both have finite second moments,
while their small-jump masses are infinite. All integrals below against
their difference are interpreted using the displayed quadratically
vanishing integrands; these are absolutely integrable against their sum.

For payment, use u=s-h and b(s,w)=a 1{|w|<=c s^(1/sigma)}. Then

    M_h(de)=int_(-h)^0 int b(h+u,w)delta_(D_u w)(de)nu(dw)du.

Since b(s,w) is nondecreasing in s and is
zero at s=0 for every w!=0, its weak age derivative is a positive Levy
measure A_h. Integration by parts in u, against tests away from the
phase origin, gives the exact distribution identity

    w dot grad_y M_h=A_h-b(h,w)(D_0)_*nu.                         (NQF8)

For the hard cap, the derivative of b is a positive radial-boundary
measure; (NQF8) is a weak identity and does not require a classical
derivative of the indicator. Its Levy integrability can be checked
directly: near birth age s=0 the second-moment-weighted radial boundary
integral is bounded by a constant times s^(2/sigma-2)ds, which is
integrable exactly in the stated range sigma<2.
The physical convolution commutator has generator Levy distribution
w dot grad_y M_h, with the convention of CPO32 and audited TSA v2,
blob `8fb435cafe4fab800edaa3892540d08d269b0fa7`.
Subtracting the auxiliary-age generator leaves exactly the negative
vertical row in (NQF8), which is paid by the original lower row if
a<=lambda. Every other physical receiving mark remains untouched.

## 3. Untilted Fourier comparison at a large horizon

There are constants 0<c_0<=C_0<infinity, depending only on d,sigma,
such that, for all k,

    c_0 min(|k|^2,|k|^sigma) <= F_1(k)
                           <= C_0 min(|k|^2,|k|^sigma).           (NQF9)

The two upper bounds follow separately from finite second moment and
from extending each radial mark integral to the full stable measure.
For the lower bound, restrict u=s-1 to a fixed interval strictly inside
(-1,0), and restrict marks to a fixed ball contained in every allowed
birth cap on that interval. The truncated isotropic stable symbol is
comparable to min(|eta+u xi|^2,|eta+u xi|^sigma). On a subset of u of
uniformly positive length, |eta+u xi|>=c|(xi,eta)|. To see the latter
uniformly, the L2 norm on that fixed interval of the affine vector
eta+u xi is a norm equivalent to |(xi,eta)|, its supremum is at least
a fixed multiple of that norm, and its Lipschitz constant is at most
|xi|. Integration proves (NQF9).

For L>=1, |S_L^T k|>=L^(1/sigma)|k|. The elementary increasing
function f(r)=min(r^2,r^sigma) obeys
f(L^(1/sigma)r)>=L f(r). Hence (NQF5) and (NQF9) imply

    F_L(k)>= (c_0/C_0)L F_1(k).                                  (NQF10)

Choose L large enough that the right-hand multiplier is at least
2 kappa. This gives D(k)>=F_L(k)/2. A second lower bound on L will
pay every exponential tilt, not only this necessary real-axis test.

## 4. A radial oscillation lemma

For R>0 and b real set

    A_R(b)=int_0^R r^(1-sigma)[1-cos(br)]dr.

There are constants 0<c_sigma<=C_sigma<infinity such that

    c_sigma R^(2-sigma)min((bR)^2,1)
       <=A_R(b)<=C_sigma R^(2-sigma)min((bR)^2,1).                (NQF11)

Indeed after r=Rz the quotient by R^(2-sigma) is a continuous positive
function of |b|R away from zero, is asymptotic to
(bR)^2/[2(4-sigma)] at zero, and tends to 1/(2-sigma) at infinity by
the Riemann--Lebesgue lemma. Compactness supplies the intervening bounds.
Thus for R>=r>0, with gamma_sigma=c_sigma/C_sigma,

    A_R(b)>=gamma_sigma (R/r)^(2-sigma) A_r(b).                    (NQF12)

This also controls a monotone extra weight. If g is nonnegative and
nondecreasing, then

    int_0^R g(v)v^(1-sigma)[1-cos(bv)]dv
       >=[A_R(b)/A_r(b)]
                    int_0^r g(v)v^(1-sigma)[1-cos(bv)]dv.         (NQF13)

For b=0 both sides are zero. Otherwise the inner weighted integral is
at most g(r)A_r, whereas the added shell is at least g(r)(A_R-A_r).
This proves (NQF13) without any monotonicity of 1-cos.
The needed weight is

    g(v)=[cosh(av)-1]/v^2,

which is nondecreasing for v>0 by its nonnegative power series, for
every real a. The case a=0 is again identically zero.

## 5. Uniform coercivity under EVERY real exponential tilt

For theta,k in R^(2d), define

    G_h(theta,k)=int cosh(theta dot e)[1-cos(k dot e)]mu_h(de),
    E_h(theta,k)=G_h(theta,k)-F_h(k)>=0.

On a shared slope u in (-1,0), the fine and coarse mark caps are

    r=(1+u)^(1/sigma),    R=(L+u)^(1/sigma),
    R/r>=L^(1/sigma).

Use polar w=v omega. For each omega, put
a=theta dot D_u omega and b=k dot D_u omega. The radial integrand
of E_h is exactly

    [cosh(av)-1][1-cos(bv)]v^(-1-sigma)
       =g(v)v^(1-sigma)[1-cos(bv)].

(NQF12)--(NQF13), followed by integration in omega and u, give

    E_L(theta,k)>=gamma_sigma L^((2-sigma)/sigma) E_1(theta,k).   (NQF14)

Coarse slopes outside the shared interval only add nonnegative terms.
Enlarge L, if necessary, so the multiplier in (NQF14) is at least
2 kappa as well. Combining this with (NQF10) proves the central estimate

    G_L(theta,k)-kappa G_1(theta,k)>=G_L(theta,k)/2               (NQF15)

for ALL real theta,k. The choice of L is finite for every fixed
0<sigma<2; it may be large as sigma approaches two. It is independent
of the intensity t and the future point x in the inverse Fourier integral.

## 6. The signed cumulant and its uniform local normal approximation

Set eta=mu_L-kappa mu_1 as a signed Levy-type measure, and define its
entire cumulant

    C(z)=int [cosh(z dot e)-1]eta(de),    z in C^(2d).              (NQF16)

Bounded jumps and finite second moments give entire convergence on
compact complex sets. On real theta put H(theta)=D^2 C(theta), and
let H_+(theta) be the same Hessian for mu_L alone. Taking the quadratic
limit k->0 in (NQF15) gives

    H(theta)>=H_+(theta)/2>=H_+(0)/2>=m_0 Id,    m_0>0.            (NQF17)

The last positive definiteness follows from the affine-slope argument
in Section 3. Moreover the absolute signed second moment is bounded by

    int ee^T cosh(theta dot e)|eta|(de)
       <=H_+(theta)+kappa H_1(theta)
       <=3H(theta).                                              (NQF18)

Let M bound the norms of every jump in mu_L+mu_1. Taylor expansion,
(NQF18), and symmetry give uniformly in theta

    |C(theta+i k)-C(theta)-i grad C(theta) dot k
                       +(1/2)k^T H(theta)k|
          <=(M/2)|k| k^T H(theta)k.                              (NQF19)

The constant M/2 is admissible from the third-order Taylor remainder
and (NQF18). The exact real part of the centered expression is
`-[G_L(theta,k)-kappa G_1(theta,k)]`. The fourth-order cosine remainder
also gives, for a fixed sufficiently small r_0>0,

    G_L(theta,k)-kappa G_1(theta,k)
          >=(1/4)k^T H(theta)k,    |k|<=r_0,                     (NQF20)

uniformly in theta. For example take r_0 so that
M^2 r_0^2*3/24<=1/4.

Under k=t^(-1/2)H(theta)^(-1/2)u, (NQF17)--(NQF19) yield

    t[C(theta+i k)-C(theta)-i grad C(theta) dot k]
       =-|u|^2/2+O(|u|^3/sqrt(t)),                              (NQF21)

with a constant independent of theta. This is a genuine uniform local
Gaussian approximation for the signed kernel's centered tilted integral.
It is not yet the assertion that its exponentially tilted integrand
is itself a characteristic function.

## 7. Positive exposed packets control the remote Fourier tail

The needed global ingredient is also elementary. There exist beta,c>0
such that, for every theta,k,

    G_L(theta,k)>=c exp(beta|theta|) min(|k|^2,1).                 (NQF22)

Here is the full packet argument, including the fact that for d>1 the
single-jump phase measure is singular in ambient dimension 2d.

For each unit vector q in R^(2d), choose u_0 strictly inside (-L,0)
and a nonzero w_0 strictly inside its mark cap so that
q dot D_(u_0)w_0>0. Such a choice exists since the maps D_u for u in
any nontrivial interval span all phase directions. By continuity choose
an interval I around u_0 and a ball B around w_0, both away from all cap
boundaries and from w=0, with q dot D_u w>=2 beta_q>0 throughout.
Choose nonzero smooth nonnegative bumps chi on I and f on B. A small
multiple of their product pushforward under (u,w)->D_u w gives a
finite measure rho_q dominated by mu_L. The same positivity, with
beta_q in place of 2 beta_q, holds for q' in a neighborhood of q.

The packet's Fourier energy obeys

    int[1-cos(k dot e)]rho_q(de)>=c_q min(|k|^2,1).                (NQF23)

At zero, its second-moment matrix is positive definite: a linear form
(xi,eta) dot D_u w vanishing on I times B forces eta+u xi=0 for all
u in I and hence xi=eta=0. At a nonzero frequency its energy cannot
vanish: the continuous phase would have to lie in 2pi Z on a connected
parameter box, and differentiating in w and varying u gives the same
contradiction. Finally its Fourier transform tends to zero at infinity.
To verify this last assertion explicitly, integrate first in w; the
absolute transform is bounded by

    C int_I |hat f(eta+u xi)|du.

If |xi| tends to infinity this is O(1/|xi|), using rapid decay of hat f
along any affine line. If |xi| stays below the square root of the full
frequency norm while that norm tends to infinity, then |eta+u xi|
tends uniformly to infinity on I, so rapid decay again applies.
These two alternatives cover all large frequencies. Near zero, on
a compact annulus, and at infinity, the preceding facts prove (NQF23).
No ambient positive density for rho_q has been assumed.

Finitely many of the neighborhoods of q cover the unit sphere. Taking
the minimum of their positive constants gives (NQF22), since on the
chosen packet `cosh(theta dot e)>=(1/2)exp(beta|theta|)`. The case
theta=0 follows by any one packet. In addition G_L(theta,k)>=F_L(k).
Together with (NQF15), these bounds give

    G_L(theta,k)-kappa G_1(theta,k)
       >=c_1 F_L(k)+c_2 exp(beta|theta|)min(|k|^2,1).             (NQF24)

Also H(theta) has operator norm at most C exp(M|theta|), because the
absolute second moment is finite and jumps are bounded. Therefore

    det H(theta)^(1/2)<=C exp(d M|theta|).                        (NQF25)

For t>=1, (NQF9) implies int exp[-c_1 t F_L(k)]dk<=C t^(-d).
Using (NQF24) on |k|>=r_0 consequently gives

    int_(|k|>=r_0) exp[-t(G_L-kappa G_1)]dk
       <=C t^(-d)exp[-c_3 t exp(beta|theta|)].                   (NQF26)

After division by the Gaussian normalization
`t^(-d)det H(theta)^(-1/2)`, the right side tends to zero uniformly
in theta as t tends to infinity, by (NQF25). Indeed the supremum of
`exp(d M r-c_3 t exp(beta r))`, r>=0, decays exponentially in t once
t is large enough. This is the required remote-frequency estimate.

## 8. Global positivity by a real saddlepoint

Define the centered tilted Fourier integral

    I_t(theta)=int exp{t[C(theta+i k)-C(theta)
                                  -i grad C(theta) dot k]}dk.    (NQF27)

It is real, since the integrands at k and -k are conjugates. On
`|k|<=r_0`, change to the variable u in (NQF21). A fixed ball |u|<=B
is contained in this region for all sufficiently large t, uniformly
in theta, by (NQF17). Its integral differs from the corresponding
positive Gaussian integral by O_B(t^(-1/2)), times
`t^(-d)det H(theta)^(-1/2)`. The rest of the local region has absolute
integral bounded, by (NQF20), by the same normalization times
`int_(|u|>B)exp(-|u|^2/4)du`. Choose B first so this Gaussian tail is
small, and then t large so the central approximation error is small.
(NQF26) pays the remaining remote region uniformly. It follows that
there is T_0<infinity with

    I_t(theta)>0    for every theta and every t>=T_0.              (NQF28)

By (NQF17), C is strongly convex on real phase frequency space and
`C(theta)>=m_0|theta|^2/2`. For every x and t>0, minimizing
`C(theta)-(x/t) dot theta` gives a unique real theta with

    grad C(theta)=x/t.                                           (NQF29)

The inverse Fourier transform p_t of phi_t is smooth and integrable.
For clarity, phi_t is Schwartz: (NQF10) gives stretched-exponential
decay, derivatives of F_h of order at least two are bounded by finite
bounded-jump moments, and first derivatives grow at most linearly by
the compensated sine bound. Derivatives of phi_t are thus polynomials
times a stretched-exponentially decaying function.

Shift the inverse Fourier contour to the real exponential tilt theta
in (NQF29). This is legitimate because C is entire and (NQF15) bounds
the modulus on every intermediate bounded real-tilt box by a constant
times exp[-t F_L(k)/2]. Coordinatewise contour faces therefore tend
to zero; no unproved tail moment of a candidate probability is used.
The exact formula is

    p_t(x)=(2pi)^(-2d) exp[t C(theta)-theta dot x] I_t(theta).    (NQF30)

(NQF28) proves p_t(x)>0 for every x whenever t>=T_0. Its integral is
phi_t(0)=1. Thus p_t is a probability density, and scaling (NQF5)--(NQF7)
proves (NQF3). The constants are not optimized.

## 9. Non-ID status and the remaining research obligations

For any u in (-1,0) and every sufficiently small nonzero mark w, both
birth caps contain w. On that shared slope region the signed Levy
measure eta has coefficient 1-kappa<0. The map (u,w)->(u w,w) is
injective off w=0, so this is a genuine negative measure on an annulus,
not cancellation of two parametrizations. Uniqueness of the
Levy--Khintchine representation (or its distributional Fourier recovery
against tests away from zero) then implies that p_t cannot be infinitely
divisible. This remains true for every positive t for which p_t is a
probability. Its existence in Section 8 therefore supplies precisely
the non-ID factor that the stable argument cannot exclude.

This note supplies three auxiliary facts together: ordinary kinetic
scaling, exact positive transport payment, and exact amplitude/horizon
probability order. It does not supply a complete native entropy or
Brier-current inequality. In particular:

- the hard-cap observer has light spatial tails; no global bounded
  relative score analogous to HTK32 is asserted;
- the coefficient/label current still has to be paid on the actual
  common native histories, with every entrance, terminal, fine and exit
  face retained;
- arbitrary same-mark coefficient rows still have the infinite-channel
  issue recorded in MEB32 and SDC32. Probability order alone does not
  turn those channels into one bounded feature.

The next concrete action is an independent audit of Sections 4--8,
followed by a test of the exact native rectangle with this observer.
A polynomial-tail birth profile may be useful for relative scores,
but its factor positivity is a separate assertion not proved here.
