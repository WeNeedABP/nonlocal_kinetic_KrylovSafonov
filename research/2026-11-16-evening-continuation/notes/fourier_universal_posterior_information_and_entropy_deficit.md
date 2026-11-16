# A universal posterior label and a strict smoothed-entropy deficit

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Identifier: UPI26, version 2 (provenance correction only).
Status: independently reconstructed existing FHB auxiliary theorem, with
a minimum-weight presentation and sharpened pair estimates. The v1 proof
has independent NO_GAP_FOUND audit. It does not prove an occupation
density or the target.

PROVENANCE CORRECTION: the main strict entropy-deficit theorem and the
whole-source square-root posterior mechanism were already established
in FHB, research/2026-11-04-window/regularization_full_latent_entropy_deficit.md,
blob d8ca15327aefd82c61e24dd55f8010a4d5d8e2a0, with audit
7d81efd69e931aa71e4e11e5af39d04ba1f07938. That source was recovered
after this independent derivation. This note must not be reported as a
new all-contrast theorem. Its more explicit minimum-weight and weak-log
accounting, exact physical pair inequality, and separately stated later
consequences are refinements; see the reconciliation at the end.

The arbitrary physical-mark diagonal can be bounded by ONE Hilbert label:
the square root of the complete smoothing posterior. Unlike a bounded
linear coefficient factorization, this universal label has an information
cost equal to kernel entropy production minus output entropy production.
The exact cost is logarithmically divergent. Retaining the favorable
output term yields a strict entropy deficit, rather than a density theorem.

## 1. Precise actual-law statement

Let d>=1, 0<sigma<2 and 0<lambda<=Lambda. Use the complete normalized
isotropic stable measure nu_sigma with symbol |eta|^sigma. Passing from
the target's raw stable measure changes only these structural constants.

Let Z_t=(X_t,V_t), 0<=t<=T, be an EXISTING conservative kinetic
semimartingale with X'=V, no continuous velocity martingale, zero
symmetric-truncation drift, and actual predictable jump multiplier

    q(t,Z_(t-),w),  lambda<=q<=Lambda,  q(t,z,-w)=q(t,z,w).

The multiplier is Borel and otherwise arbitrary in every variable.
Assume the initial probability law has finite moment of one fixed
0<beta<min(1,sigma). No first velocity moment is assumed. Constants
below may depend on T,beta and this initial moment. In particular the
result is uniform for starts in a fixed compact phase set.

Let mu_t=Law(Z_t). The smoother P_h is the two-oblique convolution from
Section 2; its slopes are chosen structurally in the proof and then
kept fixed. Put rho_h(t)=P_h mu_t, and

    Q=d(1+2/sigma),   E(rho)=int rho log rho.

There are theta in [0,1) and finite C, depending only on the stated
parameters, such that for 0<h<=1,

    int_0^T E(rho_h(t))dt <=theta T Q log(1/h)+C,             (UPI1)
    int_0^T int rho_h log_+rho_h dt
                         <=theta T Q log(1/h)+C.            (UPI2)

When Lambda=lambda the construction permits theta=0. At any finite
contrast theta is strictly below one, but may approach one as the
contrast grows. The constant C may depend on the initial moment;
theta depends only on d,sigma,lambda,Lambda.

The comparison scale is explicit: the same smoother applied to a point
mass has entropy E(K_1)+Q log(1/h). Thus UPI1 saves a strict fraction
of the maximal logarithmic concentration allowed by the kernel.
It is NOT a uniform entropy bound as h tends to zero. In particular
it implies neither phase absolute continuity nor a positive spatial
density, and is not a resolution of the classical target.

The theorem applies to every given actual law with these characteristics.
It does not construct or assert uniqueness of an arbitrary Borel
infinite-activity martingale problem. It applies, in particular, uniformly
to the explicit finite-perturbation cutoff laws.

## 2. Smoothing kernel, physical commutator, and kernel entropy

Choose 0<b_1<1/2, b_2=1, and

    c_1=c_2=lambda/4, a_i=c_i b_i,
    D_i(h)w=(-b_i h w,w), D_0w=(0,w).

Define P_h by the probability convolution multiplier

    exp[-Q_h(xi,eta)],
    Q_h=sum_(i=1)^2 a_i int_0^h |eta-b_i r xi|^sigma dr.     (UPI3)

Its density is K_h and

    partial_h P_h=M_h P_h,
    M_h=sum_i a_i L_(D_i(h)).                              (UPI4)

The nonautonomous convolution flow has exact kinetic scaling

    K_h(x,v)=h^(-Q)
       K_1(x/h^(1+1/sigma),v/h^(1/sigma)).                  (UPI5)

It is strictly positive. For example the stable-subordination
construction makes it a mixture of centered nondegenerate Gaussian
densities: positive clock masses on two separated direction intervals
give a positive definite covariance almost surely.

The inspected FRA6 kernel argument proves, uniformly on any fixed
h_0<=h<=1, smooth bounded derivatives and weighted L1 bounds through
every fixed derivative order, with weights |z|^gamma for gamma<sigma.
It also gives ||K_h||_infinity<=C h^(-Q) and a uniformly bounded
beta moment for h<=1. Thus E(K_1) is finite: its positive part uses
the bounded density and its negative part uses relative entropy
against a fixed probability exp(-<z>^gamma), gamma<beta.

For a density r define the symmetric logarithmic dissipation

    D_i(r)=(1/2)int dz int nu_sigma(dw)
       (r(z+D_iw)-r(z))(log r(z+D_iw)-log r(z)),
    H_i(r)=(1/2)int dz int nu_sigma(dw)
       |sqrt(r(z+D_iw))-sqrt(r(z))|^2.

Write D_h(r)=sum_i a_i D_i(r). The convolution entropy identity is

    -partial_h E(P_h nu)=D_h(P_h nu)                      (UPI6)

for every probability nu with the stated moment, first at positive
h and then integrated on compact h intervals. In particular UPI5 gives

    D_h(K_h)=Q/h.                                         (UPI7)

These identities use the same nonautonomous convolution generator
as UPI4; they do not require P_(h+k)=P_hP_k. Their log-chain
legitimacy is detailed in Section 7.

Freeze physical time t and define the actual smoothed coefficient

    A_h(t,z,w)= P_h(q(t,.,w)mu_t)(z)/rho_h(t,z).             (UPI8)

It remains between lambda and Lambda, and is even in w.
The full physical forward equation and the explicit Fourier commutator
give, distributionally and at each fixed positive h,

    T rho_h=L^*_(A_h-lambda/2)rho_h
                        +(lambda/4)(L_D1+L_D2)rho_h,
    T=partial_t+v.grad_x.                                 (UPI9)

This is FRA3.4 WITHOUT a factorization premise. That premise was not
used to derive its equation: for each fixed physical w, convolution
commutes with translation by (0,w). Bounded q and the centered
second-difference bounds on K_h justify integration over all w.
The commutator is obtained from

    xi.partial_eta Q_h
       =sum_i (a_i/b_i)(|eta|^sigma-|eta-b_i h xi|^sigma).

The first effective row in UPI9 is at least lambda/2. No original
coefficient derivative, or derivative of its physical-mark dependence,
is taken.

## 3. One universal Hilbert label controls every physical coefficient

At fixed t,h let

    pi_z(dy)=K_h(z-y)mu_t(dy)/rho_h(t,z).

This is an ordinary probability posterior of the original phase y.
On H=L2(mu_t), put

    U_z(y)=sqrt(K_h(z-y)/rho_h(t,z)),   ||U_z||_H=1.         (UPI10)

The Hilbert space is separable because mu_t is a Borel probability on
Euclidean space. Joint measurability of the displayed kernel gives a
strongly measurable H-valued map. The Hilbert space is held fixed
while comparing z at this physical slice; no derivative in t of U
or mu_t is taken.

For ANY bounded measurable mark label q_w(y) in [lambda,Lambda],

    |int q_w d pi_z' -int q_w d pi_z|^2
       <=(Lambda-lambda)^2 ||U_z'-U_z||_H^2.               (UPI11)

To prove this, subtract the midpoint (lambda+Lambda)/2, whose
expectation difference is zero, and factor U'^2-U^2.
Cauchy--Schwarz gives the unsquared bound
((Lambda-lambda)/2)||U'-U||||U'+U||, with the last norm at most two.

Crucially U does not depend on the physical mark w. Therefore UPI11
can be used at z'=z+D_0w and then integrated against that SAME w.
This is a genuine removal of the diagonal evaluation problem at the
level of coefficient increments. It does not give a bounded linear-flow
potential for U, which is the separate cost computed next.

## 4. Exact joint information dissipation

Use j_y(z)=K_h(z-y), rho(z)=int j_y(z)mu_t(dy).
For a fixed direction D and a physical increment, use primes for
translation by Dw. Then

    int mu_t(dy) (j_y'-j_y)(log j_y'-log j_y)
       -(rho'-rho)(log rho'-log rho)
      =rho' KL(pi_z' || pi_z)+rho KL(pi_z || pi_z').        (UPI12)

This is an exact identity. Substitute
j_y=rho d pi_z/d mu_t, j_y'=rho' d pi_z'/d mu_t.
The terms containing log(rho'/rho) sum to the subtracted marginal
term; the remaining two terms are the displayed relative entropies.

Let

    I_D=(1/2)int dz int nu_sigma(dw)
       [rho' KL(pi_z'||pi_z)+rho KL(pi_z||pi_z')],
    M_D=(1/2)int dz int nu_sigma(dw)
            min(rho,rho')||U_z'-U_z||_H^2.

Then translation invariance and UPI12 give

    I_D=D_D(K_h)-D_D(rho)>=0,
    M_D<=I_D.                                            (UPI13)

In fact M_D<=I_D/2 follows with the conventions here, but the weaker
bound is sufficient. To see it, use
KL(P||Q)>=int |sqrt(dP)-sqrt(dQ)|^2 and
rho+rho'>=2min(rho,rho'). This comparison has the minimum density
weight that MWE/PEA require. It is not the false FEP outgoing-weight
energy assertion.

Summing with the auxiliary weights and using UPI7 gives

    M_h:=sum_i a_i M_Di
       <= I_h:=sum_i a_i I_Di
       =Q/h-D_h(rho).                                   (UPI14)

This is the full cost of the universal posterior label. Its right side
is nonnegative, but is not bounded by a fixed label-variance potential.
The kernel term Q/h must remain in every subsequent integration.

## 5. Physical entropy and the small-first-leg comparison

Put R=Lambda-lambda. The elementary physical pair inequality is

    (log rho'-log rho)(a' rho'-a rho)
       >=(ell/2)(rho'-rho)(log rho'-log rho)
               -C ell^(-1) min(rho,rho')|a'-a|^2,         (UPI15)

for a,a'>=ell. Orient rho'>=rho and use Young plus
rho^2 log(rho'/rho)/(rho'-rho)<=rho.
Thus no density-ratio bound is used.

Testing UPI9 with 1+log rho, applying UPI15 with ell=lambda/2,
and then UPI11 gives

    partial_t E(rho)+(lambda/4)D_0(rho)
                   +(lambda/4)[D_1(rho)+D_2(rho)]
                           <= C R^2/lambda M_0.          (UPI16)

Define eps=b_1/(1-b_1), A=1+eps. The exact identity
D_0=A D_1-eps D_2 takes the small leg first.
The minimum-weight three-point calculation in PEA4, reproduced in
MWE3, applies to the single bounded label U with norm one. It gives

    M_0<=C[A^sigma M_1+eps^sigma M_2
                                    +eps^sigma H_2(rho)]. (UPI17)

For clarity its three-point estimate splits into the cases
rho(intermediate)>=rho(sender)/2 and its complement. The latter
case is paid by the square-root density difference on the FIRST
leg. Homogeneity gives eps^sigma on that density error. No tail
or zero-density exception is omitted.

Choose eps>0 small enough, in terms of d,sigma,R/lambda, that the
last term of UPI17 after multiplication by C R^2/lambda is at most
(lambda/8)D_2; here D_2>=4H_2. Fix this slope from now on.
If R=0 choose any one fixed slope.

Since a_1=lambda b_1/4 and a_2=lambda/4, the remaining oblique
dissipation dominates c_0 D_h with c_0=1/2. There is a finite
K=K(d,sigma,lambda,Lambda)>=0, with K=0 when R=0, such that

    partial_t E(rho)+c_0 D_h(rho)<=K M_h.                   (UPI18)

One can take a constant multiple of
(R^2/lambda)max(A^sigma/a_1,eps^sigma/a_2).
Its exact numerical optimization is not needed; it is fixed,
finite and independent of h,t,mu,coefficient complexity and cutoffs.

Substitute the exact information payment UPI14:

    partial_t E(rho)+(c_0+K)D_h(rho)<=K Q/h.                (UPI19)

The favorable K D_h term is retained. Dropping it would erase the
strict deficit in the final logarithmic coefficient.

## 6. Physical and auxiliary faces, and the strict coefficient

Let F(h)=int_0^T E(rho_h(t))dt. Integrate UPI19 in physical time:

    (c_0+K)int_0^T D_h(rho_h(t))dt
       <=K TQ/h+E(rho_h(0))-E(rho_h(T)).                   (UPI20)

Every physical-time face is retained here. The initial convolution
density bound gives

    E(rho_h(0))<=C+Q log(1/h).

The stable upper jump bound and evenness give a uniform beta moment
of the actual path supremum, using the large/small-mark maximal
inequality without a full first moment. Position follows by
X'=V. The auxiliary convolution also has bounded beta moment.
Relative entropy against a fixed probability
g(z)=c exp(-<z>^(beta/2)) therefore yields

    E(rho_h(t))>=-C,
    int (rho_h log rho_h)_- <=C, 0<=t<=T, 0<h<=1.          (UPI21)

The bound on the negative part follows, for example, by splitting
rho_h at g and using |rho log rho|<=rho|log g|+g/e on rho<g,
and rho|log rho|<=rho|log g| on g<=rho<=1 after adjusting a
bounded normalization constant.

Consequently the positive part of the physical entropy-edge difference
in UPI20 is bounded by C+Q log(1/h), which is integrable over 0<h<1.
Integrate UPI20 from h to 1, and use UPI6 at EACH fixed physical time:

    (c_0+K)[F(h)-F(1)]
       <=K TQ log(1/h)
                 +int_h^1 [E(rho_u(0))-E(rho_u(T))]du.     (UPI22)

The last integral is uniformly bounded above. Also F(1)<=CT.
Set theta=K/(c_0+K)<1. This proves UPI1. Adding the uniformly
bounded negative-entropy part proves UPI2.

The log term is not cancelled by the finite physical faces. It is
the accumulated joint posterior information cost, and survives
for K>0. The strict coefficient theta, rather than a uniform
entropy bound, is the exact supported conclusion.

## 7. Weak laws, logarithms and approximation order

The preceding calculations can first be made with compactly truncated
jump integrals and smooth positive densities. Here is a way to retain
all limiting interfaces for the stated actual weak laws.

At every fixed h_0<=h<=1, the FRA kernel estimates imply weighted L1
bounds on the flowed physical derivative and all auxiliary derivatives.
For the arbitrary row q, this uses directly
|q|<=Lambda inside the integral of the centered kernel second difference;
there is no sum over physical mark labels. The combined transport
commutator is the exact integrable convolution kernel supplied by UPI9,
so it does not require an unweighted first velocity moment.
In Galilean coordinates the transport derivative becomes an ordinary
L1 time derivative with the available fractional weight.

For a strictly positive lower bound suitable for the logarithm, add an
independent auxiliary label copy of the finite measure
delta g(y)dy, where g=c exp(-<y>^gamma), 0<gamma<beta, and let that
copy have constant physical coefficient lambda. Its smoothed density is
delta P_h g. Thus

    rho_h^delta=P_h(mu_t+delta g dy)

still has an EXACT posterior representation on a disjoint union of
the original and auxiliary label spaces, and its norm-one posterior
square root obeys UPI11--14. The joint kernel dissipation is now
(1+delta)Q/h. There is no unsupported assertion that an arbitrary
background g itself solves the auxiliary equation.

For h in a fixed positive interval, P_h g>=c_(h_0)g. Indeed restrict
the convolution to one fixed bounded noise ball of uniformly positive
mass; slow variation of <y>^gamma for gamma<1 bounds g(z-u)/g(z)
from below there. Hence
rho_h^delta>=delta c_(h_0)g. Its upper bound follows from the kernel
supremum.

The added static physical measure has an explicit forward-equation
error delta(Tg-L_lambda g), before convolution. After smoothing this
is delta P_h(Tg-L_lambda g). Its L1 norm with weight 1+|z|^gamma is
bounded on the fixed h interval: gamma<sigma pays the stable tail,
and g and its classical derivatives have all polynomial moments.
Its logarithmic entropy contribution is therefore
O_(h_0)(delta[1+|log delta|]).
The effective coefficients of the enlarged posterior stay within
[lambda,Lambda], and all positive dissipation terms are retained.

Truncated logarithms and phase cutoffs now have ordinary integrated
chain rules. Use kinetic cutoffs |v|~N, |x|~N^(1+sigma), whose
transport derivative is O(N^(-sigma)), and the weighted kernel
bounds to pass to the full phase space. Remove the small background
delta at fixed h_0; positive terms pass by Fatou or their exact
nonnegative information identities, and entropy faces pass by the
fixed-h density bound and spare moment. Then remove jump truncations
and take h_0 down to zero only after UPI22 has been established.
This is the same order as the inspected FRA6 argument, with the
background chosen to preserve the full posterior representation.

For the kernel-only entropy identity UPI7 the same convolution
chain applies without the physical time equation. UPI5 gives its
finite entropy derivative -Q/h. Each weighted component dissipation
is nonnegative, so its equality with Q/h also proves finiteness on
positive h intervals. UPI12 may alternatively be established first
for truncated positive integrals and then passed by the log-sum
identity; no difference of two undefined infinite quantities is
used at positive h.

This establishes the theorem for the stated existing conservative
laws. Its initial moment assumption is used on the physical final
face and low-density tails; it is not silently omitted.

## 8. A sharper physical pair information inequality

There is a separate exact comparison before directional conversion.
Let j_y,j_y'>0 have masses rho,rho', with posteriors pi,pi'.
For any common label q_y in [lambda,Lambda], define
A=E_pi q and A'=E_pi' q. Then

    (rho'A'-rho A)log(rho'/rho)
       >=lambda(rho'-rho)log(rho'/rho)
           -(Lambda-lambda)
              [rho' KL(pi'||pi)+rho KL(pi||pi')].          (UPI23)

To prove it, orient rho'>=rho and put L=log(rho'/rho)>=0.
Write q=lambda+R u, 0<=u<=1. If
m=int(j_y-j_y')_+dmu, the residual term is at least -R Lm.
Let E={j_y'<j_y}, p=pi(E), p'=pi'(E), r=rho'/rho.
Then m=rho(p-rp'), and p'<p/r unless m=0.
Data processing for the partition {E,E^c} gives

    rho' KL(pi'||pi)+rho KL(pi||pi')
      >=rho{(rp'-p)log(p'/p)
              +[r(1-p')-(1-p)]log[(1-p')/(1-p)]}
      >=rho(p-rp')log r=Lm.

The second summand is nonnegative because p'<=p and
r(1-p')-(1-p)>=r-1>=0; the first is at least the displayed value.
Endpoint posterior probabilities follow by limits, with infinite
relative entropy interpreted positively. This proves UPI23.
Root independently checked an equivalent tangent-line proof using
phi(t)=(t-1)log t.

UPI23 uses the full baseline reserve more sharply than the quadratic
R^2/lambda estimate. But its information energy is in the PHYSICAL
endpoint direction. UPI19 presently uses the valid minimum-weight
Hellinger small-leg comparison instead. A suitable full relative-entropy
directional transfer with useful constants is not asserted here.
That is one concrete potential improvement to the strict coefficient.

## 9. Scope, projected implications and next action

UPI1 is an all-contrast auxiliary estimate under actual-law existence,
with a moment restriction explicitly retained. It does not import the
Fourier representation or a finite factorization budget.

A nonzero logarithmic entropy coefficient is compatible with singular
measures. One must not invoke uniform integrability or the FRA7 density
passage, which requires a bound independent of h. The new argument
exposes exactly why the universal posterior label cannot simply be
substituted for a bounded linear label potential.

Likewise the phase deficit does not automatically yield spatial density.
In physical-time smoothing, the phase atom coefficient is
Q=d(1+2/sigma), whereas a spatial atom with a regular velocity profile
has the smaller coefficient d(1+1/sigma). At high contrast theta Q
can exceed this latter number. Any projected conclusion must be
proved separately and cannot discard the conditional velocity term.

The next actions are:
(1) check whether the sharper physical information inequality UPI23
admits an oblique transfer avoiding the quadratic-contrast loss;
(2) use the actual kinetic equation to improve the projected entropy
bill beyond the phase-only deficit; or
(3) identify additional native structure paying part of the joint
kernel information Q/h.

## Exact inspected sources

- research/legacy-root/notes/2026-10-27a/
  finite_rank_nonlocal_adjoint_entropy_20261027a.md,
  FRA2--6, Git blob 2f510031b18ab0f23d485fe1b806a6c45185c454. Its physical
  commutator and fixed-positive-h kernel/weak-law arguments are used;
  its factorized entropy closure is not invoked for arbitrary rows.
- research/2026-10-29-window/root_factorized_power_occupation.md,
  blob 6b070a27abe74cc07f319026ce1036ddfd7f0b54, PEA4.
- research/2026-11-16-evening-continuation/notes/
  root_minimum_weight_endpoint_energy_and_averaged_kinetic_directions.md,
  MWE v1, blob 271d9e2bb042681c14a3653a41fe9ecb3958551c.
- research/2026-11-16-continuation/notes/
  fractional_endpoint_posterior_energy_and_kinetic_tail_obstruction.md,
  blob 56770ab6352df8429c2868113c60a2321cec7b04, for the distinct
  outgoing-weight obstruction.

The posterior embedding, exact information cost, sharper pair inequality
and strict logarithmic coefficient are derived here. Their role is
auxiliary; the exact classical target remains unresolved.


## 10. Historical reconciliation after recovering FHB

FHB was read in full after UPI v1 was frozen. Its FHB4--5 already
construct the same norm-one posterior in L2 of the entire actual
probability space, so FHB even permits a predictable history-dependent
row. FHB7 is the exact same physical commutator, FHB9 is the Hilbert
small-first-leg comparison with its small density payment, FHB12--15
are the same kernel-minus-output information identity, and FHB17 is
the same strict integrated Shannon coefficient. Its complete frozen
audit was also read.

UPI uses the smaller minimum-density-weight posterior energy. FHB
uses the outgoing/symmetric-sum weight and keeps an explicit
eps^sigma H_2 density error. FEP's failure of a bare endpoint-to-kinetic
posterior-energy comparison does not contradict that paid density
error. Thus no gap in FHB is inferred merely from the different weight.

UPI23 is a sharpened direct physical pair inequality, and UQC supplies
a separate square-root coefficient refinement and quantized-information
consequence. Their provenance is not the novelty of the underlying
full-source posterior mechanism. The later characteristic refinement,
when proved, must be compared separately with FHB's stated time-average
scope.

The similarly named ULC,
research/2026-10-30-second-window/geometry_universal_label_and_fixed_cost_approximation.md
(3c7608d74fe4519acbce8d435d434019845a9ae0), constructs one common
DETERMINISTIC SPATIAL BIT across fixed-cost law limits. It does not
construct this Hilbert posterior. EDR,
research/2026-11-02-evening/entropy_entrance_dimension_and_required_dissipation.md,
concerns dimension of an ENTRANCE-AGE measure, not physical spatial or
phase information dimension. Those results are not interchangeable.

NFI,
research/2026-11-05-native-overlap/notes/krylov_actual_projected_gain_entropy_interface.md
(929e24ea5cae006c57b09ac67152d2c556bfd95d), Section 4 had already
recorded FHB's exact Q/h information cost and warned that a projected
entropy ceiling cannot replace it. UPI retains that warning.
