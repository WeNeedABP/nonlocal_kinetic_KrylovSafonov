# Fixed-order continuation: the exact viscosity Liouville obligation

Date: 2026-10-27. Authors: `/root/recover_near_local` and its independent
reconstructor `/root/recover_near_local/audit_order_openness`.
Status: conditional openness theorem and a classical Liouville consequence.
The required continuous-viscosity Liouville hypothesis below is NOT proved.
This note does not continue the near-local band to every order.

Inputs read: `near_local_weighted_holder_blowup_20261026b.md` (NLB), Git
`2ff92ef6aa9d1194fdce93e7cd52a9d6e6b63879`;
`nonlocal_jensen_uniform_residual_20261026b.md` (JSR), Git
`9c63ba6f8b53bc2c04584a7c1f2e65d29cfbdc38`; the exact near-local corollary
NTC, Git `bb2b49a6f8421da2b1f8f40affb84e95fa748009`; and the previously
proved conditional projected-occupation bridge CB. The new distinction
from NLB is that at a fixed order below two the nonlocal tails SURVIVE.

## FVO1. Precise sufficient hypothesis and conditional conclusion

Fix d, lambda, Lambda and sigma0 in (0,2). Write M_sigma^+ and M_sigma^-
for the normalized increment-even extremals in NLB5, with factor
(2-sigma)/2. Fix 0<alpha<min(1,sigma0). Assume:

**VNL(sigma0,alpha).** Every continuous function u on
(-infinity,0] x R^(2d), satisfying the nonlocal viscosity sandwich

    M^-_(sigma0) u <= T u <= M^+_(sigma0) u,
    T=partial_t+v dot grad_x,

on t<0, with a continuous trace at zero and kinetic growth

    sup_{-R^sigma0<=t<=0, |x|<=R^(1+sigma0), |v|<=R}|u|
                                              <=C_u(1+R^alpha),

is constant. Viscosity tests are inserted only in a small receiving
velocity ball; the actual u is retained outside it. The growth and
alpha<sigma0 make those tails integrable.

Then there exist delta>0 and C<infinity such that bounded classical
solutions of the normalized original equation

    T f=(2-sigma)L_(sigma,k)f+h

on the fixed NLB boxes satisfy its kinetic C^alpha estimate for every
|sigma-sigma0|<delta. Constants have the structural dependencies and
the fixed VNL input. The same exterior essential-norm convention as NLB
is allowed. This is openness around ONE order with a proved viscosity
Liouville premise; VNL is the material missing hypothesis.

## FVO2. Weighted blowup at orders possibly below one

Suppose the conditional conclusion fails. Choose sigma_n->sigma0 and
normalize ||f_n||_infinity+||h_n||_infinity<=1, with inner seminorms
diverging. Restrict all orders to a compact interval
[sigma_-,sigma_+] contained in (0,2), with alpha<min(1,sigma_-).
Use NLB's central kinetic quasi-distance d_sigma, boundary weight b_sigma
(omitting the top time), and weighted seminorm M_n.

The same quasi-triangle calculation is valid below one: for example
(r1^sigma+r2^sigma)^(1/sigma)<=C(r1+r2), with C uniform on this
fixed order interval. The position cross terms have degree1+sigma.
There is one finiteness correction to the near-local wording: on a
bounded phase box, individual Euclidean derivative bounds give

    |f(z)-f(z')|<=C_f d_sigma(z,z')^min(1,sigma)

for d_sigma<=1. The time increment is O(d_sigma^sigma), so the exponent
one cannot be asserted uniformly below sigma=1. Our strict choice of
alpha makes the weighted seminorm finite nevertheless. No individual
derivative bound enters any uniform estimate.

Choose the same half-maximizing pair, later time first, with distance
r_n, minimum weight b_n, and amplitude A_n. Then

    A_n >= (M_n/2)(r_n/b_n)^alpha,
    r_n/b_n ->0,       R_n=c b_n/r_n ->infinity.

The exact kinetic dilation and division by A_n yield on expanding
backward balls

    |u_n(z)-u_n(z')|<=C d_(sigma_n)(z,z')^alpha,
    |u_n(z)|<=C d_(sigma_n)(0,z)^alpha,
    ||h_tilde_n||<=r_n^sigma_n/A_n<=2/M_n ->0.

The varying distances converge locally to d_sigma0 and give a common
Euclidean modulus (one may use alpha/(1+sigma_+)). A subsequence thus
converges locally uniformly through the cap to an ancient u. The
normalized second point has distance one and value of absolute size
one, whereas u(0)=0. Growth is O(R^alpha). The limit is nonconstant.

## FVO3. Tight nonlocal tails, not their disappearance

For a center in a fixed compact set, NLB's weighted estimate gives
|u_n(z_w)|<=C(1+|w|^alpha) for |w|<=c1 R_n. Outside this range the
whole-velocity bound gives C/A_n. Consequently, for a fixed LARGE R,
the absolute contribution from |w|>R is bounded by

    C R^(alpha-sigma_-)
      +C(2-sigma_n) A_n^(-1) R_n^(-sigma_n)
    <= C R^(alpha-sigma_-)
      +C M_n^(-1) R_n^(alpha-sigma_n).

The second term tends to zero. The first tends to zero only when R
tends to infinity. Unlike the near-local argument, one cannot discard
all increments outside a fixed SMALL test radius eta.

For pointwise classical equations, patch an upper test phi into
|w|<eta at the nearby upper contacts, retain u_n for eta<=|w|<=R,
and use the displayed large-tail bound. On the fixed annulus
eta<=|w|<=R, local uniform convergence, convergence of sigma_n, and
bounded convergence pass the entire nonlinear extremal integrand to
the limit. On |w|<eta the smooth test and sigma_+<2 give ordinary
dominated convergence. Finally send R to infinity. This produces

    T phi <= M^+_(sigma0)[phi inside eta, u outside eta].

The lower-contact inequality is analogous. These are exactly the
nonlocal viscosity sandwich at sigma0, not a local differential limit.

For the a.e. equation after exterior clipping, one extra order of steps
is necessary. First truncate only the outer increments |w|>R and pay
the displayed uniform error. On the compact center neighborhood, all
receivers with |w|<R lie inside the expanding original classical region
for n sufficiently large. Its transport derivative and truncated
classical extremal integral are therefore continuous; the inequality
extends from a.e. centers to the selected contact. One may then patch
phi only in the small ball eta and pass to the limit as above. This
retains the genuine intermediate tails while avoiding evaluation of an
exceptional exterior or h representative at a prescribed contact.

VNL(sigma0,alpha) now makes u constant, a contradiction. This proves
the conditional openness assertion.

## FVO4. What the classical estimate already implies

Suppose the bounded classical estimate is known at sigma0 with kinetic
exponent beta>0. It does imply the analogous ANCIENT CLASSICAL
Liouville theorem for growth alpha<min(beta,sigma0). Thus the obstacle
in FVO1 is specifically the viscosity class, not polynomial tails.

Indeed a classical function in the extremal sandwich admits, pointwise,
an even kernel between lambda and Lambda realizing T u: interpolate
between the minimizing and maximizing second-difference kernels. Its
growth makes all original integrals defined. On a radius-R time-space
box, smoothly clip its values at a height C'R^alpha chosen large enough
that clipping leaves u unchanged whenever |v|<=2R. The clipped function
is bounded at all receiving velocities. On the smaller velocity box,
the only operator change comes from |w| at least a fixed multiple of R,
and its absolute value is at most C R^(alpha-sigma0). Its classical
transport derivative is unchanged there. Apply the fixed-order bounded
classical estimate after kinetic dilation by R. The normalized source
has size at most C R^alpha, as does the clipped solution. Hence the
oscillation on any fixed inner box is at most C R^(alpha-beta), which
tends to zero. Increasing R proves constancy.

The smooth clipping can be chosen equal to the identity on the admitted
value range and uniformly bounded beyond twice that range. All altered
receivers remain in the original whole-velocity strip. This argument
does not apply to a merely continuous viscosity u, because the cited
classical theorem cannot be applied to its clipped version.

## FVO5. Why JSR does not discharge VNL

JSR proves that a lower viscosity supersolution can be inf-convolved
and mollified to smooth functions with a uniformly vanishing POSITIVE
error in T W+M^- W<=H. Reversing signs gives a separate smooth upper
approximation for the opposite inequality. The inf-convolution does
not preserve the other side of the Pucci sandwich. A common sequence
of smooth functions satisfying BOTH inequalities with uniformly
bounded errors is not constructed by those two statements.

In particular, choosing the minimizing kernel for a lower approximate
supersolution controls only the positive part of its selected source;
the negative part can remain large. The bounded-source two-sided
classical theorem is therefore not applicable. Taking independent
upper and lower approximations, although their values both converge to
u, does not turn either one into a two-sided classical solution.

An actual two-sided approximation theorem, or a one-sided nonlocal
growth/hitting estimate that directly yields viscosity Pucci regularity,
would repair this interface. The earlier CB theorem shows that uniform
projected PHYSICAL spacetime occupation would suffice for the latter
route. JSR removes the separate residual-occupation payment from that
approximation step; it does not prove the underlying physical hitting
estimate. Original energy budgets are solution-weighted and do not
by themselves supply the unweighted small-set occupation required there.

Finally, even a proof of openness at each currently good order is not
by itself an open-and-closed argument for all (0,2). A lower endpoint
could lose its exponents or constants. Continuing the entire interval
also needs quantitative control or a proved endpoint viscosity
Liouville theorem. No such endpoint assertion is made here.
