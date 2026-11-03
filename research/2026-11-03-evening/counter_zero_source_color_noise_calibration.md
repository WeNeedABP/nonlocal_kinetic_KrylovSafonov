# Exact zero-source colors do not control velocity mismatch

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete scoped calibration; independent audit requested.
Abbreviation: ZCN.

MCR7's elementary spatial-color calibration had an explicit nonzero
source. Here one actual smooth common field and one bounded classical
solution have h=0. Their two almost pure colors have martingale energy
of order T^(1+sigma), while every coadapted coupling has original
finite-band velocity mismatch of order T. The small time T tends to
the initial boundary; the spatial cores stay a fixed distance apart.
This is not a sharp ancient-profile construction or a target counterexample.

## ZCN1. One smooth common field and an exact classical solution

Fix d>=1, 0<sigma<2 and 0<lambda<Lambda. Choose two disjoint spatial
cores B(x_i,2R) strictly inside B_1, with R>0 fixed. Let b and F be
globally smooth functions with bounded derivatives of every order,
0<=b,F<=1, such that both vanish on the first core and equal one
on the second. Fix a>0 and 0<epsilon<a/2, and define

    K_epsilon(x,w)=lambda |w|^(-d-sigma)
       +(Lambda-lambda)b(x)1_(epsilon<|w|<a)|w|^(-d-sigma).  (ZCN1)

This is one actual state-field coefficient, globally increment-even
and between the exact fixed stable bounds lambda,Lambda. Its
variable part is a finite mark band. Let P_t be the Markov semigroup
with generator

    A=L_(K_epsilon)-v.grad_x,

and put

    f(t,x,v)=P_t F(x).                                (ZCN2)

Then 0<=f<=1 and f is a bounded classical solution of the original
equation with h=0, on the whole phase space for 0<t<=1.

One may construct and verify (ZCN2) directly, without an arbitrary
Borel martingale-problem existence theorem. Run the additive lambda
stable velocity baseline and the deterministic motion X'=-V. Add
finite proposals from (Lambda-lambda)1_(epsilon<|w|<a)nu(dw),
accepting with probability b(X_pre). This constructs the actual
Markov law with (ZCN1). Its finite-band perturbation Q_b is bounded
on each bounded-derivative C^m class. The additive kinetic semigroup
maps that class to itself on bounded time intervals; its derivative
formulas only introduce bounded powers of time. The chronological
Duhamel series in Q_b converges, with every fixed phase derivative,
because its n-th term has the simplex factor t^n/n!.

This proves smoothness in phase. Time differentiation is local in v:
the stable generator is bounded by the velocity Hessian plus the
bounded tail, and the transport term is locally bounded. Differentiating
the Duhamel formula on a fixed compact set gives partial_t f=A f.
No global uniform-in-v strong continuity of the transport semigroup
is being assumed. Bounds for individual derivatives may depend on
epsilon, which is harmless. The probability estimates below do not.

## ZCN2. Actual original-profile fidelity and energy

Start the two original laws from (x_i,0) at physical time T, and
run them backward through the profile by setting

    C_i(s)=f(T-s,X_i(s),V_i(s)), 0<=s<=T.

Here X_i'=-V_i and the full row remains (ZCN1). Each C_i is an
actual bounded martingale in any coadapted joint realization with
those marginal rows. In particular no counterfactual reference
profile is used. The original maximal estimate gives

    P(sup_(s<=T)|V_i(s)|>R/T)<=C Lambda T^(1+sigma)R^(-sigma).

If the displayed event does not occur, X_i stays in its constant
F core. Consequently the sum of the initial wrong-color values is

    epsilon_T:=f(T,x_0,0)+1-f(T,x_1,0)
                         <=C Lambda T^(1+sigma)R^(-sigma). (ZCN3)

The label gap is at least 1-epsilon_T. For the full original
carre-du-champ Gamma_(K_epsilon), bounded martingale isometry yields

    sum_i E integral_0^T Gamma_(K_epsilon)
              f(T-s,X_i(s),V_i(s)) ds <=epsilon_T.       (ZCN4)

Indeed Var(C_i(T))<=E C_i(T) for the first color and at most
E[1-C_i(T)] for the second. Localization and boundedness justify
the identity with all original small marks retained. The path has
no continuous martingale velocity part, and the smooth profile adds
no continuous martingale part. There is no clipping-variation source.

## ZCN3. A lower mismatch bound for EVERY coadapted coupling

Let tau be the first exit of either position from its smaller core
B(x_i,R). The same maximal estimate and a union bound give

    E(T wedge tau)>=T[1-C Lambda T^(1+sigma)R^(-sigma)].  (ZCN5)

Let M_i be the compensated velocity martingale containing exactly
its original marks epsilon<|w|<a, stopped at tau. In the first
core its row on that band is lambda nu, and in the second it is
Lambda nu. For any unit vector e, put

    I_(epsilon,a)=|S^(d-1)|/[d(2-sigma)]
                              (a^(2-sigma)-epsilon^(2-sigma)).

The two predictable scalar quadratic-variation rates are respectively
lambda I_(epsilon,a) and Lambda I_(epsilon,a). The predictable
covariance matrix of any joint coupling is nonnegative. Thus its
cross rate is at most sqrt(lambda Lambda)I_(epsilon,a), regardless
of which marks are coupled or of any dependence on the full history.
It follows that

    E <e.(M_1-M_0)>_(T wedge tau)
       >=(sqrt(Lambda)-sqrt(lambda))^2 I_(epsilon,a) E(T wedge tau)
       >=c_(d,sigma)(sqrt(Lambda)-sqrt(lambda))^2 a^(2-sigma)T
                                                               (ZCN6)

for all sufficiently small T, uniformly for epsilon<a/2. The
actual common and unmatched jumps are retained. This conclusion
does not assume the difference row is even. It uses only the two
original even marginal band rows and positivity of joint covariance.

Comparing (ZCN4) with (ZCN6), their ratio is at least a positive
fixed constant times T^(-sigma). Therefore no structural linear
bound of this geometric mismatch by the actual original-profile
color energy can hold, even for an exact h=0 classical solution
and two initial colors whose gap tends to one.

## ZCN4. What this calibration does not provide

The core separation and the band radius a are fixed while T tends
to zero. The observation times approach the initial boundary.
After kinetic rescaling by velocity radius T^(1/sigma), the anchor
separation is of order T^(-(1+sigma)/sigma), which diverges.
The fixed band also becomes a large band in those units. If one
instead imposes cores at the corresponding natural kinetic distance,
the bound in (ZCN3) is no longer small merely from this calculation.

Thus this is not the normalized ancient sharp family used in WCR,
does not supply its missing slow-encounter probability, and does not
refute the interior Holder estimate. Its exact conclusion is narrower:
local near-binary fidelity and even zero-source original martingale
energy do not, by themselves, control the geometric noise disagreement.
A successful use of actual receiving energy must add the global
normalized profile geometry or a different paid relation.
