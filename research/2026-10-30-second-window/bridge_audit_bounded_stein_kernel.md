# Independent audit of the bounded all-dimensional Stein kernel

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Audited source: [SDK](clock_bounded_stein_dilation_kernel.md), Git blob
`793d9e87978f113b1b146d3c265e72f5d867919b`.
Result: **NO GAP FOUND in the explicit kernel, stability and dilation
identities.** Actual stationary realization is treated separately in SDR.

## ASK1. Positivity and the vector divergence identity

The decomposition `p=epsilon g+(1-epsilon)r`, epsilon=a/2, is into
positive centered probability densities. Its residual satisfies
`r/g<=(b-epsilon)/(1-epsilon)=K`. For independent centered Y,Y' of law r,

    (1/2)E[(Y-Y')(phi(Y)-phi(Y'))]=E[Y phi(Y)].

Writing the difference of phi as its gradient integral along the chord
and changing variables to `z=Y'+t(Y-Y')`, `D=Y-Y'`, gives SDK2--4.
The transformation has absolute Jacobian one, and the trace integral is
`E|Y|^2`. This is a vector-valued Stein identity, so it supplies the full
first divergence `div M_r=-z r`, not merely its scalar second divergence.

The positive matrix integrand makes `M_r<=K^2M_g` valid in Loewner
order. For the Gaussian pair, the conditional covariance of D given its
chord point is `I/v_t`, and its conditional mean is `(2t-1)z/v_t`.
This checks every term of SDK6.

## ASK2. The global bound and the retained Gaussian lower bound

Since `1-v_t=2t(1-t)` and v_t<=1,

    g_(v_t)(z)/g(z)
        <=2^(d/2)exp[-t(1-t)|z|^2].

Symmetry about t=1/2 and `t(1-t)>=t/2` on the first half imply
`|z|^2 int_0^1 exp[-t(1-t)|z|^2]dt<=4`.
The scalar conditional-covariance term is at most 2, and the coefficient
of z z^T is at most 4. Their integrals, including the prefactor 1/2,
therefore give exactly the admissible constant `9*2^(d/2)`.

Adding epsilon g I before dividing by p is decisive. It gives
`tau>=epsilon/b I`, while the secant upper bound and p>=a g give SDK11's
upper constant. No lower bound for the tangential part of M_g/g is
needed. Both constants are uniform over the measurable tilt and every
spatial point up to the chosen representatives.

## ASK3. Dilation, regularization, and scaling

Scaling the first-divergence identity gives
`div_y(A_u p_u)=-y p_u/u`. Differentiating the dilation in a compact test
gives the factor 1/(2u) and hence the actual-covariance forward equation
SDK13. The density tends weakly to delta_0 by its finite Gaussian moments.
This is a forward density calculation; SDK correctly keeps martingale
realization separate.

For regularization, r_n converges almost everywhere and is bounded by
one fixed multiple of g. The integrated secant-matrix difference is
bounded by a constant times

    int int |y-y'|^2
          |r_n(y)r_n(y')-r(y)r(y')|dy dy'.

Gaussian domination gives convergence to zero. Division by p_n,p>=a g,
together with M_n,M<=C g I, proves tau_n->tau in L1(g). The same
bounded domination pays averaging over any finite parameter distribution.
The Polish coding and jointly Borel representative are compatible with
these equivalence-class statements.

At an actual clock mark, scaling by sqrt(Q) and changing the time
variable from fraction u to operational length q u gives
`C=(Q/q)tau`. Its density divergence is precisely
`-(v-v_pre)p_(Q,u)/(q u)`. This verifies the zero remainder and all scale
factors in SDK15--16. The reverse regression in SDK17 follows if the
companion realization is stationary and reversible: its coordinate OU
mean decays by e^(-(t-s)/2), and dilation converts that decay into v/u.
It is not a Gaussian conditional-law claim.

The result removes the within-bridge remainder for this alternative
bridge choice. It does not bound the incoming posterior or settle the
spatial trace, and the source retains those limitations.
