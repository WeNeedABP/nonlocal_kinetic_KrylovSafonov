# An evolving reference and uniform small-power tensor calibration

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **EPT28**, version 2.
Status: proposed auxiliary reference/source/tensor theorem; independent
audit requested. The complete common-flow and target problems remain open.

This extends RPS28 by evolving its added reference under its exact
nominal physical row. It removes the static-reference compensator and
keeps the constants explicit as p decreases to zero. A number of copies
of order 1/p then preserves a positive coarse face, a native fine face,
and bounded source factors. This does not produce a matching current
or pay a high-dimensional covariance boundary.

## 1. Fixed reference and its exact physical evolution

Work in free phase y=(x-tv,v) in R^n, n=2d, on 0<=t<=H. Put
L_t=(-t Id,Id)^T and nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2.
The underlying actual law has the full increment-even row in its
declared interval [lambda,Lambda]. The symbols refer to the actual
row used in the calculation, including CPB's changed structural bounds
when that law is used.

Fix the smooth probability

    rho_0(y)=c_m(1+|y|^2)^(-m),       m>n/2+1.          (EPT1)

The extra moment is used only for the Gaussian coarse-face logarithm.
Let S_t be an independent isotropic symmetric stable velocity process
with generator lambda int J_w nu(dw), where
J_w f=[f(.+w)+f(.-w)-2f]/2. Define

    Y_t=int_0^t L_r dS_r,
    rho_t=rho_0*Law(Y_t).                              (EPT2)

This is a specified auxiliary reference density, not a replacement
of the original physical law. It satisfies exactly

    partial_t rho_t
        =lambda int J_(L_t,w) rho_t nu(dw).            (EPT3)

The equality holds in L1 and distributionally. Indeed all first and
second derivatives of rho_0 are in L1, and convolving them with the
probability Law(Y_t) preserves their L1 bounds. The paired translation
bound is C min(|L_t w|^2,1), whose full stable integral is finite.
The time-dependent convolution process gives the weak equation, and
the displayed uniform L1 generator bound justifies the integrated
equation.

For every covariance 0<C<=C_max, define

    R_(t,C)=rho_t*g_(2C).

There is a structural c>0 such that

    R_(t,C)(y)>=c rho_0(y),    0<=t<=H, 0<C<=C_max.    (EPT4)

Here and below C_max is a fixed matrix upper bound. To prove EPT4,
the family Y_t is uniformly tight. One elementary verification uses
Y_t=(-t S_t+int_0^t S_r dr,S_t) and the stable maximal tail bound.
That bound follows by suppressing marks larger than R/2, whose
probability is O(H R^(-sigma)), and applying the L2 martingale maximal
inequality to the remaining centered jumps, whose variance is
O(H R^(2-sigma)). The deterministic linear factors are bounded on
the strip. The independent Gaussians of covariance 2C are uniformly
tight by their second moments. Thus one fixed ball contains their
sum with probability at least one half. On that ball the Student
translation ratio has a fixed positive lower bound, exactly as in
RPS4. No minimum covariance eigenvalue occurs.

The physical reference changes with t, while the weight used below
is fixed in free phase. These are different roles.

## 2. Positive arrays with no compensating physical source

Let mu_0(t),mu_1(t) be the original colored measures, or the LLS live
colored measures, with mu_0+mu_1=mu and mass(mu)<=1. Use the same
Gaussian observation for all arrays and write

    P_i=mu_i*g_(2C),      P=P_0+P_1,
    T=P+R_(t,C),
    P_i^epsilon=P_i+epsilon T,       0<epsilon<=1.     (EPT5)

At the prior level this is
mu_i+epsilon(mu+rho_t dy). For each physical mark use the exact
numerator

    N_(i,w)^epsilon
       =S_C(q_w mu_i)
          +epsilon[S_C(q_w mu)+lambda R_(t,C)].        (EPT6)

Therefore lambda P_i^epsilon<=N_(i,w)^epsilon
<=Lambda P_i^epsilon. The reference label is lambda on its own
component, and every original history and physical receiver remains
in the original components.

By EPT3, the reference now solves exactly the physical equation
assigned to that label. There is consequently NO reference
compensating source. This is the deliberate difference from the
static reference in RPS9. The additional epsilon mu has the
uncolored physical equation and no live-color source, since its
two opposite live sources cancel.

If C varies, its actual observation derivative acts on every array,
including R_(t,C). EPT3 removes only the physical reference defect;
it does not remove Gaussian covariance, auxiliary-time or boundary
currents. In physical coordinates the fixed free-coordinate weight
has its exact transport cancellation.

## 3. Uniform first variations as p tends to zero

Fix a structural p_0<1 and allow any 0<p<=p_0. Let a=p/2 and set

    w_p=rho_0^(1-p),
    E_(p,epsilon)=int w_p(P_0^epsilon P_1^epsilon)^a.

By EPT4,

    epsilon T<=P_i^epsilon<=(1+epsilon)T,
    w_p T^(p-1)<=(rho_0/(c rho_0))^(1-p)<=C.          (EPT7)

The constant is uniform over 0<p<=p_0. Retaining the leading a gives

    g_i=a w_p(P_i^epsilon)^(a-1)
                         (P_(1-i)^epsilon)^a,
    ||g_i||_infinity<=C p epsilon^(a-1)
                            <=C p/epsilon.           (EPT8)

The uniformity in p and the explicit p factor are essential here.
The same estimate applies to g_1-g_0. Gaussian back-projection has
increment at most

    C p epsilon^(a-1) min(1,kappa_t|w|),
    kappa_t=||(2C_t)^(-1/2)L_t||.                     (EPT9)

Consequently the exact LLS/NFI live-source payment is

    C p epsilon^(a-1) Psi_sigma(Delta,K),
    K=int kappa_t^sigma dt,                          (EPT10)

under NFI's native hypotheses and Delta K<=1. The three definitions
of Psi_sigma are those in RPS13. With only LLS one instead uses
Delta+sqrt(Delta K). There is no added epsilon^a reference term.

For a fixed same-prior observed-generator partition with L1 residual
C e_part K, the corresponding source is

    C p epsilon^(a-1) e_part K.                      (EPT11)

The reference's constant row is represented exactly by that partition.
The observed original law remains unchanged. These statements pair
specified signed sources; they do not estimate a physical derivative
of a rough row label.

At each fixed positive Gaussian floor, the separate full stable mark
currents remain absolutely finite, by the RPS7 argument. Constants in
this analytic-legality assertion may depend on p and the floor; the
uniform bounds EPT10--11 are the separately stated source estimates.

## 4. A direct padded Brier bound avoids constants exponential in copies

Let

    B=int P_0P_1/(P_0+P_1),
    B_epsilon=int P_0^epsilon P_1^epsilon
                                  /(P_0^epsilon+P_1^epsilon),
    M_epsilon=int(P_0^epsilon+P_1^epsilon).

The function xy/(x+y), extended continuously at (0,0), is nondecreasing
in each variable and has both first partial derivatives between zero
and one. Hence the exact positive augmentation gives

    B<=B_epsilon<=B+2epsilon mass(T)<=B+4epsilon,
    M_epsilon<=1+4epsilon.                           (EPT12)

Generalized Holder, with powers a,a,1-p, gives

    E_(p,epsilon)
       <=[B_epsilon M_epsilon]^a
       <=[(B+4epsilon)(1+4epsilon)]^(p/2).            (EPT13)

For the first inequality, factor its integrand as
[Brier density]^a [total density]^a rho_0^(1-p).
This argument is uniform in p. It does not first estimate the
difference E_epsilon-E_0 and then raise a two-term estimate to k.

For k separately parameterized copies based on the same one-copy
prior, put

    F=product_(ell=1)^k E_(p,epsilon)(C_ell),
    q=kp/2.

If each original Brier risk is at most B_max, then

    F<=[(B_max+4epsilon)(1+4epsilon)]^q.              (EPT14)

In particular if 1<=q<=Q, then

    F<=C_Q(B_max+epsilon).                           (EPT15)

For any fixed 0<q_0<=q<=Q, EPT14 also gives a vanishing endpoint
whenever B_max+epsilon tends to zero; the linear form EPT15 specifically
requires q>=1. For live labels, the same-prior endpoint discrepancy
B_F<=B_I+Delta replaces B_max by B_(I,max)+Delta.

All copies and potentials are unnormalized. If one describes them as
two product-color arrays, their masses are the actual product masses.
No evolving conditional color probability is divided out. The formula
is pointwise at the actual prior before its original outer source or
physical-time weights are applied.

## 5. Uniform positive coarse faces with k of order 1/p

Assume for this section that each original color has mass at least
m_*>0 in a fixed compact phase set and that the coarse covariance
satisfies c_* Id<=C<=C_* Id. These are explicit coarse assumptions;
they do not follow from an arbitrary subprobability prior.

The Gaussian kernel then gives

    P_i(y)>=c exp[-C(1+|y|^2)], i=0,1,                (EPT16)

with constants depending only on those coarse parameters. The
uniform Gaussian Linfinity upper bound and the finite second moment of
rho_0 make the logarithm below integrable. Jensen's inequality gives

    E_(p,epsilon)>=E_(p,0)
       =int rho_0 exp[(p/2)log(P_0P_1/rho_0^2)]
       >=exp[(p/2)int rho_0 log(P_0P_1/rho_0^2)]
       >=exp(-C p).                                 (EPT17)

The same proof works whenever the displayed logarithmic integral has
a common lower bound; compact color mass is a convenient sufficient
condition. Thus if every copy has that declared coarse face,

    F_coarse>=exp(-C kp)>=exp(-2C Q)                 (EPT18)

whenever kp/2<=Q. The coarse constant does not decay exponentially
in k at fixed kp. This is the reason a decreasing p is not by itself
an obstruction to tensorizing the fine face.

## 6. Product source and weight costs remain uniform at fixed kp

For arbitrary covariance arrays, generalized Holder also gives
E_(p,epsilon)<=C^p with an absolute C when epsilon<=1 and mass(mu)<=1.
For example each padded color mass is at most three, giving C=3.
Consequently every product of k-1 other factors is at most C^(kp),
uniformly bounded when kp<=2Q.

Apply the ordinary product rule to its UNNORMALIZED factors. The sum
of k live-source or partition-source pairings is bounded by

    C_Q kp epsilon^(a-1)
                  [Psi_sigma(Delta,K_max)+e_part K_max]
       <=C_Q epsilon^(-1)
                  [Psi_sigma(Delta,K_max)+e_part K_max].   (EPT19)

Here each coordinate has the declared bounds Delta and K_max; for
unequal bounds the corresponding sum is retained instead. The
constant includes Q. It has no hidden C^k or bare k factor. Every
source remains in its own coordinate, multiplied by the actual other
overlaps.

Similarly WFD's paired fixed-weight error per coordinate is at most
C p E times a structural full stable clock on the fixed physical
strip. For w_p=rho_0^(1-p), its logarithmic Hessian lower bound is
uniform over 0<p<=p_0. Summing the block weight errors therefore
costs at most C_Q F, since kp is bounded. This statement does not
insert a nonconstant weight into an unweighted identity: it uses the
already proved WFD paired weight term separately in each block.

For a concrete calibration, let Delta=O(alpha), K_max<=C Z,
Z=alpha^(-b), 0<b<1, and gamma=1/max(1,sigma).
Choose epsilon=alpha^r with

    0<r<gamma(1-b).                                   (EPT20)

Then the native part of EPT19 tends to zero, with the critical
logarithm retained at sigma=1, uniformly even if p tends to zero
and k grows with kp in a fixed interval.

If OGQ cells give e_part=O(Z^(-u)) up to a fixed logarithm, choose

    b(u-1)>r.                                        (EPT21)

Then its source part tends to zero as well. Such fixed exponents can
be chosen simultaneously. The number of cells can still grow as a
power of Z. These estimates do NOT pay an unspecified later rank
prefactor; any such prefactor must be put back into EPT19--21.

The preceding source and face statements allow, for example,
p=N^(-A) and k chosen so that kp/2 lies in [1,Q], provided p is
below p_0 and WFD's structural threshold. Their validity does not
establish an actual finite-rank common-flow theorem with that p.

## 7. What the small-power calibration does not repair

The coefficient potential of one mark obeys

    p lambda E<=L_w<=p Lambda E.

The factor p also appears in every exact entropy derivative. Thus
one must not compare an O(p) potential to a derivative after
silently dividing by p in only one side of a current identity.

In particular this note retains INDEPENDENT auxiliary coordinates.
For a scalar common parameter eta, suppose a proven one-copy estimate
has the form

    2 E_t>=L_eta+c E_eta.

On a diagonal of k identical copies, the derivative of the apparent
potential k L E^(k-1) is

    k E^(k-1)L_eta+k(k-1)L E^(k-2)E_eta.               (EPT22)

The second term is real. When E_eta>=0, the displayed one-copy reserve
absorbs it only under the sufficient condition
(k-1)L/E<=c; the generic bound L/E<=pLambda does not make that cost
vanish as p decreases with kp fixed. In a weighted problem even the
sign of E_eta needs its own exact weight term. No diagonal collapse
is asserted.

Likewise the inherited CTJ/MET quadratic-label correction has a
constant gate independent of a spurious omission of p. Its sharpened
uniform-p calculation is recorded in
`product_sharp_quadratic_label_concavity_constant.md`.
That calculation does not obtain a new favorable gate for arbitrary
contrast or rank. The present result removes a source/endpoint
obstruction to small-p tensor families; it does not supply their
missing geometry or signed coefficient estimate.

The abstract partially fine boundary obstruction FND28 also survives
this calibration. For any positive radial E(r), the stream function
psi=a0(eta_2-eta_1)E(eta_1+eta_2) has identically divergence-free rotated
gradient. Its coefficient ratios depend on beta(r)=r E'(r)/E(r).
Taking E_p(r)=[1+log(1/r)/Z0]^(-u p/2), with u>1 and a sufficiently
large fixed structural Z0, makes beta(r)<=up/(2Z0) fit the chosen
nonzero contrast interval, while k copies with kp fixed retain a
nonzero coarse value and a polynomial fine decay in log width.
Its numerical risk proxy [1+z/Z0]^(-u) has a finite width integral.
This is an abstract stress test, not an
actual-prior realization. In particular EPT does not remove FND's
genuine partially fine faces.

## Provenance and next mathematical action

Version 2 clarifies only the abstract FND stress-test scale Z0 so that
its logarithmic slope fits any fixed nonzero contrast. Version 1 is
preserved at `../versions/product_evolving_reference_uniform_small_power_tensors_v1.md`,
blob `5ba3950720bdd13eb2f31b423dc1fdab67f912ba`. The reference,
source and endpoint theorem is unchanged.

- RPS28 v1, `receiving_reference_padding_sublinear_sources.md`,
  blob `2c59307f40489142159437438eb8b049ea892435`: exact padding,
  static compensation and fixed-p source framework, here extended
  by EPT2--3 and uniform-p estimates.
- WFD28 v1, `product_weighted_finite_mark_sublinear_current.md`,
  blob `545381dd1254d0f655763ce4c9d4eab0ecba59da`: all-mark
  paired weight correction and independently parameterized products.
- LLS28 v2, blob `12f94bb7bb1c9c144cc4ff0fc75151c92c8faba0`;
  NFI28 v1, blob `040f8c6b715545b29c935fd4468f87581242210e`:
  exact original live sources and their near-bit interpolation.
- OGQ28 v2, blob `145d6b46de510e0bc0c8dd5dad341936d9149aab`:
  same-law signed observed residual on a declared finite partition.

The next action is to derive a complete same-prior finite-rank current
with its actual dependence on p, rank and copy number. Every side,
physical label, observation derivative and original outer source
weight must remain. EPT supplies uniform faces and specified sources
for such a theorem; it is not that theorem.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
