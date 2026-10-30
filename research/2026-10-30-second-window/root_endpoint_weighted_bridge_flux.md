# An exact finite-energy lift of an endpoint-weighted birth through its bridge

Date: 2026-10-30. Author: `/root`.
Status: derivation from UMR's stationary Markov realization; independent
audit pending. The left source and right receiver are both retained.
This pays a particular auxiliary birth current, not the entire kinetic
chronological current or the discounted-cohort spatial trace.

Fix one conditional actual jump with normalized tilt p=f g and SDK
matrix tau. Use the universal stationary Markov realization in UMR and
its dilation `Y_u=sqrt(u)Z_(log u)`. Let b be a measurable endpoint
weight with `0<=b<=1`, and put

    m=integral b p,
    h_u(y)=P_(-log u)b(y/sqrt(u)),
    p_u(y)=u^(-d/2)p(y/sqrt(u)),
    mu_u(y)=h_u(y)p_u(y),       0<u<1.                 (EWB1)

Here P is the stationary OU semigroup from UMR. When m=0 the entire
construction below is zero. The endpoint-weighted path measure is the
finite measure `b(Y_1)dP`, of mass m; it is not normalized unless stated.

## EWB1. The exact weighted forward flux

For every u<1, the semigroup value P_(-log u)b belongs to the closed
form domain H1(g). This follows directly from spectral calculus:
`||A^(1/2) exp(-tA)b||_2^2 <=sup_(r>=0) r exp(-2tr)||b||_2^2`.
Thus h_u has a weak spatial gradient, and the following current is
well defined locally in the indicated L2 energy class:

    J_u(y)=p_u(y) tau(y/sqrt(u)) grad_y h_u(y).          (EWB2)

The EXACT distributional identity on 0<u<1 is

    partial_u mu_u
       =(1/2) D_y^2:[tau(y/sqrt(u)) mu_u]-div_y J_u.   (EWB3)

There is no derivative of the rough endpoint function b in the
statement, and no pointwise derivative of tau or p is assumed.

To verify it, work first at stationary time t=log u. Write
H_t=P_(-t)b, t<0, and L=-A for the OU generator. Then
`partial_t H_t=-L H_t` in L2 for each negative time, and reversibility
gives, for a smooth compact test phi,

    d/dt integral p H_t phi
       =-integral p (L H_t) phi
       =E(H_t,phi)
       =integral p H_t L phi
                          +integral p grad H_t.tau.grad phi. (EWB4)

The first equality can also be integrated between two negative times
before differentiating, to avoid an unnecessary pointwise-time assertion.
UMR identifies L phi exactly. Change variables y=sqrt(u)z in EWB4;
the derivative of this dilation cancels the OU drift -z/2. Time change
dt=du/u then yields EWB3 with precisely EWB2. In test form its two
terms are `1/2 int tau:D²phi mu_u` and `int grad phi.J_u`.
The sign of the added current is positive in the weak test identity.

The boundary measures are

    mu_u -> m delta_0 as u decreases to zero,
    mu_u -> b p dy as u increases to one.              (EWB5)

The first follows from boundedness of b, the Gaussian moment bound for
Y_u and the fixed mass m. The second follows from strong continuity of
P_t in L2(p), combined with the continuous dilation. Hence EWB3 moves
the LEFT source of mass m at the incoming velocity to the EXACT
endpoint receiver b p, with no changed endpoint or missing source.

## EWB2. Exact quadratic energy of the added current

Let `H_t=P_t b`, t>=0. Invariance and symmetry give

    -d/dt Var_p(H_t)=integral grad H_t.tau.grad H_t p.   (EWB6)

The spectral gap from EIC implies H_t->m in L2 as t tends to infinity.
Integrate EWB6 and change u=exp(-t). Since
`grad_y h_u=u^(-1/2)grad_z P_(-log u)b`, this proves

    integral_0^1 integral p_u |grad h_u|_tau^2 dy du
                                      =Var_p(b).       (EWB7)

Equivalently the matrix-inverse norm of J_u is

    integral_0^1 integral
             J_u^T tau^(-1)J_u/p_u dy du=Var_p(b).      (EWB8)

Zero denominators may be assigned value zero; p_u itself is positive
almost everywhere. Matrix ellipticity consequently gives the ordinary
energy bound with a structural constant. Cauchy--Schwarz also gives
`int_0^1 ||J_u||_L1 du <=sqrt(d L Var_p(b))`, with d removable if
one uses the operator norm convention directly.

The EIC gap supplies a weighted improvement. For 0<=beta<2 kappa,
integration by parts in the decreasing variance gives

    integral_0^1 u^(-beta) integral
                        p_u |grad h_u|_tau^2 dy du
             <=[2 kappa/(2 kappa-beta)] Var_p(b).       (EWB9)

Indeed the left side is `int_0^infinity exp(beta t)(-V'(t))dt`,
where `V(t)<=exp(-2 kappa t)V(0)`. Integrate first on finite intervals;
the endpoint at infinity vanishes for beta<2 kappa. This controls a
nonzero range of singular weights at the bridge start, with no endpoint
regularity norm of b.

## EWB3. Relative entropy energy under the endpoint-weighted population

Use the homogeneous entropy

    Ent_p(b)=integral b log(b/m) p,       m=integral b p.

The reversible entropy identity, first for b bounded away from zero
and then for b+epsilon with monotone/convex truncation, gives

    -d/dt Ent_p(P_t b)
       =(1/2) integral |grad P_t b|_tau^2/(P_t b) p.    (EWB10)

EIC's entropy decay makes the infinite-time endpoint zero. Therefore

    integral_0^1 integral
                       p_u |grad h_u|_tau^2/h_u dy du
                                      =2 Ent_p(b).     (EWB11)

Where h_u=0, take the relaxed value zero when its weak gradient is zero;
equivalently define the expression by the nonnegative epsilon limit.
The chain rule for sqrt(h_u+epsilon) in H1 justifies this convention.
Since 0<=b<=1,

    0<=Ent_p(b)<=m log(1/m)<=1/e.                       (EWB12)

Thus the NONNORMALIZED birth current satisfies a uniform bound even
for a rare accepted endpoint event. Normalizing by m would instead
introduce the expected factor log(1/m); that normalization is not used.

In drift notation, `beta_u=tau grad log h_u` on the positive set.
Then J_u=mu_u beta_u, and EWB11 reads

    integral_0^1 integral beta_u^T tau^(-1) beta_u mu_u
                                      =2 Ent_p(b).     (EWB13)

This is a statement about a weak current and its measure energy. No
unproved strong SDE realization for the endpoint-tilted law is needed.

## EWB4. Actual clock scaling and conditional mixtures

At an actual bridge let Q be its original Gaussian variance and q its
common-clock length. In physical velocity use

    V_l=V_pre+sqrt(Q)Y_(l/q),      0<=l<=q,
    C_l=(Q/q)tau((v-V_pre)/sqrt(Q l/q)).

The scaled endpoint-weighted measure nu_l and scaled current K_l obey

    partial_l nu_l=(1/2)D_v^2:(C_l nu_l)-div_v K_l.

In drift notation K_l=nu_l beta_l, where
`beta_l=(sqrt(Q)/q) tau grad_y log h_(l/q)`.
The energy is invariant under both changes of scale:

    integral_0^q integral
                     beta_l^T C_l^(-1)beta_l nu_l dv dl
                       =2 Ent_p(b)<=2/e.               (EWB14)

All identities are conditional on the original prehistory and the
allowed clock data. They remain valid after integration over actual
histories. If different conditional currents are mixed, the convex
matrix perspective bounds the energy of their summed current by the
sum of their energies, retaining the actual covariance-weighted measure.
One may also keep the prehistory as an explicit parameter, which avoids
any ambiguity about the conditional covariance after mixing.

If the endpoint acceptance depends on additional original future data,
replace b by its endpoint conditional expectation. It remains in [0,1],
and endpoint-disintegrated attachment gives the SAME weighted physical
endpoint population. The pathwise marking and measurability are those
of SDR/UMR; no new physical jump is manufactured by the interpolation.

## EWB5. Finite birth channels and the discounted-cohort scale

Suppose these weighted births are applied at a finite BASE marked
channel of total predictable rate at most Lambda_B on [0,T], BEFORE
any endpoint-dependent acceptance. For example, take a fixed finite
common-q band with an independent flag, retain its original conditional
endpoint law p=f g, and then apply the weight b. The compensation
formula and EWB14 give expected total auxiliary birth energy at most
`2 Lambda_B T/e`. This bound integrates over the base-channel Palm
measure with its unweighted endpoint law, and does not presume its
physical histories are independent.

It is NOT a bound by the rate of only the endpoint-thinned accepted
atoms. Conditionally on acceptance, the normalized endpoint-weighted
bridge has energy `2 Ent_p(b)/m`; it can grow like log(1/m). The finite
base-channel rate, followed by the NONNORMALIZED b-weight, is exactly
what retains the uniform EWB12 bound. In a construction with literal
acceptance coins, condition on the base atom before revealing that coin
and average over all its endpoints to obtain this same calculation.

Multiplying a birth population and its current by a predictable
nonnegative scalar c multiplies this NONNORMALIZED energy by c.
For example, a discounted cohort has birth source scaled by 1/h.
Its added bridge-birth energy over [0,T] is therefore at most

    2 Lambda_B T/(e h).                                (EWB15)

This is an O(1/h) source-energy scale in terms of that fixed BASE
channel rate, with no spatial regularity norm of an acceptance set
and no rare-event logarithm after the nonnormalized endpoint average.
The exponential discount of an already born cohort is a separate
zero-order death term and must remain in any full equation.

EWB15 does NOT bound DGC's full signed spatial transport production.
It bounds only the current introduced when a fixed finite endpoint
birth is spread through its own auxiliary bridge. The incoming source
at the left edge is generally not transverse, while the right receiver
is the original transverse one when b was chosen that way. A complete
chronological argument must retain this distinction, all old-cohort
currents, the death term, and the physical terminal trace.
