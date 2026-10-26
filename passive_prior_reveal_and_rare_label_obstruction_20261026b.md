# Revealing a mixture is not a passive-first-variation bound

Date: 26 October 2026. Author: `/root/assignment_coupling`.
Status: auxiliary written proofs, self-checked; independent review requested.
The exact target remains unresolved. These results concern proposed
extensions of BFR/UCE to arbitrary pre-priors, not the target estimate.

Inputs inspected: UCE at blob a356f8f9c32197264d407f4c106c30b1e9e71d20;
BFR `binary_passive_full_rectangle_bound_20261026b.md`;
FCE2 and FPV's copied-clock covariance scaling. No physical-time prior
comparison or new full-clock process is asserted.

## PRO1. Exact reveal defect and its derivative

Let A be any finite auxiliary partition of the hidden prestate, with fixed
weights w_a. At a fixed nondegenerate Gaussian observation, let p_a,q_a
be its conditional state/color densities and m_a=q_a/p_a. Let
`p=sum w_a p_a`, `q=sum w_a q_a`, `m=q/p`. Then

    sum_a w_a R(p_a,q_a)-R(p,q)
      = integral sum_a w_a p_a(m_a-m)^2 >=0.               (PRO1.1)

This is the exact convexity/conditional-variance identity. Now let every
component undergo its passive endpoint channel, preserving A and its
weight, and consider the infinitesimal Poisson mixture. Write T_a and T
for the conditional and unconditional first variations. Differentiating
(PRO1.1) gives

    T = sum_a w_a T_a - derivative_of_reveal_defect.       (PRO1.2)

The defect itself is nonnegative. Its derivative has no fixed sign.
Consequently convexity does NOT imply `T<=sum w_a T_a`, nor the
corresponding bound for positive parts or absolute values. Any binary
decomposition via revealing a component must retain this derivative.

## PRO2. Strict failure of the naive first-variation averaging direction

Use scalar pre-observation states Y=(-d,d), labels L=(0,1), weights
(1-pi,pi), and independent unit Gaussian observation noise. At label i,
add an independent centered Gaussian increment of variance b_i^2.
The SAME pre-posterior, used before and after the increment, is

    m_d(s)=logistic(ell+2ds),  ell=log(pi/(1-pi)).

Put `A=pi(1-pi)` and `psi_i(s)=2i m_d(s)-m_d(s)^2`. The passive
first variation is

    T(d)=sum_i w_i E[psi_i(Y_i+G+J_i)-psi_i(Y_i+G)].

As d decreases to zero, bounded logistic derivatives and finite Gaussian
third moments justify Taylor expansion through second order. In fact

    psi_i''(s)=8d^2[(i-pi)A(1-2pi)-A^2]+O(d^3(1+|s|))

in the needed Gaussian expectations. The centered increments remove the
linear term. Since their second moments are b_i^2,

    lim_(d->0) T(d)/d^2
      =4 A^2[(1-3pi)b_1^2-(2-3pi)b_0^2].                 (PRO2.1)

For pi=1/10, b_0=1 and b_1=4, this limit is 0.3078>0. Thus T(d)>0
for all sufficiently small positive d. On revealing the label (equivalently
the prestate atom), every conditional posterior is constant 0 or 1 and
every T_a is exactly zero. Equation (PRO1.2) then has a strictly negative
reveal-defect derivative. This disproves the naive domination direction.

This scalar channel is exactly the sufficient statistic of BFR's
equal-velocity Gaussian observation. If Sigma has nonzero spatial/velocity
cross covariance, its statistic is `s=o_y+mu o_v`, with scalar Gaussian
variance tau equal to the spatial Schur variance. After normalizing tau,
choose the original two linear velocity maps so their effective variances
have the stated ratio 1:16. The odd map derivatives are positive fixed
constants. Hence the example is within the admitted frozen actual-channel
class, not an unrelated arbitrary observation channel. It does not say
that the full physical entropy balance has this sign.

## PRO3. A Shannon- or variance-weighted ABSOLUTE binary bound is false

There is a separate obstruction to summing absolute binary estimates by
a variance or Shannon chain rule. It already occurs for IDENTICAL
additive maps `T_(q,i)(b)=b`, independent of the label and prestate.

For L>0 let `pi_L=1/(1+exp(L))`, and put mass 1-pi_L at (0,0) with
label 0 and mass pi_L at (D_L,0) with label 1. The copied-clock covariance
at h has spatial Schur variance

    tau=2a h^(2+1/alpha) B_1,

and regression coefficient `mu_h=h mu_1`, where B_1>0 is finite and
0<mu_1<1 almost surely. Choose STRUCTURAL constants B_*,mu_*>0 such
that the event

    E_*={B_1<=B_*, mu_1>=mu_*}

has probability p_*>0. This follows directly from those almost-sure
properties, with no positive moment assumption. On 1<=h<=2 and
a_0<=a<=a_1 set

    tau_*=2a_1 2^(2+1/alpha) B_*,
    Q=4tau_*/mu_*^2,    D_L=sqrt(2tau_* L).

The same event E_* is used only in the single-h scaled marginal law;
no simultaneous path scaling is asserted. On E_* one has tau<=tau_*
and mu_h>=mu_*. For Q<=q<=2Q the effective added scalar variance is
mu_h^2 q>=4tau_*.

The pre-posterior in the sufficient statistic s is

    m(s)=logistic[-L+D_L s/tau-D_L^2/(2tau)].

Its logit is at least one whenever

    s>=D_L+tau_*/D_L.

Indeed its exact logit-one threshold is
`D_L/2+tau(L+1)/D_L`, and tau<=tau_* together with
`D_L^2=2tau_*L` proves the displayed sufficient condition.

Under the common label 0, the post statistic is centered Gaussian with
variance tau+mu_h^2q>=4tau_*. On the displayed event, its squared
classification error is at least 1/4. The elementary Gaussian lower tail
bound, obtained by integrating its density from x to x+1/x, gives

    post MSE >= c L^(-1/2) exp(-L/4),                    (PRO3.1)

uniformly on E_*, the full h/q rectangle and the amplitude interval, for
all sufficiently large L. Constants are independent of L. The exponent
follows explicitly from

    (D_L+tau_*/D_L)^2/(8tau_*)=L/4+1/4+1/(16L).

The pre Bayes MSE is at most pi_L, by comparison with the constant-zero
predictor. Since labels are passive,

    T_pass = pre MSE - post MSE.                         (PRO3.2)

In this identical-additive case the sign is in fact ALWAYS nonpositive.
With O the pre-observation and J the independent effective added noise,
Bayes orthogonality gives the sharper identity

    T_pass=-E[(m(O+J)-m(O))^2]<=0.                       (PRO3.3)

To verify it, expand the two classification risks. The cross term is
`E[(L-m(O))(m(O+J)-m(O))]=0`, since after averaging independent J its
second factor is a function of O.

Integrating (PRO3.1--3) over the fixed rectangle
`1<=h<=2`, `Q<=q<=2Q`, the positive log-amplitude interval, and the
copied-clock law therefore gives

    E_copy integral_1^2 dh integral_Q^(2Q) nu(dq)
         integral_(a0)^(a1) |T_pass| da/a
       >= c L^(-1/2) exp(-L/4).                         (PRO3.4)

Outside E_* there is no positive cancellation, by (PRO3.3). This lower
bound also holds for the full absolute rectangle budget. In contrast,

    Var(L)<=pi_L,
    ShannonEntropy(L)<=C(1+L)pi_L.

The ratio of (PRO3.4) to either quantity tends to infinity. Thus neither
`C Var(L)` nor `C ShannonEntropy(L)` can bound the absolute BFR budget
uniformly over binary probabilities and separations. The kernel maps
are the same constant additive maps for the entire family. All variation
is in the prior and rare-label probability.

## PRO4. What remains viable

PRO3 does not disprove a uniform unweighted bound for bounded labels,
nor a positive-part or signed UPPER bound with an entropy budget: the
large current in that example is favorable and negative. It specifically
rules out paying its absolute value by the binary label entropy before
summing a decomposition. PRO2 separately shows why revealing components
does not supply a monotone upper bound even for the positive part.

A general-prior extension must therefore retain both the negative current
and the reveal-defect derivative, or find a different domination that
is not contradicted by these examples. No many-atom divergence of the
unweighted, sign-preserving estimate has been established here.

## PRO5. A count-free binary decomposition, with its exact remaining term

There is nevertheless a useful exact reduction that avoids a naive sum over
all unordered atom pairs. Let the original hidden state be H, physical state
Z=Z(H), and attached color F(H) in [0,1]. Add an independent uniform U and
set `L=1_{U<=F(H)}`. The endpoint channel must remain independent of U
conditional on H. Then the pre and passive endpoint colored densities for
L are EXACTLY those for F, since `E[L|H]=F(H)`. Hence R and T are unchanged.

Put pi=E L. The cases pi=0 or 1 are trivial. Otherwise let H0 and H1 be
independent samples from the conditional laws of H given L=0 and L=1.
Independently select I~Bernoulli(pi), and use the selected hidden state H_I
and label I. This reproduces the original joint law of (H,L), and also its
passive endpoint law if the selected component uses its original map.

Conditioning on the ordered pair A=(H0,H1) gives a TWO-ATOM phase prior
with labels 0 and 1, with the SAME mixing probability pi for every A.
The law of A has total mass one. Thus a two-phase-atom theorem with
constant C(pi), uniform over the two states and maps, implies

    integral_scales E_A |T_A| <= C(pi).                    (PRO5.1)

There is no factor equal to the number of atoms, and no need to sum
binary Shannon entropies to obtain this conditional estimate.

However, the unconditional current still satisfies EXACTLY

    T = E_A T_A - D'_A,                                  (PRO5.2)

where D'_A is the derivative of the revealed-pair variance defect in
(PRO1.1) under the infinitesimal mixture of the current endpoint channel.
The nonnegativity or boundedness of the defect itself does not bound the
negative part of this derivative after scale integration. PRO2 rules out
simply deleting a reveal-defect derivative in general; it is not itself
a counterexample specialized to this particular ordered-pair construction.
PRO6 below supplies such a specialized counterexample.

The derivative in (PRO5.2) is with respect to the current channel's mixture
parameter. It is not automatically a derivative in the copied horizon h.
For a changing physical prior, reconstructing a fresh ordered pair at every
physical time also gives no physical-time telescope. Evolving one fixed
pair of populations would require its own exact observation/revelation
balance, and its conditional distributions cease to be two point atoms.
Thus (PRO5.1--2) isolates a concrete remaining mixture obligation without
assuming it away. It is a reduction, not a general-prior estimate.

## PRO6. Three atoms defeat even the ordered-pair positive-part domination

Take a fixed balanced binary label, `P(L=0)=P(L=1)=1/2`, with scalar
spatial conditional laws

    Y|L=0 = 0,
    Y|L=1 = -d or d, each with probability 1/2.

Use independent unit Gaussian observation noise. At label i add a centered
Gaussian jump of variance b_i^2, choosing `b_0=1`, `b_1=2`. This is an
ordinary three-atom pre-prior with deterministic labels at distinct states
for every d>0.

The two class-conditional observation densities have ratio

    p_1(s)/p_0(s)=exp(-d^2/2) cosh(ds).

Thus the GLOBAL pre-posterior satisfies

    m_d(s)=1/2 +(d^2/8)(s^2-1)+O(d^4).

The expansion holds in every pre/post Gaussian expectation used here,
with an O(d^4) remainder: Taylor remainders are bounded by a polynomial
in |s| times exp(C|s|) for |d|<=1, and all relevant Gaussian variances
are bounded by 5 and means by 1. Put delta=m_d-1/2. Then

    psi_i=2i m_d-m_d^2=i-1/4 +(2i-1)delta-delta^2.

Centered jumps preserve the first moment and increase the second moment
by b_i^2. Averaging the two classes gives the exact leading coefficient

    T_global(d)=(b_1^2-b_0^2)d^2/16+O(d^4)
               =3d^2/16+O(d^4)>0.                      (PRO6.1)

Now apply PRO5's SPECIFIC ordered-pair decomposition. Its pair A is
either (0,d) or (0,-d), with equal probabilities. Conditioned on either
pair the label weights remain 1/2. After translation and, for the second
pair, reflection, this is PRO2's binary model with half-separation d/2.
Formula (PRO2.1) therefore gives

    T_pair(d)=-(b_1^2+b_0^2)d^2/32+O(d^4)
             =-5d^2/32+O(d^4)<0                         (PRO6.2)

for BOTH pairs. Consequently, for small d>0,

    (T_global)^+ > 0 = E_A (T_pair)^+,
    D'_A=E_A T_pair-T_global=-11d^2/32+O(d^4)<0.          (PRO6.3)

This rules out the special ordered-pair upper domination, not just an
arbitrary revealing partition. The negative derivative is the load-bearing
missing term; the equal probability pi=1/2 removes any rare-label issue.

The example embeds in the actual copied-clock geometry. For a fixed
phase covariance, let tau be its spatial Schur variance and mu its
spatial-on-velocity regression coefficient. With equal initial velocities,
the posterior depends only on `s=o_y+mu o_v`. Original linear velocity
maps `T_0(b)=b`, `T_1(b)=2b` give effective jump variances
`b_i^2=mu^2 q c_i^2`, where c_0=1,c_1=2. The preceding coefficients become

    T_global/d^2 -> 3 mu^2 q/(16 tau^2),
    E_A T_pair/d^2 -> -5 mu^2 q/(32 tau^2).               (PRO6.4)

For any fixed positive compact h/q/amplitude rectangle, these limits may
also be averaged over the full copied-clock law. To justify the limit,
the softmax posterior of spatial atoms in [-d,d] has
`|m_s'|<=C d/tau` and `|m_s''|<=C d^2/tau^2`.
Hence `sup|psi_i''|<=C d^2/tau^2`, and centered Taylor gives the dominating
bound `|T|/d^2<=C mu^2 q/tau^2` for global and pair priors alike.
Its copied-clock expectation is finite by the negative spatial-Schur
moments on positive h rectangles. The limiting coefficient is strictly
positive because mu>0 almost surely. Thus both opposite signs persist
after actual copied-clock averaging, not only for a synthetic fixed
Gaussian covariance.

For each d, the coefficient can be an ordinary smooth function c(y) in
[1,2] with c(0)=1 and c(+-d)=2; the attached label can likewise be smooth
and bounded with the stated three values. No multivalued kernel at one
state or extra kernel regularity premise is needed. This remains a frozen
prior/current diagnostic and proves no failure of the physical PDE estimate
or of a general-prior scale bound that retains the reveal derivative.
