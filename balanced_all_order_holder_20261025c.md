# Holder regularity under exact transpose balance for every order

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: complete proper-subclass candidate; independent audit requested.
This does NOT resolve the unrestricted target in `launch_message.txt`.

## BAH1. Statement and exact extra hypothesis

Use all definitions and hypotheses of the original target, with
sigma=2s in (0,2). Impose one additional global extension condition: the
kernel admits a measurable extension to all base velocities v in R^d,
at every relevant (t,x), agreeing with the original at v in B_1 for ALL
receiving velocities, with the same stable upper/lower bounds, increment
evenness, and, for almost every (t,x),

    integral_(R^d) L_(t,x) phi(v)dv=0
                   for every phi in C_c^infinity(R^d).       (BAH1.1)

The integral is well defined by the evenness/second-difference formula and
the stable tail. This is distributional transpose balance. No pointwise
principal-value interpretation of L^*1, transpose first-moment bound, or
coefficient continuity is added.

Then constants alpha in (0,1), C<infinity depending only on
d,s,lambda,Lambda satisfy the exact target-shaped estimate

    ||f||_(C^alpha((1/2,1) x B_(1/2) x B_(1/2)))
       <=C[||f||_(L^infinity(D))+||h||_(L^infinity(Q))].       (BAH1.2)

The Holder norm is Euclidean; the right-side norms are essential norms.
All conclusions are uniform over the subclass, including arbitrarily many
radial shells and arbitrary measurable dependence on (t,x). The global
extension in BAH1.1 is a sufficient extra hypothesis, not an extension
theorem for arbitrary original kernels.

## BAH2. Proof architecture and primary source

The proof uses the sector estimate BSC1--3 and smooth outgoing estimate
BSC6 in `balanced_sector_and_cutoff_20261025c.md`, then follows the geometric
propagation and oscillation argument of Imbert--Silvestre,
*The weak Harnack inequality for the Boltzmann equation without cut-off*,
arXiv:1608.07571v3 (21 February 2019):

https://arxiv.org/pdf/1608.07571

This is a proof substitution, not a direct application of source Theorem 1.5:
the source's antisymmetric first-moment condition (1.7) can fail for this
subclass; see BSC5. The replacements below establish the analytic inputs
of the propagation/oscillation proof without (1.7). The particular source
results used after replacement are Proposition 2.2, the construction in
Section 7 restricted to even increments, Lemma 9.1 and its corollaries,
the purely geometric Section 10, and Section 11. The first De Giorgi lemma
is proved below from a direct localized truncation, rather than importing
source Section 6 with unmet assumptions.

Source provenance: PDF downloaded on 2026-10-25 directly from the URL above,
984857 bytes; first-page identifier v3, 21 February 2019, 63 PDF pages.
Local reading copy outside the research tree:
`../imbert_silvestre_1608.07571.pdf`, with `pdftotext -layout` text alongside.
The source explicitly explains on printed pages 5 and 35 that increment
evenness extends its Section 7 barrier method to all s in (0,1).

## BAH3. Global energy and integrability inputs

Write T=partial_t+v.grad_x and E(f,g)=-integral(Lf)g at fixed (t,x).
By BSC1--3,

    |E(f,g)|<=C ||f||_(dot H^s)||g||_(dot H^s),
    E(f,f)>=c ||f||_(dot H^s)^2.                             (BAH3.1)

The constants depend only on d,s,lambda,Lambda, uniformly in (t,x).
In particular L maps H^s to H^(-s), and the same is true after kinetic
translation or scaling. Pointwise positivity of the jump kernel gives the
usual convexity inequality

    L gamma(u)>=gamma'(u) Lu                                 (BAH3.2)

for smooth convex gamma, by its tangent-line inequality integrated against
K. Smooth approximations of the positive part preserve (BAH3.2) in the
weak form by BAH3.1 and local H^s convergence. This suffices for all level
truncations used below; it does not require estimating an adjoint generator.

If G>=0 is a compactly supported energy subsolution on [a,b]xR^(2d),

    (T-L)G<=H,        H in L2,

testing with G, applying BAH3.1, Young, and Gronwall gives

    sup_(a<=t<=b)||G(t)||_2^2
      +integral_a^b ||G(t)||_(L_x^2 H_v^s)^2 dt
       <=C_b-a[||G(a)||_2^2+||H||_2^2].                    (BAH3.3)

For such truncated classical functions the test follows either from convex
regularization or the usual time Steklov averages. The transport term
integrates to zero because of compact x support. The inhomogeneous L2
term in (BAH3.3) is supplied by Gronwall; balance already gives coercivity
without a negative zeroth-order term.

The constant-coefficient fractional Kolmogorov estimate, source Proposition
2.2, then gives a structural p>2 such that

    ||G||_(L^p([a,b]xR^(2d)))^2
       <=C_b-a[||G(a)||_2^2+||H||_2^2].                    (BAH3.4)

Indeed rewrite the subsolution using T+(-Delta_v)^s. Its upper right-hand
side is H+LG+(-Delta_v)^sG, whose L_(t,x)^2 H_v^(-s) norm is bounded by
BAH3.3 and the sector estimate. The positive fractional Kolmogorov kernel
compares G with the exact solution with this upper right side and the same
initial data. Apply Proposition 2.2 to that solution; since G>=0, its L^p
norm bounds G's. This invocation has no variable-kernel hypothesis.

## BAH4. A direct localized truncation supplies the first De Giorgi lemma

Let 0<=u<=1 be a bounded subsolution of (T-L)u<=0 in a product cylinder
[a,b]xOmega_xxOmega_v, with the same global velocity bound for x in
Omega_x. Choose phi(x,v) in C_c^2(Omega_xxOmega_v), 0<=phi<=1,
equal to 1 on a smaller product set, with a boundary gap delta. Set

    G=(u+phi-1)_+,

and extend G by zero outside the product cylinder in (x,v). The extension
has a collar on which it vanishes, since phi has compact support. On {G>0},
the tangent inequality and positivity give LG>=Lu+Lphi. On {G=0}, the
transport derivative of G is zero almost everywhere and LG>=0 in the
subsolution sense. Consequently, globally in x,v,

    (T-L)G<=(Tphi-Lphi)1_(G>0)
              <=C delta^(-2)1_(G>0).                        (BAH4.1)

The last bound uses increment evenness, the outgoing C2 estimate BSC6.1,
and the bounded velocity support of phi. On a fixed family of bounded
cylinders, cutoffs have C2 norm at most C delta^(-2). For smooth convex
approximations of the positive part, (BAH4.1) follows pointwise where their
derivative is nonzero. The approximations vanish for u+phi-1<=0, so they
retain compact support. Their local H^s convergence and BAH3.1 pass the
inequality to G. Exterior u values need only be bounded and measurable.

Since {G>0} is contained in {u>0} intersect supp phi and G(a)<=u(a),
BAH3.4 yields

    ||u||_(L^p(smaller cylinder))^2
       <=C[||u(a)||_(L2(Omega_xxOmega_v))^2
                         +delta^(-4)|{u>0} intersect cylinder|]. (BAH4.2)

No cutoff commutator or transpose moment enters this estimate. The same
argument proves the local H^s energy bound by BAH3.3.

Here are the iteration details to fix the quantitative implication. Let F
be a nonnegative supersolution with zero source in a larger cylinder, and
let nested cylinders Q_k decrease to a strictly interior cylinder. Choose
space/velocity gaps and time gaps comparable to 2^(-k), and levels
ell_k=1+2^(-k). Write

    A_k=integral_(Q_k) (ell_k-F)_+^2.

Select an initial time in the first half of Q_k's time gap so that the
initial L2 norm is <=C2^k A_k. Apply BAH4.2 to the bounded subsolution
(ell_(k+1)-F)_+/2, with cutoff gap comparable to 2^(-k). Chebyshev gives

    |{F<ell_(k+1)} intersect Q_k|<=C4^k A_k.

Thus the Lp norm squared on Q_(k+1) is <=C2^(Ck)A_k. Holder on its
positivity set gives the genuinely superlinear recurrence

    A_(k+1)<=C2^(Ck) A_k^(1+epsilon),
    epsilon=1-2/p>0.                                       (BAH4.3)

For structural A_0 sufficiently small this converges to zero: choose
A_0<=C0^(-1/epsilon)B^(-1/epsilon^2), if the recurrence is
A_(k+1)<=C0 B^k A_k^(1+epsilon), and verify inductively
A_k<=C0^(-1/epsilon)B^(-k/epsilon-1/epsilon^2).
It follows that F>=1 in the inner cylinder. This is precisely the
measure-to-pointwise input of source Lemma 6.6, for every sigma in (0,2).
The explicit positive epsilon above also avoids the reversed-sign typo
in the last displayed exponent of the source's printed page 35.

## BAH5. All-order barriers and comparison

For clarity, restrict the extremal kernel class in source Section 7 to
increment-even kernels obeying the same stable bounds. For bounded
C^(1,1) psi, symmetric second differences show that

    |Lpsi(v)|<=C Lambda ||psi||_(C_b^(1,1)).                 (BAH5.1)

The corresponding extremal operators are continuous on translates of such
a function. To see the required uniformity, split |w|<r and |w|>=r. The
first difference of operator values is <=C r^(2-sigma), uniformly in the
kernel, by the common C^(1,1) bound. On the second region, uniform continuity
of psi and its translates gives convergence, with the integrable tail
C r^(-sigma). Take r small first. This also proves convergence for uniformly
C^(1,1) functions converging uniformly on bounded sets with uniformly
controlled tails. It replaces every Lipschitz-integrability use of sigma<1
in the beginning of source Section 7.

Take a radial nonnegative C^(1,1) function psi supported in B_1, equal to
1 on B_(1/2), smooth on B_1, and vanishing quadratically at its boundary.
At |e|=1, psi(e)=0 and therefore every admissible kernel satisfies

    Lpsi(e)>=lambda integral_(B_(1/2)) |v'-e|^(-d-sigma)dv'
             >=c(d,sigma)lambda>0.                         (BAH5.2)

The uniform continuity just proved shows that the lower extremal operator
is bounded positively on a fixed inner collar of the boundary. This is the
only analytic lower-bound input needed in the source's Lemma 7.6; the
pointwise stable lower bound makes its directional argument unnecessary.

The printed proof of source Lemma 7.8 drops a factor t0 multiplying V in
its T2 estimate. Its printed choice A=5+1/sigma is insufficient when t0
is small. Here is an explicit correction, independently reconstructed in
`barrier_parameter_repair_20261025c.md` as well.

Fix geometric parameters r,R,tau,T>0. Choose t0 in (0,1], later made small
using only these parameters and d,s, and set

    B=5+1/sigma, A=B/t0,
    Phi_2(X,V)=psi(X)psi(Y), Y=V-A X.

Let M^- be the infimum over the even stable kernel class. It is positively
homogeneous and scales with order sigma. Define

    Phi_3(t,x,v)=[t0/(t+t0)]^p
       Phi_2([t0/(t+t0)]^(1+1/sigma)x,
             [t0/(t+t0)]^(1/sigma)v).

Direct differentiation shows (T-M^-_v)Phi_3<=0 is equivalent to

    -p Phi_2+T1+T2<=0,
    T1=psi(X){[A(1-B)X-(B+1/sigma)Y].grad psi(Y)
                                             -t0 M^-psi(Y)},
    T2=psi(Y)grad psi(X).[4X+t0Y].                         (BAH5.3)

Where both cutoffs are positive, |X|,|Y|<1. Where grad psi(X) is nonzero,
|X|>=1/2 and radial monotonicity gives

    grad psi(X).[4X+t0Y]
       <=psi'(|X|)(4|X|-t0)<=0.

It is zero where psi is constant, so T2<=0 everywhere. The vector multiplying
grad psi(Y) in T1 is bounded by C(sigma,t0). In a boundary collar BAH5.2
gives M^-psi(Y)>=theta0>0, while grad psi(Y) tends to zero at the boundary.
Choose a thinner collar so that the first term in braces is <=t0 theta0/2.
Hence T1<=0 there. In the remaining part of {psi(Y)>0}, psi(Y)>=delta0>0
and the bracket in T1 is bounded above by C(sigma,t0,Lambda,psi). Choose
p>=C/delta0. At psi(Y)=0 its gradient vanishes and M^-psi(Y)>=0; at
psi(X)=0 every term vanishes. Thus the inequality holds globally. Both
delta0 and p may depend on t0, which is structural; no independence of p
from t0 is asserted.

Set rho=min(r,1)/[2(A+1)] and

    Phi(t,x,v)=Phi_3(rho^(-sigma)t,rho^(-1-sigma)x,rho^(-1)v).

Its initial support is in B_(r^(1+sigma))xB_r. Put U=t+rho^sigma t0.
The exact physical cutoff arguments are

    X=(t0/U)^(1+1/sigma)x,
    V=(t0/U)^(1/sigma)v,
    Y=(t0/U)^(1/sigma)[v-Bx/U].                            (BAH5.4)

For t in [tau,T], |x|<=R^(1+sigma), |v|<=R,

    |X|<=t0^(1+1/sigma)tau^(-1-1/sigma)R^(1+sigma),
    |Y|<=t0^(1/sigma)tau^(-1/sigma)[R+B R^(1+sigma)/tau].

Choose t0 first so both right sides are <=1/2. This choice is independent
of rho and lambda,Lambda; rho is then selected as above. Both cutoffs equal
1 on the desired later ball, and

    Phi(t,x,v)>=[rho^sigma t0/(T+rho^sigma t0)]^p=:theta>0.

For all t<=T its support satisfies
|x|<[(T+rho^sigma t0)/t0]^(1+1/sigma),
|v|<(A+1)[(T+rho^sigma t0)/t0]^(1/sigma).
A finite R_1 depending only on the geometric parameters and d,s therefore
contains it in B_(R_1^(1+sigma))xB_(R_1). The function is nonnegative,
bounded by 1 and C^(1,1), and L Phi>=M^- Phi for every admissible kernel.
This proves the required barrier conclusion with all support and constant
dependencies accounted for, using only outgoing operators.

The maximum principle needed to compare this barrier with F follows from
positivity and BAH3.1: test the positive part of barrier minus F, which is
compactly supported because the barrier vanishes at the lateral boundary
and F>=0 outside. Its initial L2 norm is zero and its energy is nonnegative;
Gronwall gives zero thereafter. The convexity approximation is the same as
in BAH3--4. For the original classical functions the pointwise first-contact
principle gives the same conclusion.

## BAH6. Propagation, weak Harnack, and oscillation: checked dependencies

The analytic inputs just proved are closed under the transformations

    (t,x,v) -> (t0+r^sigma t,
                x0+r^(1+sigma)x+r^sigma t v0, v0+rv),

and multiplication/addition of constants in f. Under the transformation,
k becomes k evaluated at the transformed base point and rw; the same
ellipticity and evenness remain. Changing variables in BAH1.1 proves that
distributional balance remains exactly zero. The source rescales to r^sigma h.

The rest of the primary proof now applies with the following explicit
dependency map, checked against the complete downloaded PDF.

* Section 9, Lemma 9.1: use its barrier branch for all sigma. First BAH4
  raises an almost-everywhere lower bound to a pointwise lower bound on an
  earlier small cylinder; then BAH5 transports it to the later larger one.
  This gives structural M,delta and R_1 in the same geometric statement.
  Its corollaries 9.2--9.3 use only kinetic scaling, iteration, and this
  statement. Choose the barrier horizon as T_bar=2^sigma+1/2, delay tau=1/2,
  and target radius R=2 after shifting the initial lower-bound time by 1/2.
  The source's printed choice T_bar=3/2 need not cover its stated final time
  2^sigma; the arbitrary-horizon construction above removes this mismatch.
  Section 8 is not used.
* Section 10: the slanted-cylinder covering theorem is geometric and invokes
  no kernel property. It applies unchanged to the cylinders above.
* Section 11.1: combines the propagation statement and the covering theorem
  to bound the distribution of superlevel sets by a geometric sequence,
  yielding the weak Harnack inequality. The removal of bounded h is by an
  affine function of time, so it uses L1=0, true for every jump generator.
  No adjoint cancellation appears in that proof.
* Section 11.2, Lemma 11.1: the negative exterior part is removed at a cost
  controlled by the outgoing stable tail. A growth bound |v|^alpha0 with
  alpha0<sigma makes this cost finite and small as alpha0 tends to zero.
  Kinetic rescaling preserves our class. The weak Harnack inequality then
  gives the improvement of oscillation in Corollary 11.2.
* The final oscillation iteration uses this improvement and scale invariance,
  producing a structural kinetic Holder exponent beta>0. One may decrease
  beta to lie below sigma and 1. No new bilinear-form or cancellation estimate
  is invoked in this iteration.

For completeness, the superlevel iteration in Section 11.1 is numerical:
propagation and the covering theorem give geometric decay of the measure
of {F>M^j} on the earlier cylinder; summing its distribution function gives
an L^epsilon bound in terms of a later infimum. The oscillation step applies
this to either normalized f or its negative, whichever has a positive
superlevel set occupying at least half of the reference earlier cylinder.
Repeated shrinking gives osc(Q_r(z0))<=C r^beta. The polynomial exterior
envelope and alpha0<sigma ensure the tail stays controlled after each
normalization. This is why the global velocity bound in the target is the
appropriate exterior norm.

This audit does not assert that source conditions (1.6)--(1.7) hold. Their
uses in Section 4 are replaced by BSC sector and BAH4; the source's Section 5
extension is unnecessary because BAH1 assumes a global balanced extension.
The energy-to-integrability use of source Theorem 4.1 in its Lemma 6.1 is
replaced by BAH3. Source Lemmas 4.7, 4.9--4.11, Corollaries 5.3--5.5, and
Section 8 are consequently absent from this selected proof path.

## BAH7. Exact domain and norm match

Translate t to t-1 as in BSH4 of `balanced_subcritical_holder_20261025c.md`.
The equation and all exterior velocity values then match the unit-cylinder
setup of the source's oscillation argument. Work first on compact interior
cylinders of a fixed scale r with r<=1/8 and r^sigma<=1/16, and use uniform
estimates to compare points throughout
(-1/2,0)xB_(1/2)xB_(1/2); the distance to the original past/lateral boundary
is uniformly positive. Each top time is strictly less than 1 before the
translation, so its closure is compact in the classical domain. No global
energy membership at the original outer boundary is assumed. Classical
local velocity C2 regularity, increment
evenness, and bounded tails justify the weak formulation also when sigma>=1:
use symmetric second differences locally rather than absolute first
differences. Thus all truncated energy arguments above apply to the
target's classical domain.

On this bounded velocity region the kinetic cylinder estimate implies a
Euclidean Holder estimate with, for example, exponent alpha=beta/(1+sigma),
decreased below 1 if necessary. Indeed a Euclidean separation delta<=1 is
contained, after a kinetic translation, in a kinetic scale at most
C delta^(1/(1+sigma)); the transport correction is bounded by C delta.
The spatial, velocity, and time powers in the cylinder are respectively
1+sigma, 1, and sigma. Standard overlapping backward cylinders give the
two-point estimate, including pairs at equal time by taking a common later
top time arbitrarily close to that time. Pairs at a fixed larger distance
are bounded by twice the essential L-infinity norm.

All normalization is by ||f||_(L-infinity(D))+||h||_(L-infinity(Q)), multiplied
by the structural small-source constant of the oscillation step. Continuous
classical interior representatives equal their essential representatives;
null changes of exterior values do not affect the velocity integral. Hence
the estimate uses exactly the right-side essential norms, and proves BAH1.2.

## BAH8. Scope and genuine extension beyond the source's direct hypotheses

The finite balanced-shell examples of ARI2, with arbitrary measurable
amplitudes and phases in (t,x), satisfy BAH1.1 with uniform stable constants.
BSC5 shows that their antisymmetric first moments can grow without bound
at every sigma>=1. Thus the all-order conclusion is not justified by simply
citing source Theorem 1.5 with its printed hypotheses. The proof substitution
above is essential, and the constants do not depend on those first moments.

The source theorem for sigma<1 recorded in BSH remains a separate direct
application with stronger pointwise/PV balance hypotheses. BAH covers every
sigma and needs only distributional balance, but still adds that global
condition to the original target. For the unrestricted target, the signed
transpose-defect term prevents BAH3.1, and no replacement for it has been
proved here. Neither the actual-law positive-information obstruction nor
the posterior unsigned-defect obstruction refutes the original Holder
estimate. The general target remains unresolved.
