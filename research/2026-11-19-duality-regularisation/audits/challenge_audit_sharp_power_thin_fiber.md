# Independent audit: sharp power collision work in an oblique tube

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `../notes/duality_sharp_power_thin_fiber_collision.md`, frozen
blob `975b63d48e220dc9163178c2f5d84d32bed85aa6`.
Supporting point-prior note read completely: blob
`67cec2e7f8a88c7f4d733191304df49202d98bbf`.

Verdict: **NO_GAP_FOUND in the stated instantaneous thin-tube theorem.**
The negative collision work is a genuine extension from a point prior
to every finite prior in the declared oblique tube, with every original
source-dependent even row retained. It is not a general-prior theorem.

## 1. Gaussian geometry and the uniform kernel bounds

The determinant-one change `(x,v)->(x,v+x/(2h))` diagonalizes Q_p into
covariances `2h^(p+2)I` and `epsilon^2 I`, with
`epsilon^2=h^p/2`. The center of the second coordinate is exactly
`V+X/(2h)`. Since the entire prior satisfies (T1), the Gaussian-weighted
conditional center law at every output x has the same tube support.
No regularity of that conditional law in x is needed.

For the inherited kernel estimate, let q_G denote the Gamma variance.
Gaussian small-ball probabilities are comparable to
`min(1,(epsilon^2/q_G)^(d/2))`, equivalently to
`(1+q_G/epsilon^2)^(-d/2)`. This proves both sides of
`k_epsilon(0)~epsilon^(-d)M_epsilon`.

The contribution to k_epsilon(0) from `q_G<epsilon^2` is bounded above
by `C m^b epsilon^(2b-d)`. The adjacent interval
`epsilon^2<q_G<2epsilon^2` supplies a matching positive lower bound
when `m epsilon^2<=1`. Thus restricting to `q_G>=epsilon^2` retains
a fixed fraction of k_epsilon(0). Every retained Gaussian has variance
at least `2epsilon^2`, proving the lower exponential in (T5).
Radial monotonicity proves the upper bound by k_epsilon(0).
This verification covers all three cases `2b<d`, `2b=d`, and `2b>d`.

The support radius L then gives exactly

    exp[-(s+L)^2/2]<=r/r0
       <=C exp[-(s-L)_+^2/2+(s+L)^2/4],
    s=|y-u0|/epsilon.

Completing the quadratic yields the claimed `C_L exp(-s^2/8)` upper
bound. The lower and upper estimates together imply both logarithmic
bounds in (T7). The Gaussian x weight cancels from the quotient.

## 2. First variation and its two components

The source test in (T2) follows by differentiating the convex perspective
at fixed h and moving both self-adjoint convolutions back onto the
original measure. The factor W is fixed during this collision variation.
There is no substitution of an observed row for the original source row.

For alpha, Jensen applied to `exp(a log(r/r0))`, using the Gaussian
second moment with a center at distance at most L epsilon, gives the
lower estimate in (T8). The global upper estimate follows pointwise.

For beta, its y convolution is exactly k_epsilon. Its maximum is k0.
Integrating the Gaussian upper envelope for `r^(1+a)` gives
`C_L r0^(1+a) k0 epsilon^d=C_L r0^a`. The x average has unit mass,
even though the conditional center law can vary arbitrarily with x.
All constants can be chosen uniformly for `0<a<=1` before reducing a0.
Thus the bracket in (T10) is at least A0/2 for sufficiently small
structural a0>0.

## 3. The crucial O(a) positive curvature estimate

For arbitrary marks, the global upper bound for alpha and its tube
lower bound imply

    (delta_w^2 alpha)_+
       <=2A0[C_L^a-exp(-C_L a)]<=C_L a A0.

For `|w|<=epsilon`, the outer Gaussian can be differentiated in its
diagonal y coordinate while holding x fixed. A constant A0 integrates
to zero against its second derivative. The inequality

    |exp(a t)-1|<=a |t|exp(a t_+)

combined with (T7) controls the remaining integrand by an O(a) multiple
of a quadratic polynomial in y/epsilon. Every intermediate source
center lies in the enlarged `(L+1)epsilon` tube. Gaussian polynomial
integration therefore gives `C_L a A0 epsilon^(-2)` for its velocity
Hessian. This proves (T11) without differentiating the x-dependent
conditional prior. The O(a) factor is not lost by separately bounding
the two positive power values.

For beta, the exact Gaussian shift identity is

    G_Q(y+a)+G_Q(y-a)
       =2exp(-a.Q^(-1)a/2)cosh(a.Q^(-1)y)G_Q(y).

Convolution with the nonnegative function `J r^(1+a)` gives the lower
paired-difference bound in (T12). Since
`(Q_p^(-1))_(vv)=epsilon^(-2)I`, its scale and factor are correct.
Multiplication by the explicit coefficient a and use of (T9) pay the
adverse part of `-a beta` by the same O(a) stable clock.

## 4. Receiving decrement and the complete row

The convolution in (T13) is an elementary Gaussian integral; its
determinant factor is `(1+a/4)^(-d/2)` and its exponential denominator
is `2(4+a)epsilon^2`, as stated. Taking
`R_a=C_L' a^(-1/2)` with C_L' sufficiently large ensures that both
receivers outside `R_a epsilon` have alpha at most
`A0/[4(1+a)]`. Their beta terms are nonnegative and enter with negative
sign. The sender lower bound then yields the uniform decrement (T14).

The normalization is exact: `W A0=(M_epsilon r0)^a` lies between fixed
positive constants for `0<a<=a0`. The tail integral consequently gives
a negative multiple of `lambda a^(sigma/2)epsilon^(-sigma)`.
The inner positive part is at most
`C_L Lambda a epsilon^(-sigma)` by the paired curvature bounds and
the original increment evenness. All large marks remain in the tail.
No source--receiver symmetry is invoked anywhere in this combination.

Since `sigma/2<1`, a small fixed a makes the negative term dominate
the positive one exactly as claimed in (T3). The row may depend
arbitrarily on the source point and on retained history: the inequality
is pointwise at each source in the tube before integrating against mu.

## 5. Scope that must survive any later use

The entire prior in the nonlinear quotient must satisfy the one tube
premise. Conditioning a general prior on a tube changes both its
denominator and its original-measure first variation; the present proof
does not compare those two functionals. Likewise the tube depends on h,
so a changing partition cannot be treated as a passive label without
its own current/source account.

At L=0, the x-dependent conditional center law is exactly the same point
mass, proving the stated hyperplane extension even for arbitrary spatial
priors and without a velocity moment. The derivative remains an
instantaneous collision statement. No physical transport, source chain
rule, or complete entropy rectangle follows from it without the
additional obligations recorded in the candidate.
