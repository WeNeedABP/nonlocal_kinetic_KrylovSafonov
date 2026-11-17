# Scoped independent audit of SEE27 v1

Date: 2026-11-17 UTC. Reviewer: /root/alternative_route.
Result: **NO_GAP_FOUND in the stated auxiliary scope.**

Frozen candidate read in full:

- `notes/joint_current_student_extension_energy_and_boundary_flux.md`
- Git blob `bba22b78d98bab5da37db48fb3fcd6a37c871b9a`
- Identifier SEE27, version 1.

This review reconstructs the observation calculation independently. It
is not a formal verification, recertification of every cited native
physical ledger, or resolution of the original kinetic Holder target.

## 1. Kernel and optimizer identities

For b=d+beta and k=c epsilon^beta
(epsilon^2+|r|^2)^(-b/2), direct differentiation gives

    (partial_epsilon^2+(1-beta)/epsilon partial_epsilon+Delta_r)k=0.

The epsilon^(-2) coefficient is beta(beta-1)+(1-beta)beta=0.
The remaining coefficient of 1/(epsilon^2+|r|^2) is
-b(2beta+1)-b(1-beta)-bd+b(b+2)=0. This checks the exact
dimension and sign, including all beta>0; no restriction beta<2
is inserted.

At one output, set M=E[phi phi^T k], c=E[G phi k], h=E[G^2 k]
and theta=M^(-1)c. Differentiating h-c^T M^(-1)c twice gives

    r'=h'-2theta^T c'+theta^T M'theta,
    r''=h''-2theta^T c''+theta^T M''theta
                         -2(theta')^T M theta'.

Thus the epsilon optimizer motion has a negative square and cannot
be omitted. The spatial integration by parts gives

    int E[e^2 Delta k]dy
       =2E|grad_y F|^2-2E[e Delta_y F]
       =2E|grad_y F|^2.

The second equality follows from the conditional affine normal
equations at each output. Combining these formulas reconstructs

    R''+(1-beta)epsilon^(-1)R'
          =-2E[|partial_epsilon F|^2+|grad_y F|^2].

No derivative along the sampled noise path is substituted for the
fixed-output parameter derivative.

## 2. Integrability and differentiation

The unconditional nondegenerate affine Gram and the strictly positive
kernel make each posterior Gram positive definite. Boundedness of k
at a fixed positive epsilon makes its second moments finite at every
output. No density of X or uniform posterior eigenvalue is needed.

The conditional affine projection identity

    partial_j F=Pi_aff[e partial_j log k]

and the bounded relative kernel derivatives give the stated global
L2 first-derivative bounds. For second derivatives the exact equation

    M theta''=E[e phi k'']-2M'theta'

is interpreted with unnormalized moments; equivalently divide the
kernel terms by k inside the posterior. Quadratic-form domination
|M'|<=C epsilon^(-1)M pays the second term by the already established
first-derivative estimate. This yields the required conditional
affine-norm bound C epsilon^(-2)sqrt(E[e^2|Y]).

Consequently e Delta F, |grad F|^2, and the parameter derivatives
are integrable. Compact output cutoffs can be removed with their
first/second derivatives of order L^(-1), L^(-2), using these bounds
and the finite risk. The kernel ratios on a compact positive epsilon
interval are bounded above and below uniformly in r, so the stated
equivalent-L2 envelope argument is valid. No fourth velocity moment
is hidden in this observation-only calculation.

## 3. Concavity and both endpoints

For r=epsilon^beta the weighted second derivative equals
beta^2 epsilon^(2beta-2) times the second r-derivative. The risk is
therefore concave in r. Its nonnegativity and global upper bound
EG^2 force every derivative of that concave function to be
nonnegative; otherwise its affine tangent would eventually become
negative. This establishes monotonicity independently of a noise
semigroup or an assumed data-processing order.

For epsilon down to zero, conditional expectation of a noisy affine
predictor given (X,V) is X-measurable affine in V. Jensen proves
R>=R_X. For the reverse inequality, common coefficient-and-X
truncation multiplies the complete affine predictor by one indicator,
so it converges in L2 even when separate coefficient moments are not
known. Bounded continuous compact coefficients are dense in the
finite measure E[(1+|V|^2)1_(X in dx)]. For such coefficients,
X+epsilon Z->X almost surely in the standard coupling and the
integrable bound C(1+|V|^2) permits dominated convergence. This
proves R_0=R_X without a uniform rate.

For epsilon to infinity, rescaling the output gives moment densities
converging pointwise to k_1 times the unconditional moments. The
positive unconditional Gram permits inversion in this pointwise
limit. The explained density lies between zero and h_epsilon,
while h_epsilon converges in L1 by its nonnegative pointwise limit
and unchanged total integral EG^2. Passing integrals proves
R_infinity=R_V, without boundedness or any moment condition on X.

## 4. Energy budget and nonzero boundary flux

For a bounded increasing concave function of r, the inequalities

    r R_mathscr'(r)<=R_mathscr(r)-R_mathscr(0),
    r R_mathscr'(r)<=2[R_mathscr(r)-R_mathscr(r/2)]

give vanishing r R_mathscr'(r) at zero and infinity. Thus
epsilon R'(epsilon) vanishes at both ends. Multiplying the exact
ODE by epsilon and integrating gives

    int_0^infinity epsilon Energy(epsilon)depsilon
                        =(beta/2)(R_V-R_X).

The different quantity q=epsilon^(1-beta)R' equals beta times
the derivative in r. It is nonnegative, decreasing, and tends to
zero at infinity, but its limit at zero need not vanish. Integrating
q'=-2epsilon^(1-beta)Energy proves SEE13. Tonelli then gives exactly

    R(epsilon)-R_X=(2/beta)[int_0^epsilon u Energy(u)du
             +epsilon^beta int_epsilon^infinity u^(1-beta)Energy(u)du].

Both coefficients and exponents in SEE12--14 are correct.

For equal binary masses at X=+-a with independent centered velocity,
the affine slope is zero. The Cauchy Brier density is
epsilon/[4pi(y^2+a^2+epsilon^2)], whose integral is
epsilon/[4sqrt(a^2+epsilon^2)]. Hence q(0)=1/(4a)>0. This confirms
the claimed literal product-birth calibration and the failure of a
generic reflecting zero-noise boundary condition. It is expressly
not an evolved counterexample to native communication.

## 5. Physical pressure interface and limitations

In the same native dimensions and under the same finiteness and
physical-ledger hypotheses as SSC, Cauchy--Schwarz gives
|T|<=2sqrt(P E|grad F|^2). The ODE gives the claimed further
bound sqrt(2P[-R''-(1-beta)epsilon^(-1)R']). Young's inequality
then gives SEE18 with the exact coefficient P/(2delta).

The candidate correctly retains the complete physical feature work,
sources and both noise boundaries as separate obligations. Its fixed
prior theorem does not establish a physical-time comparison, a
zero-noise native rate, an ordinary source sign, or a positive native
coarse face. No such conclusion was used in this audit.

The version/hash above is the precise audit target. Subsequent changes
or extensions require a new scoped review.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
