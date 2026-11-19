# A same-kinetic-kernel small-core estimate paid by full curvature

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: new auxiliary theorem candidate; independent audit requested.
The requested estimate is proved for the EXACT remaining-time kinetic
stable copy already used in S. It does not replace that copy by a new
product observer. A constant baseline on a sufficiently small core can
therefore be paid by the retained curvature reserve, without the extra
relative-sign reaction a_e.

Inputs read completely: S=`mollification_remaining_time_stable_smoothing.md`,
blob `c4d19502b439f8e5c936203ae15d5316093458c6`, and its audit;
G=`mollification_global_height_guard_and_conditional_action.md`,
blob `8640beed086a04e7a13c4191372426f749e8aa2b`; P's likelihood construction
at `5769a666ea8dd0ae5c56fc226b76b6c9ae0417be`. The local Whitney argument
below was independently derived. The kernel comparison uses the primary
homogeneous heat-kernel theorem of Hou--Zhang, *Heat kernel estimates for
nonlocal kinetic operators*, arXiv:2410.18614v2,
https://arxiv.org/html/2410.18614v2, Theorem 1.1 and its equivalent
integral profile from Lemma 2.7. Its homogeneous setting and small/big
jump proof were inspected; no time-dependent conjecture is used.

Write `nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`, and

    R_sigma f(x)=int |f(x+w)+f(x-w)-2f(x)|nu(dw).    (W1)

An infinite right side makes the estimates below trivial. The proofs
first apply to bounded smooth f and then to bounded functions by
positive convolution approximation/Fatou, whenever the displayed
weighted curvature is finite.

## 1. Elementary local Whitney estimate from full second differences

Let eta be an even smooth probability density supported in B_1, and
eta_R its dilation. Since both eta_R and every second derivative of
eta_R are even, and the latter has zero integral,

    |f-eta_R*f|(x)<=C R^sigma R_sigma f(x),
    |D^2(eta_R*f)|(x)<=C R^(sigma-2)R_sigma f(x).    (W2)

For the first inequality write eta_R*f-f as the average of the central
second difference divided by two. For the second write

    D_ij(eta_R*f)(x)
      =(1/2)int D_ij eta_R(w) delta_w^2 f(x)dw.

On `|w|<=R`, the ratios of eta_R and `|D^2 eta_R|` to the stable
density are bounded by `C R^sigma` and `C R^(sigma-2)`, respectively.
This proves W2 with the FULL receivers of f; no extension by zero at
a ball boundary is made.

For every ball B_R there is an affine function A_R such that

    int_(B_R)|f-A_R|
       <=C R^sigma int_(B_R) R_sigma f.             (W3)

Indeed apply ordinary first-order L1 Poincare to the gradient of
`g=eta_R*f`, subtract its average gradient, then apply it to g after
that affine subtraction. This gives
`inf_A int_(B_R)|g-A|<=C R^2 int_(B_R)|D^2g|`.
Combining with both W2 bounds gives W3. The affine function can depend
on the ball and on f. The second-difference energy already sees any
receivers outside that ball, exactly as required by W1.

## 2. A Schwartz test with two cancelling moments

Suppose k is a scalar Schwartz function on R^d with

    int k=0, int y_i k(y)dy=0 for every i.           (W4)

For EVERY prescribed finite N there is C_(k,N) such that

    |int k(y)f(y)dy|
       <=C_(k,N) int(1+|y|)^(-N)R_sigma f(y)dy.     (W5)

Here is the complete affine matching argument. Use the nested balls
`B_(2^j)`, j>=0, and choose A_j by W3. Put
`E_j=int_(B_(2^j)) R_sigma f`. The L1 norm of an affine function on
a ball is equivalent to the ball volume times the size of its constant
coefficient plus radius times the size of its linear coefficient.
Therefore, comparing A_(j+1) and A_j on B_(2^j),

    |A_(j+1)(0)-A_j(0)|<=C 2^(j(sigma-d)) E_(j+1),
    |grad A_(j+1)-grad A_j|
                       <=C 2^(j(sigma-d-1))E_(j+1). (W6)

Subtract A_0 from f using W4 and split the integral into B_1 and the
dyadic annuli. On the j-th annulus use f-A_(j+1), then telescope
A_(j+1)-A_0 using W6. If `|k(y)|<=C_L(1+|y|)^(-L)` with L>d+1,
the resulting sums are bounded by

    C_L sum_(j>=0) 2^(j(sigma-L)) E_(j+1).          (W7)

For example, the telescoped linear-coefficient contribution from a
fixed index l is bounded by
`C 2^(l(sigma-d-1))E_(l+1) sum_(j>=l)2^(j(d+1-L))`,
which is `C 2^(l(sigma-L))E_(l+1)`; the constant coefficient is the
same calculation with d instead of d+1. The direct approximation
term has this same bound. Interchanging the nonnegative sum and the
energy integral bounds W7 by
`C int(1+|y|)^(sigma-L)R_sigma f(y)dy`.
Choose L>N+sigma+d+2 to obtain W5. All constants depend on finitely
many Schwartz bounds for k and on d,sigma,N.

## 3. Fiberwise use for a kinetic small-jump density

Use normalized coordinates (x,v) in R^(2d), and let q be the density
of the homogeneous kinetic stable integral with driving marks |w|<=1
and slopes in [-1,0]. This density is Schwartz. One direct verification
is that its characteristic exponent grows at least
`c|(xi,eta)|^sigma-C`: the full homogeneous exponent is coercive on
the phase unit sphere, and removing large marks changes it by a bounded
amount. Frequency derivatives of the truncated exponent have polynomial
bounds, so all derivatives of its characteristic function decay faster
than any polynomial. Fourier inversion proves the assertion. Also
q(0)>0 because its symmetric characteristic function is strictly
positive and integrable; continuity gives q>=c>0 on a fixed phase ball.

For each fixed transverse x and unit e, the fiber test
`k_x(v)=D_e^2 q(x,v)` has both cancelling moments W4. Its Schwartz
bounds decay arbitrarily fast in x. Apply W5 separately in each v
fiber and then integrate x. For arbitrarily large N this proves

    |D_e^2(q*f)|(z)
      <=C_N rho_N * R_sigma^v f(z),
    rho_N(z)=(1+|z|)^(-N).                          (W8)

Only VELOCITY-fiber second differences occur in `R_sigma^v`. No
unavailable full-phase difference energy was introduced. The affine
function in W3 may depend on the transverse x, which is harmless:
W4 annihilates it separately on every fiber.

## 4. Passing from the small-jump test to the SAME full kernel

Let p be the full homogeneous kinetic stable density with slopes in
[-1,0], and let mu_big be its independent |w|>1 compound-Poisson law.
Thus

    p=q*mu_big.                                    (W9)

The homogeneous two-sided kernel profile from the cited primary theorem,
with reflection of x if needed, implies the polynomial translation bound

    p(z-u)<=C(1+|u|)^L0 p(z), L0=2d+2sigma.         (W10)

For clarity this follows directly from the equivalent profile
`(1+|z|)^(-d-sigma) int_0^1(1+|x+s v|)^(-d-sigma)ds`:
each of its two factors changes by at most a power d+sigma under a
phase translation u. The signs of the slopes do not affect that
triangle inequality.

The positive ball lower bound for q and W9 give, for a fixed small
radius delta_0,

    mu_big(B_(delta_0)(z-u))<=C p(z-u).             (W11)

Partition phase space into small cubes covered by such balls. On a
cube centered at u the kernel rho_N is at most `C(1+|u|)^(-N)`.
Using W10--W11 and summing the cubes proves

    rho_N*mu_big<=C p, whenever N>L0+2d.             (W12)

This elementary comparison is why a same-kernel conclusion is possible.
It does not require the derivatives of the FULL kinetic kernel to gain
two powers along every receiving tail or ridge.

Apply W8 to `mu_big*f`. The triangle inequality for central second
differences gives `R_sigma^v(mu_big*f)<=mu_big*R_sigma^v f`.
Then W12 yields the desired normalized bound

    |D_e^2(p*f)|<=C p*R_sigma^v f.                  (W13)

The right side has exactly p, not a wider Gaussian, a different
polynomial observer, or an unproved inverse-fractional kernel majorant.

## 5. The exact remaining-time copy and its physical small core

Return to S's copy P_c and physical direction `J_cw=(cw,w)`.
Extract its independent constant-intensity component on s in [c/2,c],
using intensity a(c/2), exactly as in S. Put

    ell(c)=[(c/2)a(c/2)]^(1/sigma).                 (W14)

In coordinates `(Y-cV,V)`, scaled by `((c/2)ell,ell)`, that component
is precisely W13's homogeneous kernel with slopes in [-1,0]. A physical
J_c mark becomes a pure velocity mark. Rescaling W13 and convolving
with the independent remainder gives, for every unit e,

    |D_(J_c e)^2(P_cF)|(z)
      <=C ell(c)^(sigma-2) P_c R_(sigma,J_c)F(z),
    R_(sigma,J_c)F=int|delta_(J_cw)^2F|nu(dw).       (W15)

The additional convolution is unchanged. The normalized polynomial
translation comparison W10, again preserved by independent convolution,
also gives

    P_c R_(sigma,J_c)F(z+J_c h)
      <=C P_c R_(sigma,J_c)F(z), |h|<=ell(c).        (W16)

Integrate the second derivative along the two segments defining the
central difference. For `0<r<=ell(c)`, W15--W16 give the ALL-POINT bound

    int_(|w|<r)|delta_(J_cw)^2 V(z)|nu(dw)
      <=C [r/ell(c)]^(2-sigma)
                         P_c R_(sigma,J_c)F(z).     (W17)

The source curvature on the right retains every original mark. The
left side is only the explicitly chosen small core. This is the
relative estimate requested by the parent, for the same kinetic copy
and every 0<sigma<2.

## 6. A source-preserving constant core, without a_e

Use G's global guarded construction and keep its stronger reserve

    Rbar >= (lambda/8) P_c R_(sigma,J_c)F.          (W18)

Let `m=(ell_0+u_*)/2`, `r_*=(u_*-ell_0)/2`, where
`ell_0=lambda/2`, `u_*=Lambda+lambda/2` are the widened row bounds;
the symbol ell_0 here is distinct from the smoothing length ell(c).
Choose a structural delta in (0,1) small enough that the constant in
`(r_*/2) C delta^(2-sigma)` is at most lambda/16. Set r_c=delta ell(c)
and define the SAME union row for both entrances by

    q_cut(t,z,w)=m+a(c),                    |w|<=r_c,
    q_cut(t,z,w)=a(c)+ell_0,       |w|>r_c, delta_w^2 V>=0,
    q_cut(t,z,w)=a(c)+u_*,         |w|>r_c, delta_w^2 V<0. (W19)

The notation delta_w^2 V means the physical J_c second difference.
At a zero curvature either outer value is permissible. The row is
Borel, increment even, uniformly within the same fixed stable bounds.
Its exact excess over the extremal generator is
`(r_*/2)int_(|w|<=r_c)|delta_w^2 V|nu`. W17--W18 pay this by Rbar/2.
The actual source is therefore

    partial_t V+L_(q_cut)V+Rbar/2
                          <=a_0(t)V+Cj(c).          (W20)

There is NO relative-sign reaction a_e and no sign-regularization
parameter e. All original contact, cutoff-guard and Jensen costs
remain explicitly present.

At every preterminal interval [0,t_0], r_c has a positive lower bound.
The core row is deterministic; the state-dependent remainder lies on
a finite-intensity mark region. Interlacing the additive deterministic
noise with those finite-rate jumps gives a unique consistent actual
Markov family even though the outer sign selector is only Borel.
Equivalently, P's bounded likelihood construction applies because

    int|q_cut-(m+a)|^2nu <=C r_c^(-sigma).           (W21)

The omitted core changes no drift: every row is increment even. The
consistent preterminal laws have a cadlag terminal extension by the
uniform stable characteristic bounds, as in P. Thus a common preterminal
component can use the same common continuation through the focus.

W21 still has a negative power of the smoothing scale. It does NOT
follow from W18 that its action is bounded by Rbar/V: a hard sign can
change the row even when the curvature amplitude is arbitrarily small.
Therefore G's relative-sign conditional-action lemma is not silently
applied to W19. The present gain is the rigorous removal of a_e from
the source ledger; any better inverse comparison for this hard-core
row, or any hybrid row combining both advantages, needs its own proof.
The global colour-retention/common-mass parameter inequality remains
an explicit unresolved comparison.
