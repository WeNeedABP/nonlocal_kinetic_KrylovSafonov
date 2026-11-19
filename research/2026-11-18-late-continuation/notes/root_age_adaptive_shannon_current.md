# An age-adaptive Shannon current with integrable padding cost

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **AGE31**, version 2.
Version 1 is preserved at blob `17a04ece0a415d7aaea191e47235938523099775`.
Version 2 explicitly includes fixed score combinations in the weak-test
statement; no estimate or current changes.
Status: written complete conditional reduction; independent audit requested.
The actual integrated spatial sign remains unproved.

The horizon average can pay padding which grows logarithmically at the
fine age. This permits a label-noise floor which decreases with that age,
while the exponential source parameter stays fixed through the native
limit. The mass offset is removed by an exact identity, not discarded at
an endpoint. A weighted version of the already proved RWT estimates pays
the associated moving tests. No new physical law or receiver is used.

## 1. Fixed experiment, parameters, and notation

Use NSH31 v2, blob `09a66294463a1802aef7e5267ec3742a895b5cf4`, on
the original CPB/NFC law with RSD's one genuine fixed velocity stop.
Its independent audit is `e5afa47d6d38761550eb32063e6f573414d29b38`.
Use RWT31 v3 `6e7ac0164355263ec1f7467ffa4e264466315ad6`, including
its complete positive h-source measure and literal removal measure.
The full stable observer and exact receiving remainder are FSO31 v3
`886f185b8dce8a461e410146edb7e2fae466f03c` and NPS31 v2
`87b9882d9ab2856a3018073cb36517b88e208382`.

Fix a genuine good base t_0 and a compact horizon interval
J=[T_-,T_+] with T_->t_0. Write H_0=T_+-t_0 and r=T-t. All integrals
below use t_0<=t<=T-r_f and T in J. The actual priors, h, source,
stops, and raw decoder g(t,x) do NOT depend on the observation horizon.
Let

    h=exp(-theta F/alpha),
    P_i=K_r*(h mu_i),  P=P_0+P_1,  u=P_1/P,
    M(t)=integral P,    M(t)<=m_*,
    dM=dS_*-dR_*,     integral dS_*<=C theta+o_j(1),
    integral dR_*<=C M_cut^(-sigma)+o_j(1).             (AGE1)

Here m_* is the original unweighted live entrance mass at the good
base, and M_cut is the fixed velocity cutoff. Original expanding-box
removals vanish in the classical passage; their actual receivers are
retained until then. Positive source atoms or corner measures, if
present in the native passage, are included in dS_*.

Fix 0<epsilon<=1/4 and 0<kappa<1/2. Define

    delta(r)=epsilon (r/H_0)^kappa,
    L(r)=log(1/delta(r))
        =log(1/epsilon)+kappa log(H_0/r),
    A(r)=C_0[1+L(r)],  C_0=128e(q_1/q_0).              (AGE2)

At every fixed positive r_f these are finite smooth parameters. Put
Psi_r(u)=H(delta(r)+(1-2delta(r))u), with H the binary Shannon
entropy, and let beta_i(r,u) be its original-population first variations.
The energy used for the two faces is the UNPADDED quantity

                      E(t,T)=integral P Psi_r(u).       (AGE3)

Padding is used solely inside the receiving inequality and then
accounted for exactly. The original immutable-bit posterior is retained.

## 2. Exact subtraction of the changing mass offset

For each frozen r, NSH's output debit is at most D_(q,delta)/8,
and the independent stable copy costs at most another D_(q,delta)/8.
Its receiving/output remainder P_(r) is exactly the NPS positive
remainder with slots b_i=A(r)+beta_i(r,u). Define S_(N,r) and
S_(Phi,r) with these same padded slots, as in NSH15.

The time-dependent padded energy is A(r)M+E. Its explicit derivative
contains dot A M and the explicit de-noising derivative of Psi_r.
Subtract the exact product identity

              d[A(r)M]=dot A M dt+A(r)dS_*-A(r)dR_*.

The dot A term cancels IDENTICALLY. The linear part of a true removal
also cancels identically. The resulting current is

    dE >= [X_(q,delta(r))+(1/2)D_(q,delta(r))
           +S_(N,r)+(1/2)S_(Phi,r)+P_(r)]dt
           -A(r)dS_*-ell(t,T)dt-dR_(beta,r),            (AGE4)

where ell>=0 is the de-noising loss and

               0<=dR_(beta,r)<=L(r)dR_* .              (AGE5)

As in NSH, an additional one-quarter of the physical production was
available before the displayed weakening. Positive singular source
contributions are retained or dropped only in their favorable direction.
Formula AGE4 does not assign a density to dS_* or dR_*.

The subtraction -A dS_* is a REAL cost. It is not bounded by its
pointwise value at r_f, and it is not removed by claiming M=m_*.

## 3. The horizon average pays the entire padding and removal cost

For every physical time s,

    integral_(T in J, T>=s+r_f) log(H_0/(T-s)) dT
                 <=integral_0^(H_0) log(H_0/r)dr=H_0.   (AGE6)

Tonelli for the actual positive measures in AGE1 gives

    integral_J integral A(T-t)dS_*(t)dT
       <=C[|J|(1+log(1/epsilon))+kappa H_0] theta+o_j(1),

    integral_J integral L(T-t)dR_*(t)dT
       <=C[|J|log(1/epsilon)+kappa H_0]
                           M_cut^(-sigma)+o_j(1).      (AGE7)

The residual is taken first at fixed alpha, r_f, epsilon, theta,
M_cut and all source compacts. No logarithmic age factor remains in
these bounds. The same calculation applies to an atom at a true stop.
The order of integration is essential: a fixed-horizon supremum would
give the unnecessarily divergent log(H_0/r_f) theta bound.

For z=delta+(1-2delta)u,

    0<=partial_delta H(z)
        =(1-2u)log((1-z)/z)<=H'(delta).

As physical time increases, delta(T-t) decreases. Since M<=m_*,

    integral_(t_0)^(T-r_f) ell(t,T)dt
       <=m_*[H(delta(T-t_0))-H(delta(r_f))]
       <=m_* H(epsilon).                               (AGE8)

Thus the added de-noising cost is uniformly small when epsilon is
small, regardless of the fine age. It is not mistaken for physical
entropy production.

## 4. Unpadded coarse and fine faces

At the coarse base r=T-t_0 is bounded below by T_--t_0. The first
variations are bounded there by

    C[1+log(1/epsilon)+kappa log(H_0/(T_--t_0))].

The inherited fixed tight core gives a positive Brier overlap e_0,
uniform over T in J and over sufficiently large fixed M_cut. Binary
entropy dominates that overlap, while the initial h deficiency and
the actual prior removal cost have precisely the bounded coefficient
above. Hence

    integral_J E(t_0,T)dT
        >=e_0|J|-C_(epsilon,kappa,J)(theta+M_cut^(-sigma))
                                             +o_j(1).   (AGE9)

At the fine face the NSH entropy comparison and FSO's full stable
fine Brier estimate give

    integral_J E(T-r_f,T)dT
       <=C_J sqrt(alpha+alpha^(theta K/16)
                               +alpha^(beta K/2))
            +m_*|J| H(epsilon (r_f/H_0)^kappa)+o_j(1),  (AGE10)

where r_f=alpha^(sigma K), K>0, and 0<beta<sigma is fixed. For
each fixed positive theta, epsilon and kappa, this tends to zero
after the classical passage and then alpha down to zero.

There is no growing A(r_f)m_* on either face of AGE9--10. It has
been removed together with its exact differential in Section 2,
and the resulting source cost has been paid in AGE7.

## 5. Raw spatial replacement with no new source consumption

RSD's raw decoder satisfies

    e_*(t)=sum_i integral h|g(t,X)-i|dmu_i,
    integral e_*(t)dt<=C_(M_cut) alpha+o_j(1).

The posterior in AGE4 remains u. Replacing only its covariance label
I by g, NSH's full paired kernel estimate gives

    |X_(I,delta(r))-X_(g,delta(r))|
             <=C delta(r)^(-2) r^(-1)e_*(t).            (AGE11)

Horizon averaging now has a useful extra gain. For fixed kappa>0,

    integral_J integral |X_I-X_g|dt dT
       <=C_(M_cut,kappa) epsilon^(-2) H_0^(2kappa)
                            alpha r_f^(-2kappa)+o_j(1). (AGE12)

Indeed integrate r^(-1-2kappa) over the actual horizon first, then
use the ordinary-time error budget. The estimate retains every mark
and consumes none of the native source retained in AGE4. It vanishes
when 2kappa sigma K<1. The same original fixed exit is paid only once.

## 6. An age-weighted RWT proof for these moving tests

This section uses only the already checked RWT v3 bounds; the separate
new uniform log-score lemma is not needed for validity here. Write

    B_0=2d+2d/sigma+2sigma+3,
    b_i^T(t,y)=beta_i(delta(T-t),u(t,y)),

or use A(T-t)+beta_i instead. More generally, each tag may carry any
fixed linear combination of the TWO noisy scores, with fixed finite
coefficients. This includes the COMMON log odds beta_1-beta_0 on both
original populations. No matching-tag cancellation is used in this
section; the noise is positive at every finite age floor. This scope
differs from a uniform zero-noise matching-score theorem. Their bounds
(with the fixed linear-combination coefficients in the constants) are

    1+||b_i||_infinity<=C[1+log(1/epsilon)+kappa log(H_0/r)],
    ||partial_u b_i||_infinity<=C epsilon^(-1)(H_0/r)^kappa,
    |partial_t b_i|_(u fixed)<=C kappa/r.               (AGE13)

For the last inequality, differentiate the binary-channel formula.
Its delta derivative is bounded by C/delta+2log(1/delta), and
|dot delta|=kappa delta/r. Adding A changes the derivative by only
C_0 kappa/r. The bound is uniform for 0<delta<=1/4.

Let phi_i^T be the backprojection of these tests through the same
K_r and the same immutable posterior. Retain RWT's actual populations

    dP_i=(A_i+C_i)dt+dS_i-dR_i.

The following details explain why the variable Lipschitz bound does
not introduce a theta r_f^(-kappa) cost.

* On a fixed output ball, RWT's A_i contribution to
  integral R_e |du| is bounded by C r^(-B_0)e_*(t). Multiplying by
  r^(-kappa) and integrating the horizons gives
  C alpha r_f^(-(B_0+kappa-1)).

* For the receiving cross C_i, use RWT's actual bound
  min(1,C r^(-A_0-Q)e_*) sqrt(p_*(t)/r), where
  A_0+Q+1=B_0 and integral p_*<=C theta. Cauchy on the genuine
  (t,T) domain and min(1,a)^2<=a give
  C sqrt(theta alpha r_f^(-(B_0+2kappa-1))).

* Positive source and true removal variations are paid in their
  actual total masses. Their multiplier r^(-kappa) is horizon
  integrable because kappa<1. Finite secants at source/removal atoms
  satisfy the same bound, by RWT's original quotient argument.

* Outside a fixed output radius R_out above the live source compact,
  RWT gives ||A_i||_outer<=C R_out^(-sigma) and
  ||C_i||_outer<=C[R_out^(-sigma)sqrt(r p_*)
                   +R_out^(-sigma/2)sqrt(p_*)].
  Multiplication by r^(-kappa) remains integrable over the horizons.
  Its total cost is C_(epsilon,kappa)[R_out^(-sigma)
                   +R_out^(-sigma/2)sqrt(theta)].

The product identity uses the exact absence of a jump in e=g-I:

              B(h e phi)=h phi Tg+e B(h phi).

For the fixed-posterior generator and the receiving cross, RWT's
proof is linear in the original test bound B_b(r)=1+max||b_i||.
The former costs C B_b(r)e_*/r. In the latter apply its scalar
Young inequality with d=e delta_w phi/(2B_b(r)); the source cost
is C B_b(r)dS_* and its square cost is C B_b(r)e_*/r. Thus their
integrated payments are C_(epsilon,kappa)theta and
C_(epsilon,kappa,M_cut)alpha[1+log(H_0/r_f)]^2.

The explicit time derivative in AGE13 costs only
C kappa alpha log(H_0/r_f). The good base and horizon-averaged fine
error faces cost C alpha[1+log(H_0/r_f)]. True receiving faces have
the logarithmic horizon payment in AGE7. No inverse norm of a
possibly cancelling backprojection is used.

Combining these estimates yields the actual signed weak-test bound

    | integral_J integral sum_i integral h phi_i^T Tg dmu_i dt dT |
      <=C_(epsilon,kappa,M_cut,R_out)[
           alpha r_f^(-(B_0+kappa-1))
           +sqrt(theta alpha r_f^(-(B_0+2kappa-1)))
           +alpha(1+log(H_0/r_f))^2]
        +C_(epsilon,kappa)[theta+M_cut^(-sigma)
                +R_out^(-sigma)+R_out^(-sigma/2)sqrt(theta)]
        +o_j(1).                                       (AGE14)

The absolute value is OUTSIDE the signed integral. This does not
control absolute Tg or justify testing Tg at copied physical receivers.
All source-compact-dependent constants in the first bracket multiply
terms which vanish after that compact has been fixed.

The simple original choice sigma K B_0<1 suffices: since kappa<1/2,
both B_0+kappa-1 and B_0+2kappa-1 are less than B_0, and
2kappa<B_0. It also pays AGE12. There is no need to optimize this
floor restriction for the present conditional use.

## 7. Parameter order and the exact remaining obligation

Choose epsilon so small that m_*|J|H(epsilon) is a small fraction
of the coarse gap. Fix kappa in (0,1/2). Choose the actual fixed
velocity stop sufficiently large, and then theta sufficiently small,
to pay AGE7 and AGE9 with these parameters. Choose a finite output
cutoff above that source compact to pay AGE14's genuine tails.
All choices precede the original classical and alpha limits.

Finally choose any fixed K>0 with sigma K B_0<1, take the classical
stage first at each alpha, and then send alpha to zero. The fine
noise decreases automatically with the age. All displayed small-alpha
errors vanish; de-noising, padding, and true removals have the fixed
small payments already selected. Parameters can subsequently be
sent through a diagonal if desired, but no separate label-noise
diagonal is necessary for a fixed positive-gap contradiction.

A sufficient unresolved estimate is a lower bound, up to these
arbitrarily small payments, for

    integral_J integral_(t_0)^(T-r_f)
       [X_(g,delta(T-t))+(1/2)D_(q,delta(T-t))
          +S_(N,T-t)+(1/2)S_(Phi,T-t)+P_(T-t)]dt dT.    (AGE15)

This is the same actual-history issue as NSH21 in an age-adaptive
form. AGE4--10 would contradict such a lower bound once it is
proved. The present calculation does NOT prove AGE15.

The gain is concrete: logarithmic padding and its literal removals
are uniformly integrable over the true horizon, the de-noising loss
is explicitly small, and the raw spatial and moving-test errors
vanish at a fixed polynomial floor. No weight is deleted from a
singular current, no source is spent twice, and no generic physical
transition density is assumed.
