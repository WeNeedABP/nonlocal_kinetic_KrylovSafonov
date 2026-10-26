# A common bounded invariant velocity weight and kinetic regularization

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: new complete proper-subclass candidate; independent audit required.
The weighted averaging argument below is separate from BAH's constant-measure
Kolmogorov comparison and does not assume that a rough weight multiplies H^s.

## CIW1. Proposed theorem and scope

Use the original target and sigma=2s in (0,2). Suppose its kernel has a
measurable global velocity extension preserving every original row, stable
bounds, and increment evenness. Assume there is ONE measurable function
q:R^d->(0,infinity), independent of t and x, such that

    0<c_q<=q(v)<=C_q<infinity,
    integral q(v)L_(t,x)phi(v)dv=0
       for every compact smooth phi and almost every (t,x). (CIW1.1)

Then the target-shaped interior Holder estimate holds with constants
depending only on d,s,lambda,Lambda,C_q/c_q. No regularity of q in velocity
is required. Normalize c_q=1, and write kappa=C_q/c_q.

This is an extra common-invariant-weight hypothesis. It is not asserted
for general target kernels. For example, if L=a(v)L_0 where L_0 belongs
to the balanced class BAH1 and a is any fixed measurable positive bounded
function, then q=1/a is invariant. Rough a may give an unbounded
distributional transpose defect, so this example is beyond BDH's bounded
defect class. The weight must be common to all (t,x); arbitrary changing
invariant weights do not satisfy the argument below.

## CIW2. Weighted sector and energy

Define E_q(f,g)=-integral q(Lf)g. The product identity and CIW1.1 give

    E_q(f,g)+E_q(g,f)=integral q Gamma_K(f,g).

Repeat BSC3's dyadic proof, inserting q in every integral. The outgoing
bound uses ||q Lf_j||_2<=kappa C Lambda 2^(sigma j)||f_j||_2;
the mixed increment bound uses qK<=kappa Lambda nu. Consequently

    |E_q(f,g)|<=C kappa Lambda ||f||_(dot H^s)||g||_(dot H^s),
    E_q(f,f)>=(lambda/2) integral integral |delta_w f|^2 nu(dw)dv.
                                                               (CIW2.1)

Thus qL maps H^s to H^(-s), and weighted testing yields the usual
L-infinity_t L2_(x,v) and L2_(t,x)H_v^s energy bounds. The transport is
skew for the measure q(v)dx dv, because q is independent of t,x.

CAUTION: CIW2.1 does not say that L maps H^s to H^(-s), or that qf is
in H^s. We therefore cannot insert qf into the ordinary fractional
Kolmogorov argument. The following elementary replacement uses velocity
averages and positivity of q.

## CIW3. Velocity averaging with endpoint traces

Let g in L2((a,b)xR^(2d)) have L2 endpoint traces g_a,g_b, and suppose

    Tg=H,      H in L2((a,b)xR_x^d;H_v^(-s)).               (CIW3.1)

For phi smooth, supported in a velocity ball of radius at most one, its
moment m(t,x)=integral phi(v)g(t,x,v)dv, extended by zero outside [a,b],
satisfies

    ||m||_(L_t^2 H_x^beta)
      <=C_phi[||g||_2+||H||_(L_(t,x)^2 H_v^(-s))
                               +||g_a||_2+||g_b||_2],
    beta=s/[2(1+s)]>0.                                    (CIW3.2)

The constant may be bounded by C(d,s)(||phi||_(C^1)+||phi||_2), and is
independent of the center of its support. The interval length enters only
the harmless low-spatial-frequency part through ||g||_2.

Proof. Fourier transform in (t,x) after extending g,H by zero. Distributionally,

    i(tau+v.xi)g_hat=H_hat+B,
    B=e^(-i tau a)(g_a)_hat(xi,v)-e^(-i tau b)(g_b)_hat(xi,v).

For |xi|>=1 put A=|xi|^(s/(1+s)) and
R(v)=phi(v)/(A+i(tau+v.xi)). Pair the identity
(A+i(tau+v.xi))g_hat=A g_hat+H_hat+B against R.
Slicing velocity in the xi direction gives, uniformly in tau,

    ||R||_2<=C_phi(A|xi|)^(-1/2),
    ||R||_(H^1)<=C_phi |xi|^(1/2)A^(-3/2).

The derivative of phi contributes a smaller term because A<=|xi|.
Interpolation yields

    ||R||_(H^s)<=C_phi |xi|^(s-1/2)A^(-s-1/2).

The first two terms in the moment representation therefore satisfy

    |A integral g_hat R|+|<H_hat,R>|
       <=C_phi |xi|^(-1/[2(1+s)])
                           [||g_hat||_2+||H_hat||_(H^(-s))].

For each endpoint, Cauchy--Schwarz in velocity and integration in tau give

    integral_tau |integral (g_a)_hat R|^2 d tau
       <=||g_a_hat(xi,.)||_2^2 integral_tau ||R||_2^2 d tau
       =(pi/A)||phi||_2^2||g_a_hat(xi,.)||_2^2.

The same holds at b. Multiplication by |xi|^(2beta) cancels A^(-1).
Because beta<=1/[2(1+s)], integration in xi,tau proves the high-frequency
bound. At |xi|<1 use Cauchy--Schwarz directly on m and ||g||_2. This proves
CIW3.2, with no derivative assumption on g in velocity.

## CIW4. Recovering f from averages of qf without differentiating q

Suppose f in L2_(t,x)H_v^s, g=qf satisfies CIW3.1, and both endpoints of
g are in L2. Let S_epsilon be convolution by a nonnegative smooth velocity
mollifier of radius epsilon<=1, and define

    R_epsilon f=S_epsilon(qf)/S_epsilon q.

The denominator is between 1 and kappa. Jensen and the fractional
translation estimate give

    ||f-R_epsilon f||_2
       <=C kappa epsilon^s ||f||_(L_(t,x)^2 dot H_v^s).      (CIW4.1)

Indeed the pointwise error is a q-weighted average of f(v)-f(v-w), and
the mollifier is bounded by C epsilon^(2s)|w|^(-d-2s) on its support.

Fix any finite R. Apply CIW3.2 to the mollifier centered at each v in B_R,
then integrate in v. Its C1 norm is <=C epsilon^(-d-1), so

    ||R_epsilon f||_(L_(t,v in B_R)^2 H_x^beta)
       <=C_(R,kappa) epsilon^(-d-1) N,                     (CIW4.2)
    N=||g||_2+||H||_(L_(t,x)^2 H_v^(-s))
                              +||g_a||_2+||g_b||_2.

Division by S_epsilon q commutes with x differences, because q depends
only on velocity. Combining CIW4.1--2 yields for |h|<=1

    ||f(t,x+h,v)-f(t,x,v)||_(L2(t,x,v in B_R))
       <=C[epsilon^s ||f||_(L_(t,x)^2 H_v^s)
                         +|h|^beta epsilon^(-d-1)N].

Choose epsilon=|h|^(beta/(s+d+1)). This proves a B_(2,infinity)^gamma
bound in x, with gamma=s beta/(s+d+1)>0. Taking any gamma'<gamma and
integrating the difference quotient gives an H_x^gamma' bound. This last
step is elementary: the small-h radial integral has exponent
2(gamma-gamma')-1>-1; large h use the L2 norm.

Multiply f by a smooth velocity cutoff equal to one on B_R. Its H_v^s
norm is controlled by the usual increment product formula. With
delta=min(s,gamma/2)>0, the separate x and v bounds imply an H_(x,v)^delta
bound by Fourier comparison of the multipliers. If also
f in L-infinity_t L2_(x,v), Sobolev embedding in 2d spatial/velocity
dimensions, followed by interpolation with this time-supremum bound,
gives

    ||f||_(L^p((a,b)xR_x^dxB_R))
       <=C[||f||_(L-infinity_t L2)+||f||_(L_(t,x)^2 H_v^s)+N],
    p=2+2delta/d>2.                                       (CIW4.3)

One may decrease delta if desired to stay strictly below the Sobolev
endpoint. Thus a positive integrability gain is available for a rough
bounded common q, despite qf having no controlled velocity H^s norm.

## CIW5. Exact solution comparison avoids the subsolution defect measure

The averaging lemma requires an equality, not a subsolution inequality.
To apply it to a nonnegative truncation G with

    (T-L)G<=H0,         H0>=0 in L2,

construct the global weighted energy solution F of

    (T-L)F=H0,         F(a)=G(a).                           (CIW5.1)

Here the equation is defined as T(qF)=qLF+qH0, with qLF supplied by
the form CIW2.1. Its construction and comparison use no multiplier theorem.

One concrete existence procedure is as follows. First restrict velocity to
B_n with zero exterior values and add epsilon Delta_x. Use the Hilbert
space L2(q dx dv), with form domain H_x^1 intersect L_x^2 H_(0,v)^s(B_n).
The diffusion form is CIW2.1 restricted to this space, the x-viscosity
contributes epsilon integral q|grad_x F|^2, and v.grad_x is skew because
q depends only on v. On B_n its form is bounded on this domain. Finite
Galerkin approximations with smooth compact basis functions give the
measurable-time variational solution by the energy estimate. Approximate
the initial data in L2(q) and the source in L2.

The estimates, uniformly in n,epsilon, are

    sup_t||F(t)||_2^2+||F||_(L_(t,x)^2 H_v^s)^2
       +epsilon||grad_xF||_2^2
          <=C[||G(a)||_2^2+||H0||_2^2].                   (CIW5.2)

The transport term cancels, and Gronwall controls the inhomogeneous L2
part. Pass first along n->infinity and epsilon->0 by weak compactness.
The bounded form CIW2.1 passes weakly against every compact test; the
viscosity term tends to zero by its displayed energy factor. This gives
CIW5.1 on all velocities and positions, with L2 initial trace and weak L2
endpoint traces. Local weak time continuity follows from the equation with
a compact velocity cutoff; uniform L2 bounds extend it to arbitrary L2
test functions. Thus the traces needed in CIW3 exist and are bounded.

For completeness, positivity and comparison are energy properties. For
W, positivity of K gives

    E_q(W,W_+)>=E_q(W_+,W_+)>=0.

The weighted transport chain rule is justified by smoothing in t,x only;
this commutes with q and with v.grad_x. First insert a smooth bounded
velocity cutoff zeta_R, so the transport integration uses only bounded
velocities; no global vF in L2 is required. Positive-part continuity in
H^s and strong convergence of the (t,x) mollifications pass the form terms
at fixed R. Then zeta_R W_+ converges to W_+ in H^s as R increases, and
CIW2.1 passes the diffusion term; monotone cutoffs pass the weighted L2
term. The initial strong L2 trace follows from the construction's energy
inequality and weak initial convergence. Applied to the negative
part of F and then to (G-F)_+, this proves F>=0 and G<=F. For G obtained
by convex truncation, its weighted weak inequality is derived directly
from the pointwise smooth convex approximations and the form limit. One
does not multiply an already formed singular defect measure by rough q.

Now H=T(qF)=qLF+qH0 belongs to L_(t,x)^2 H_v^(-s), with norm controlled
by CIW2.1 and CIW5.2. Apply CIW4.3 to F and its bounded endpoint traces.
The conclusion is the local-velocity gain

    ||G||_(L^p((a,b)xR_x^dxB_R))^2
       <=C_R[||G(a)||_2^2+||H0||_2^2].                   (CIW5.3)

This is the replacement for BAH3.4. It is important that the comparison
solution satisfies an exact equation; direct averaging of the truncation
would leave an unestimated positive measure.

## CIW6. Completion of the proper-subclass regularity argument

For a normalized local subsolution 0<=u<=1, the cutoff truncation
G=(u+phi-1)_+ satisfies the weighted version of BAH4.1 with the nonnegative
source H0=C delta^(-2)1_(G>0). Apply CIW5.3 with a velocity ball containing
the inner cutoff region. It gives exactly the Lp estimate needed for the
superlinear recurrence BAH4.3; the numerical exponent p-2 is positive.
All constants depend only on the structural parameters and kappa.

The corrected barrier BAH5, comparison, and the geometric propagation/
oscillation argument BAH6 now apply. Under a kinetic translation and scale,
the common weight becomes q_r(v)=q(v0+rv), still independent of t,x and with
the same ratio kappa; its invariance follows by a change of variables in
CIW1.1. Thus this class is closed under all the required rescalings.

When a global solution is needed outside the original (t,x) region in
CIW5, extend the kernel there by any one fixed admissible frozen kernel
having the same invariant q; such a frozen kernel exists among the given
almost-everywhere parameter values. This changes no original equation and
preserves all constants. The compact-cylinder classical/weak justification,
essential norms and Euclidean conversion are precisely those in BAH7.

This proves the candidate CIW1 conclusion if every analytic step above,
especially the global weighted energy construction and comparison, passes
independent audit. The exact original target has no common q hypothesis,
so it remains unresolved even if this candidate is validated.
