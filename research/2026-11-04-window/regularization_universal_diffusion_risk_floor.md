# A covariance-universal asymptotic decoder-risk floor

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: UDR. Status: complete auxiliary candidate; independent
audit requested. The strengthening was proposed by `/root` and is
reconstructed here with its parameter order explicit.

Inputs: FDR `43d1ef3b451a483ef3a7915cea313e79a28f662e`, independently
audited in `core_audit_finite_clock_decoder_risk_floor.md`; TSCM
`0d081b2bb06b2aa63c3e4bc5db7c564ac232c010`, audited in
`e390aec87ba71315049adc0efed8ba4482ffc7cb`; Hao--Zhang's actual-law
local kinetic occupation estimate, Theorem 2.7 of arXiv:2609.15534v1,
in the precise progressively measurable scope checked in FDR.

The assertion is stronger than allowing both the finite-clock risk
floor and its onset scale to depend on the clock parameters. Here the
asymptotic floor depends ONLY on local covariance bounds and initial
compactness; the onset scale may still depend on all clock constants.

## UDR1. Compact class of actual local diffusions

Fix d>=1, positive lambda_A<=Lambda_A, and a compact set K of initial
phases. Let D_K be the collection of actual kinetic diffusion laws

    X_t=X_0+int_0^t V_s ds,
    dV_t=sqrt(2A_t)dW_t,
    lambda_A I<=A_t<=Lambda_A I,                       (UDR1)

on [0,1], starting from any deterministic phase in K. The coefficient
may be progressively measurable in an arbitrary retained filtration.
Only the law and existence of this actual representation matter; no
Markov projection or weak uniqueness is required.

The collection of projected spacetime occupation measures

    M_K={dt Law(X_t)(dx): law in D_K}

is compact in total variation, and every member has a density that is
strictly positive almost everywhere on `(0,1)xR^d`.

Here are all interfaces for this statement. Hao--Zhang supplies one
gamma>1 and a uniform bound

    int_0^1 int rho(t,x,v)^gamma dx dv dt<=C            (UDR2)

for the phase occupation density, uniformly over D_K. The exact weak
forward balance is

    T rho=sum_(i,j)partial_(v_i v_j)G^(ij),
    G(dt dx dv)=E[A_t delta_(t,X_t,V_t)]dt.             (UDR3)

The trace of G has uniformly bounded mass. After compact localization,
TSCM's measure-source reduction applies to the L^gamma-bounded density.
It gives strong compactness of every compactly supported velocity
average in an L^r_loc space with r>1. Uniform velocity second moments
remove velocity cutoffs, uniform position moments remove spatial
cutoffs, and the mass of time strips is bounded by their length. Thus
the spatial occupation measures are relatively compact in total
variation.

The limiting measures still belong to M_K. To see this, retain the
bracket primitive `B_t=int_0^t A_s ds` together with (X,V). The B paths
are uniformly Lipschitz and have the same elliptic increment bounds.
The continuous martingales V have uniform fourth maximal moments and
are tight in the continuous path space, by the martingale increment
bounds. Along a joint weak limit, their linear and quadratic martingale
identities pass by uniform integrability, just as in FDR2. The limiting
B is Lipschitz, its predictable derivative A has the same bounds, and
the Brownian representation in UDR1 is recovered from its bracket.
Initial points have a subsequential limit in K. The kinetic integral
identity also passes. Thus the weak path limit is another actual law
in D_K.

Bounded continuous compactly supported spacetime tests identify the
strong spatial limit with the occupation of that path limit. This
proves closedness and hence total-variation compactness of M_K.
Finally FDR3--4 prove, using the conditional local Krylov estimate,
the martingale tube bound, and a kinetic Lebesgue density point, that
every such actual law charges every positive-Lebesgue-measure
spacetime-phase set. Its spatial occupation density is therefore
positive almost everywhere. No fixed-terminal density bound is used.

## UDR2. A strictly positive minimum over all local controls

For two unit-mass spatial occupation measures define their overlap by

    O(mu_0,mu_1)
      =inf_(Borel 0<=b<=1) [int b dmu_0+int(1-b)dmu_1]. (UDR4)

For densities this equals `int min(m_0,m_1)`. Equivalently, with the
full variation norm, it is `1-(1/2)||mu_0-mu_1||_TV`. In particular O
is continuous with respect to total-variation convergence of both
arguments.

Every pair in M_K has strictly positive overlap, by UDR1's almost-
everywhere positivity. Compactness of the pair class therefore gives

    c_0=inf_(mu_0,mu_1 in M_K) O(mu_0,mu_1)>0.         (UDR5)

One may prove this directly by contradiction: an overlap-vanishing
sequence has a pair of total-variation limits in M_K, whose overlap
would vanish by continuity, contradicting positivity. Thus no
unproved quantitative density lower bound is hidden in UDR5.

The constant c_0 depends only on d,lambda_A,Lambda_A,K and the fixed
unit time horizon. It is ineffective in this proof, but it does not
depend on any finite-jump mark density bound, annular ratio, jump-rate
constant, or coefficient derivative.

## UDR3. Transfer to each fixed small-jump comparison class

Let a denote any fixed set of additional class parameters. Suppose a
family C_(a,epsilon) of actual pure-jump kinetic laws has:

1. Jumps bounded by R_a epsilon, and no drift or continuous velocity
   martingale part; X'=V exactly.
2. The SAME covariance bounds lambda_A,Lambda_A and initial compact K.
3. For every epsilon_n->0, strong total-variation compactness of its
   projected spacetime occupations, and identification of these limits
   with the actual continuous martingale limits.

TJK/TSCM, AIC, and LPC supply these properties for their respective
fixed classes. Their density or compactness constants may depend on a.
The bounded-jump martingale limit argument FDR2 uses only the covariance
bounds, initial compactness, and `R_a epsilon_n->0`; it places every
limit in D_K. Therefore

    liminf_(epsilon->0)
       inf_(law_0,law_1 in C_(a,epsilon)) O(mu_0,mu_1)
                                                       >=c_0.    (UDR6)

Indeed a sequence violating this inequality by a fixed amount has
two strongly convergent spatial subsequences. Their actual limiting
diffusions belong to D_K, and overlap continuity contradicts UDR5.

Consequently, for each fixed a and each eta>0, there is an onset
epsilon_0(a,eta)>0 such that every common Borel decoder satisfies

    int b dmu_0+int(1-b)dmu_1>=c_0-eta,
                 0<epsilon<=epsilon_0(a,eta).          (UDR7)

Taking eta=c_0/2 gives a universal risk floor c_0/2. Only its onset
epsilon_0 may depend on the extra clock parameters. No uniform rate
of convergence as those parameters degenerate has been proved.

## UDR4. Fixed stable inner ratios and the useful order of limits

For AIC's completed normalized stable laws with a fixed inner ratio
0<c<1, the total covariance bounds can be chosen independently of c.
Thus c_0 in UDR5--7 is independent of c. The outer density and rate
parameters, and hence epsilon_0(c,eta), may deteriorate as c->0.
Similarly, the finite annuli of CRC with 0<beta<=1/2 have uniform
covariance bounds, so their asymptotic floor is independent of beta
even though CRC's displayed occupation constants diverge with beta.

This makes the following native-fidelity criterion sufficient. Suppose
old laws have common decoders b_n(t,x) with old total risk tending to
zero. Let the corresponding AIC completed laws at fixed ratio c have
epsilon_n->0. If one can prove

    lim_(c->0) limsup_(n->infinity)
       sum_(i=0,1) E int_0^1
          |b_n(t,Xbar_(i,t)^(n,c))-b_n(t,Xold_(i,t)^n)|dt=0, (UDR8)

then the old sharp failure is contradicted. Choose ONE fixed c so that
the inner limsup is less than c_0/4. For this c, UDR7 eventually gives
completed risk at least c_0/2, whereas old risk plus the transfer error
is eventually less than c_0/2. The order is c first, then n. There is
no need to compare an unknown vanishing fidelity modulus to a separate
vanishing c-dependent risk floor.

UDR8 is a criterion, NOT proved here. In particular AIC9's small path
displacement does not imply it for arbitrary varying Borel decoders.
Choosing c_n from each profile's private continuity modulus is still
insufficient because it does not respect the fixed-c onset in UDR7.

This refinement removes one parameter-balancing obstruction from the
completion route. The substantive missing assertion remains the native
fidelity estimate UDR8, or an alternative rigorous bridge to the exact
stable-like problem. No unrestricted Holder resolution is claimed.

