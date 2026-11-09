# A finite quadratic source clock is negligible at the stable copy scale

Date: 2026-11-09 UTC. Author: `/root`.
Abbreviation: FQC.
Status: **proved convolutional scale lemma and absolute-derivative guard;
independent audit requested.** This extends the scale limitation in GSC
from its Gamma family to deterministic even convolutional source flows.
It does not bound a signed native current or rule out other methods.

## 1. Exact deterministic convolutional source flows

Fix 0<sigma<2 and nu(dw)=|w|^(-d-sigma)dw. Let b_r(w) be nonnegative,
measurable, even in w, and bounded above by a fixed constant. Define

    A(r)=int_0^r int b_s(w)^2 nu(dw)ds,
    A(r_0)<infinity.                                    (FQC1)

Then A(r) tends to zero as r decreases to zero. Let Y be the additive
pure-jump process with deterministic jump measure b_r(w)nu(dw)dr and
the even compensation convention, starting from zero. The full
stable upper bound ensures its existence by the usual compensated
small-jump and finite large-jump construction. Write K_r=Law(Y_r).
Its characteristic function and distributional evolution are

    Khat_r(xi)=exp[-Psi_r(xi)],
    Psi_r(xi)=int_0^r int (1-cos(xi.w))b_s(w)nu(dw)ds,
    partial_r K_r=L_(b_r) K_r,      K_0=delta_0.         (FQC2)

The added channel can have infinite total activity. No finite first
absolute velocity moment or density of K_r is required.

This is exactly the convolutional case in which an actual added
source L_(b_r)^*rho cancels a changing velocity observation in
D=partial_t-partial_r: the two terms in

    P=rho*_v K_r,
    (L_(b_r)^*rho)*K_r-rho*partial_r K_r                 (FQC3)

cancel before applying any nonlinear information functional.
The original physical row, transport commutator, and all information
faces remain. FQC3 assumes the SAME deterministic mark row b_r in
the actual source and in the observation evolution. A state-dependent
average row is not silently substituted for it.

## 2. Why a finite likelihood cost gives FQC1

Suppose an actual lower-row channel has predictable density h_r(w)
relative to Lebesgue mark measure, with

    0<=h_r(w)<=C_0 nu(w),

and it is multiplied by 1+g_r(w), g_r>=0. If its ADDED density is
the deterministic convolutional channel,

    g_r(w)h_r(w)=b_r(w)nu(w),                            (FQC4)

then pointwise, including zero-density sets,

    b_r(w)^2 nu(w)
       =g_r(w)^2 h_r(w)[h_r(w)/nu(w)]
       <=C_0 g_r(w)^2 h_r(w).                           (FQC5)

Consequently any finite quadratic likelihood clock
int_0^(r_0) int g_r^2 h_r dw dr implies FQC1. The same implication
holds when h and g depend on the actual incoming history, provided
their product is the deterministic row in FQC4. It is a necessary
cost implication, not a new construction of the likelihood or a claim
that its second moment is determined by a random clock.

For a finite channel h_r=kappa_r Gamma_r and mark-independent tilt,
this is precisely the quadratic clock used in MQC/GSC. The proof
does not require the Gamma form or a scalar width parameter.

## 3. The source has vanishing displacement at the critical scale

Scaling and rotation of the stable mark measure give

    int (1-cos(xi.w))^2 nu(dw)=c_(d,sigma)|xi|^sigma.     (FQC6)

The integral is finite at zero because the numerator is of fourth
order, and at infinity because sigma>0. Cauchy--Schwarz in time and
mark therefore gives

    0<=Psi_r(xi)<=C sqrt(A(r)) sqrt(r |xi|^sigma),
    Psi_r(r^(-1/sigma)xi)<=C |xi|^(sigma/2)sqrt(A(r)).  (FQC7)

Thus the characteristic functions of r^(-1/sigma)Y_r tend pointwise
to one, and

    r^(-1/sigma)Y_r -> 0 in distribution and probability. (FQC8)

The probability statement is a statement about concentration at a
constant and does not need a common coupling across r. The additive
construction also gives the following stronger maximal estimate:

    P(sup_(s<=r)|Y_s|>R)
                      <=C sqrt(A(r))sqrt(r R^(-sigma)). (FQC9)

To verify it, split at mark size R/2. Cauchy--Schwarz bounds the
expected number of larger marks by

    sqrt(A(r)) sqrt(r int_(|w|>R/2)nu(dw))
                         <=C sqrt(A(r))sqrt(r)R^(-sigma/2).

The retained compensated small-jump martingale has bracket bounded by

    int_0^r int_(|w|<=R/2)|w|^2 b_s(w)nu(dw)ds
       <=sqrt(A(r)) sqrt(r int_(|w|<=R/2)|w|^4nu(dw))
       <=C sqrt(A(r))sqrt(r)R^(2-sigma/2).

Doob's L2 inequality, divided by R^2, has the same bound. The even
finite-annulus compensator is zero, so on the event with no larger
mark this martingale accounts for the full velocity displacement.
This proves FQC9 and, for every fixed epsilon>0,

    P(sup_(s<=r)|Y_s|>epsilon r^(1/sigma))
                   <=C epsilon^(-sigma/2)sqrt(A(r))->0.  (FQC10)

If the source velocity is transported during this interval, its
integrated displacement obeys

    |int_0^r Y_s ds|<=r sup_(s<=r)|Y_s|.

Hence it is also negligible at the natural spatial scale
r^(1+1/sigma). This last statement is a path estimate. An exact
kinetic observation cancellation still needs its own directed
transport identity; FQC3 asserts only the stated velocity convolution.

## 4. The full stable derivative keeps its critical absolute size

Let p_r be the velocity density of the fixed additive stable copy
with generator L_nu. Thus

    p_r(v)=r^(-d/sigma)p_1(v/r^(1/sigma)).

Write M_r=Law(r^(-1/sigma)Y_r). By FQC8, M_r converges weakly to
delta_0. For every f in L1,

    ||f*M_r-f||_1 ->0.                                 (FQC11)

Indeed the L1 translation modulus of f tends to zero at the origin,
is bounded by 2||f||_1 everywhere, and can be integrated against
the concentrating probability M_r. In particular the scaled copied
density converges in L1 to p_1; the added observation has not created
a broader velocity width at this scale.

The additive stable density has F=L_nu p_1 in L1, with

    c_*:=||F||_1>0.

These are the stable heat-derivative facts already used in AHC:
the heat scaling identity gives
F=-(d p_1+v.grad p_1)/sigma, whose stable density bounds give L1
integrability; its Fourier transform is nonzero. Translation
invariance, scaling, and FQC11 imply

    r ||L_nu(p_r*K_r)||_1
                  =||F*M_r||_1 -> c_*>0.               (FQC12)

Thus for every fixed protocol satisfying FQC1 there exists a positive
fine radius below which

    ||L_nu(p_r*K_r)||_1>=c_*/(2r).                      (FQC13)

This is an asymptotic lower bound for an ABSOLUTE derivative of a
point-prior stable copy. It does not give a lower bound for a colored
information current; identical tags still have zero current.

For the full joint kinetic copy G_r, integrating over the spatial
variable gives p_r. Hence total-variation contraction under that
projection yields, whenever the joint derivative is integrable,

    ||L_nu^v(G_r*_v K_r)||_1
                       >=||L_nu(p_r*K_r)||_1.           (FQC14)

If that joint derivative is only a distribution, FQC12 still rules
out a finite-measure domination with total variation o(1/r), because
its velocity marginal already has the stated L1 norm.

## 5. Exact scope and relation to GSC

GSC proves for its Gamma family that an exact bounded-row source
capacity forces H(r)^sigma=O(r), and that finite quadratic cost
improves this to o(r). FQC replaces a width parametrization by the
actual source mark action. It shows that ANY deterministic even
convolutional flow satisfying the finite quadratic cost implication
FQC5 is negligible at the stable copy scale, and that the full
absolute stable derivative still costs asymptotically c_*/r.

The conclusion is for each fixed protocol. A uniform bound on total
quadratic clocks over a family does NOT imply uniform smallness of
their tails A(r); that would require a separate equiintegrability
assumption. This is consistent with the native order in which a
protocol is fixed before the fine copy floor is removed.

The result does not cover arbitrary observation kernels with a signed
scale derivative, state-dependent receiving transformations, or
cancellations using the original signed current itself. It does not
pay the transport commutator or eliminate a receiving refit. It only
excludes obtaining an integrable absolute point-prior derivative by
exact deterministic convolutional compensation of finite quadratic
cost. The original target and its signed temporal upper bound remain
unresolved.

Frozen inputs: GSC `3b2c90e5e1776f86cadb201ab2497de05e02608d`;
AHC `e96d014824a32e60108e98137f04795aecbd0059`;
MQC `021621f312450332d6b11667fe54fc8842ccb0a0`.
