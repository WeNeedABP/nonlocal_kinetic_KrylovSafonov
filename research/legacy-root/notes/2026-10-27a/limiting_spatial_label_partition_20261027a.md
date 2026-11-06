# A sharp failure family retains an exact spatial label in an actual-law limit

Date: 2026-10-27. Author: `/root/actual_evolution`.
Status: complete auxiliary candidate; independent reconstruction requested.
The exact target remains unresolved. The new conclusion is an actual limiting
kinetic law with a nontrivial conserved initial label visible in its current
POSITION at almost every physical observation time. Excluding such a measurable
moving partition remains a separate mathematical obligation.

Inputs read in full:

- MRP, `sharp_profile_relaxed_martingale_realization_20261027a.md`,
  `24bf43568433987c8b6f000bae1ca60d227d8b25`, and its separate reconstruction.
- TCR, `sharp_profile_testing_channel_removal_20261027a.md`,
  `ccecb74f87b8266b7c765b329549250ba84bb4ab`; the author's separate reconstruction
  is `sharp_testing_channel_independent_audit_20261027a.md`.
- NBM, `near_binary_uniform_microscopic_copy_budget_20261027a.md`,
  `fb6d9edbeccc4dc30efbe578a274903e74ef5add`, for the sharp near-binary
  classification mechanism. The spatial variant needed here is proved below.
- DSC, `direct_same_time_contact_overlap_reduction_20261027a.md`, for the
  common initial receiving fibres of a sharp target-failure profile.

The author discussed the globally positive finite channel with `/root/fresh_noise`,
who independently confirmed that TCR's marking proof extends to it. No claimed
independent discovery of the NBM classification or MRP relaxed-control argument
is intended.

## LSP1. General actual-family theorem

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda and a finite T>0. Put p=1+sigma.
Let alpha_n decrease to zero. For each n let P_n carry a conservative kinetic
semimartingale Z^n=(X^n,V^n), with X'=V (or X'=-V after reflection), zero
symmetric-truncation velocity drift, no continuous velocity martingale, and
a predictable even jump density K^n_t(w) satisfying

    lambda |w|^(-d-sigma)<=K^n_t(w)<=Lambda |w|^(-d-sigma).

Retain one fixed initial binary label I_n in its filtration, with
P_n(I_n=i)>=p_*>0 for i=0,1. Assume one deterministic continuous field
b_n(t,x,v) in [0,1] satisfies

    |b_n(t,z)-b_n(t,z')|
        <=exp(C_1 alpha_n) [|v-v'|+|x-x'|^(1/p)]^alpha_n,          (LSP1.1)

and, along the actual law,

    db_n(t,Z^n_t)=dN^n_t+dB^n_t,
    E|b_n(0,Z^n_0)-I_n|+E TV(B^n)<=C_0 alpha_n,
    sup_(t<=T) E|b_n(t,Z^n_t)-I_n|<=C_0 alpha_n.                 (LSP1.2)

Here N^n is a square-integrable martingale and B^n is continuous predictable
finite variation. These are exactly the relevant TCR/MRP hypotheses; the
full color bracket is O(alpha_n) by TCR1.4. Assume also, for one fixed
0<beta<min(1,sigma),

    sup_n E|Z^n_0|^beta<infinity.                               (LSP1.3)

There exist one fixed finite even testing channel J, residual probability
laws Q_n with the SAME initial tagged laws, and a subsequential tagged path
limit (I,X,V) under Q, with the following properties.

1. The limit is an actual conservative kinetic semimartingale, with the same
   transport convention and a predictable even jump density between
   (lambda/2)|w|^(-d-sigma) and Lambda|w|^(-d-sigma). It has zero symmetric
   drift and no continuous velocity martingale.
2. There is a Borel function chi:[0,T] x R^d -> {0,1} such that

       I=chi(t,X_t) for dt tensor Q-almost every (t,omega).       (LSP1.4)

   Both values of I have probability at least p_*. Consequently the two
   tagged spatial occupation measures are mutually singular, with positive
   masses T Q(I=i).
3. For independent standard Gaussian G in R^d, let

       R_n(r)= (1/T) integral_0^T
                  E_Qn Var(I_n | t, X^n_t+rG) dt,

   where this notation means the Bayes risk with the physical time observed
   exactly, as formalized in LSP4. For

       theta=beta/(d+sigma+beta)>0,

   one has the quantitative intermediate-scale trace bound

       R_n(exp(-s))<=C s^(-theta),
       s>=S_0,  alpha_n s<=p.                                (LSP1.5)

   The same bound holds in the limit for every s>=S_0.
4. Conditional state averaging gives one Borel even stable-comparable
   coefficient bar K(t,x,v,w) for which BOTH tagged phase marginals solve
   the same forward equation. This last assertion is about their one-time
   weak equations. It does not assert Markov uniqueness or a common Markov
   realization of the two conditional path laws.

All constants may depend on the fixed moment bound, T, C_0,C_1 and the
structural parameters, but not on n. No phase density or initial spatial
density is assumed.

## LSP2. One globally positive finite channel works at every velocity cutoff

Choose once 0<a<=lambda/2 and set

    J(w)=a(1+|w|)^(-d-sigma),       q=integral J(w)dw<infinity.   (LSP2.1)

It is even, positive everywhere, and at most (lambda/2)|w|^(-d-sigma).
TCR was written for an annular J; the following verifies the needed finite-J
extension. Mark every jump with an independent uniform variable and select it
when that variable is at most J(w)/K^n_t(w). This is well defined by marking
the countable jumps. The selected count has compensator q dt and has only
finitely many selected jumps on [0,T] almost surely. Equivalently, construct
the marks first on increasing annuli and use their consistent union; its
expected count is qT.

Exactly as in TCR,

    dQ_n/dP_n=exp(qT)1_{no selected jump on [0,T]}                 (LSP2.2)

is a bounded mean-one likelihood. It preserves the initial tagged law,
and under Q_n the jump compensator is K^n-J. Removing J changes the drift
under truncation at |w|<=1 by zero: the truncated first moment of the even
J vanishes. A full first moment at infinity is not required. The live color
change is integrable because b_n is bounded and integral J<infinity.

The nonnegative discounted deficit identity therefore survives without an
annular restriction:

    E_Qn integral_0^T integral J(w)
       |b_n(t,X^n_t,V^n_t+w)-I_n| dw dt <= C alpha_n.             (LSP2.3)

For clarity, it is obtained by applying the exact binary identity
`|b-I|=I+(1-2I)b` to the Q drift
`q b-integral J b_receiver`, multiplying by exp(-qt), and retaining the
nonnegative terminal deficit. Its right side is bounded by the initial
deficit plus exp(qT)E_Pn TV(B^n). Removing the discount costs another fixed
factor exp(qT). No square-root conversion of jump energy is used.

The stable upper intensity and (LSP1.3), or directly the standard split at
unit jumps, give

    sup_n E_Qn sup_(t<=T) |V^n_t|^beta<=C,
    sup_n E_Qn sup_(t<=T) |X^n_t|^beta<=C.                       (LSP2.4)

The bounded likelihood preserves these bounds. The same argument pays the
residual live source and bracket as in TCR, although only the receiver
payment and moments are needed for the spatial classifier below.

Define ONE common absolute-velocity receiver mean using the unit ball:

    m_n(t,x)=|B_1|^(-1) integral_(B_1) b_n(t,x,a) da.             (LSP2.5)

For every R>=1, |v|<=R and a in B_1,
`J(a-v)>=a(2+R)^(-d-sigma)`, where a on the right is the fixed constant
in (LSP2.1). Consequently (LSP2.3) implies

    E_Qn integral_0^T 1_{|V^n_t|<=R}
                  |m_n(t,X^n_t)-I_n|dt
                 <=C(1+R)^(d+sigma) alpha_n.                  (LSP2.6)

For a binary I, absolute averaging here is exact:
`|average b-I|=average |b-I|`. In addition,

    |m_n(t,x)-m_n(t,y)|
                 <=exp(C_1 alpha_n)|x-y|^(alpha_n/p).          (LSP2.7)

The single channel J and the single mean m_n work for EVERY R. There is
no change of residual law when the cutoff is increased.

## LSP3. Spatial classification and the logarithmic trace rate

Take an independent observation time U uniform on [0,T], retaining that
time in the observation. At each t define the closed spatial level sets

    A_0(t)={x:m_n(t,x)<=epsilon},
    A_1(t)={x:m_n(t,x)>=1-epsilon},       0<epsilon<=1/8.

Their separation, if both are nonempty, is at least

    r_epsilon=[(1-2epsilon)exp(-C_1 alpha_n)]^(p/alpha_n)
       >=exp(-p C_1-4p epsilon/alpha_n).                        (LSP3.1)

Classify (t,y) by the nearer level set, with fixed ties and the natural
constant rule if a set is empty. This is a Borel estimator. For example,
distance to each set is a Borel function of (t,y), by the closed graph
and exhaustion of x by compact balls. If

    |m_n(t,X^n_t)-I_n|<=epsilon,
    |rG|<r_epsilon/3,

the classifier of (t,X^n_t+rG) is correct. A failure of the first condition
on |V|<=R is paid by (LSP2.6); its failure on the complement is paid by
(LSP2.4). Conditional-mean optimality therefore gives

    R_n(r)<=C {(1+R)^(d+sigma) alpha_n/epsilon+R^(-beta)}
                      +P(|rG|>=r_epsilon/3).                  (LSP3.2)

Here R_n is the risk for I itself, not for m_n or b_n. The Gaussian is
only a static observation used for information compactness. No physical
evolution identity is differentiated in its scale, so there is no omitted
artificial-Gaussian entropy charge of the kind isolated in AGC.

Put r=exp(-s), epsilon=alpha_n s/(16p). For 1<=s<=p/alpha_n the threshold
is at most 1/16. Markov's inequality using the Gaussian first absolute
moment and (LSP3.1) gives a noise error at most C exp(-3s/4). Hence

    R_n(exp(-s))<=C{(1+R)^(d+sigma)/s+R^(-beta)+exp(-3s/4)}.    (LSP3.3)

Choose R=s^(1/(d+sigma+beta)). This proves (LSP1.5), after adjusting the
fixed lower bound S_0. The tail of the ACTUAL velocities has been paid,
and the finite-channel law has not changed in this optimization.

## LSP4. Tagged path compactness makes every positive-noise risk continuous

The moment bounds give compact containment. At bounded stopping times,
the even stable upper intensity gives

    Q_n(|V_(tau+delta)^n-V_tau^n|>r)<=C delta r^(-sigma),

by splitting jumps at r/2, estimating the larger-jump rate, and applying
the small-jump square-martingale estimate. Aldous tightness follows.
Retain the label and the relaxed control measure on the compact weak-star
set of even multipliers in [lambda/2,Lambda], exactly as in MRP4.

A subsequence converges in the tagged path/control space. MRP4's smooth-test
martingale passage applies unchanged: the generator is jointly continuous
in the phase point and weak-star control, the control measures have atomless
time marginal, and the small-jump second moments below r are at most
C r^(2-sigma). The limit has the claimed predictable jump characteristics
and no additional Brownian velocity covariance. Its position is continuous
and is the integral of the limiting velocity. The initial tagged law and
its positive label masses are retained.

Let gamma_r be the Gaussian density of rG. For i=0,1 set

    p_(n,i)(t,y)=E_Qn[1_{I_n=i} gamma_r(y-X^n_t)],
    p_i(t,y)=E_Q[1_{I=i} gamma_r(y-X_t)].

At every fixed t, tagged state convergence holds because the position
limit is continuous. Therefore p_(n,i)(t,y)->p_i(t,y) for every t,y.
Their total masses over [0,T] x R^d also converge, so Scheffe's lemma
gives L1 convergence on this space. One can equivalently use a joint
Skorokhod representation, uniform convergence of the continuous position
coordinates, and L1 continuity of translations of gamma_r.

For binary labels the exact risk is

    R_n(r)=(1/T) integral_0^T integral
           p_(n,0)(t,y)p_(n,1)(t,y)
                     /[p_(n,0)(t,y)+p_(n,1)(t,y)] dy dt.        (LSP4.1)

The map H(a,b)=ab/(a+b), with H(0,0)=0, is Lipschitz in the sum norm on
the nonnegative quadrant: each partial derivative lies in [0,1]. Thus

    R_n(r)->R(r) for every fixed r>0.                           (LSP4.2)

This is where path compactness is used. Weak convergence of arbitrary
spacetime occupations alone would not justify smoothing only x while
revealing t exactly; unregulated temporal oscillations could remain.

For each fixed s the range alpha_n s<=p eventually holds. Passing to the
limit in (LSP1.5) therefore gives

    R(exp(-s))<=C s^(-theta) for all s>=S_0.                    (LSP4.3)

## LSP5. The zero-noise trace is a binary function of current position

Under the limit law let U be independent uniform time. Define

    R(0)=E Var(I | U,X_U).

Adding independent Gaussian observation noise is a Markov channel, so
R(0)<=R(r). Conversely choose bounded continuous functions of (t,x) dense
in L2 of the law of (U,X_U), approximate its conditional mean E[I|U,X_U],
and use each such function as an estimator from (U,X_U+rG). Dominated
convergence as r decreases to zero shows

    lim_(r->0) R(r)=R(0).                                      (LSP5.1)

Together with (LSP4.3), this gives R(0)=0. The conditional mean is therefore
binary almost everywhere. Choosing a Borel version and assigning arbitrary
binary values on its null exceptional set gives chi with (LSP1.4).

If nu_i is the unnormalized tagged spatial occupation,

    nu_i(E)=E_Q[1_{I=i} integral_0^T 1_E(t,X_t)dt],

then nu_0 is carried by {chi=0} and nu_1 by {chi=1}; each has mass
T Q(I=i)>=T p_*. In particular nu_0 and nu_1 are exactly mutually singular.
The same statement holds for the conditional spatial marginals for almost
every fixed t by Fubini. No assertion at every exceptional time or pathwise
simultaneously for all times is needed or made.

## LSP6. One common forward coefficient is recovered after label visibility

Let rho_t be the limiting phase law and rho_(i,t) its unnormalized tagged
part. Equation (LSP1.4) implies

    rho_(i,t)(dx,dv)=1_{chi(t,x)=i} rho_t(dx,dv)
                                          for almost every t. (LSP6.1)

Average the predictable multiplier of the limiting jump intensity
conditionally on (t,Z_t), using the finite reference measure
`(1 wedge |w|^2)|w|^(-d-sigma)dw` to construct a joint Borel
Radon--Nikodym density. Symmetrize in w and extend on null base sections
by any fixed admissible multiplier. This yields a Borel even bar K with
the original residual bounds.

Because I is already determined by (t,X_t) on the occupation measure,
inserting 1_{I=i} into the compensator does NOT change this conditional
average on the support of rho_(i,t). For every smooth compact phase test
phi, multiplication of its actual martingale identity by 1_{I=i} gives

    d/dt integral phi d rho_(i,t)
       =integral [v.grad_x phi+L_(bar K)phi] d rho_(i,t),         (LSP6.2)

with the reflected transport sign when that convention is used. Both
tagged marginals thus satisfy the SAME weak forward equation, with their
respective initial laws. This is a genuine strengthening over conditional
state averaging before label visibility, when the two hidden branches
could have different averaged controls.

It is still not a construction of a shared Markov transition semigroup.
The actual controls may retain history; the displayed conclusion concerns
one-time equations and actual tagged predictable laws. No uniqueness or
Markovian projection theorem is imported.

## LSP7. Application to the sharp research reduction and its exact limit

DSC3 supplies the two common receiving-fibre initial laws at the raw
sharp anchors, with endpoint discrepancies O(alpha), compact initial
data, and spatial separation c_*<=|x_*|<=1. Apply MRP to their equally
weighted initial mixture, retain I, and clip the resulting exact sharp
field. MRP gives (LSP1.1)--(LSP1.3), including its continuous BV source.
The finite-J construction above then applies. After taking a subsequence
of the compact anchor positions, the limiting initial label is nontrivial
and starts from the two corresponding distinct positions with the same
full-dimensional receiving-velocity law.

Thus failure of the original fixed-parameter Holder target implies the
existence of an ACTUAL predictable kinetic law of the uniformly elliptic
residual class carrying such a measurable conserved spatial label. This
statement does not replace CSO's sharper classical same-Markov-kernel
finite-alpha formulation. It supplies a new compact limiting obstruction,
with the information-retention step paid explicitly.

The missing theorem can now be phrased qualitatively: exclude this type
of nontrivial measurable moving spatial partition for the limiting actual
law (or for the more restrictive family produced above). Topological full
support, coarse weak overlap, and branchwise small color energy do not
by themselves exclude it. Two mutually singular measures can both have
full support. Treating chi as differentiable, applying an unproved strong
Feller theorem, or promoting (LSP6.2) to uniqueness would be circular.

The macroscopic mixed reveal current remains the analytic form of this
same unresolved information barrier. No complete resolution is claimed.
