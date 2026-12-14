# The balanced continuous reference history has a vanishing integrated enhanced current

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **CRI38**, version 1.
Status: written continuous-history comparison; independent audit pending.
The physical law is one fixed constant even reference row. It is not
identified with an observer-dependent raw optimizer. The cohorts are
born at the microscopic remaining-age scale, not at the original fixed
macroscopic birth stage. Neither limitation is removed here.

## 1. Sources and statement

The construction is RPF38,
`notes/challenge_localized_patch_full_remaining_age.md`, exact blob
`6e9ee5b79c484baa58a6db9da37e1278c12bb038`, using RPH38, exact blob
`6cf874c54ccfe8565e95d61bbfd8880388170d3f`. Their actual constant-row
reference histories and full-tail fidelity estimates were independently
audited in `notes/transfer_audit_localized_patch_reference_histories.md`,
blob `db6449488fe553e767686b63155ec313ed304172`.

The joint rare-source value/Fisher limit used below is SPF38,
`notes/challenge_shrinking_patch_variational_fisher_limit.md`, exact blob
`a7f88169e5beffc6e78288d821a009fc48f0e754`. This note gives the additional
balanced-prior and far-spectator argument. No prior is replaced by atoms
at a fixed p.

Fix 0<sigma<2, beta=sigma/2, k=p^(-a), 0<a<1. In the exact kinetic
coordinates of RPH/RPF, the native activity is

    epsilon=C_* k^(-beta),
    l(u)=(1-(m+2)u/2, sqrt(m(m+2))u/2), m=2/sigma.

The same physical constant-row law and the same native fields will be
used for every observer amplitude A in a fixed interval [A0,A1], with
0<A0<A1<infinity. The coordinates and epsilon are fixed once, at a
reference amplitude. Changing A below changes only the observer.

Let I=[u_a,u_b] be a fixed nonempty closed interval strictly inside
(-theta,1). The upper endpoint stays a positive normalized distance
from the observer terminal u=1, and the lower endpoint stays a positive
distance from the cohort birth u=-theta. The actual kinetic observer
covariance in these fixed coordinates is

    Gamma_(p,A,u)=p Sigma_(A,u), Sigma_(A,u)=A Sigma_(1,u).       (1)

On this band Sigma and its inverse are bounded uniformly. Also
-partial_u Sigma is positive semidefinite and bounded above by
C partial_A Sigma in the positive-semidefinite order. These properties
follow directly from the kinetic covariance integral; the band stays
away from its degenerate terminal.

There are amplitudes A_p in [A0,A1] such that, on the ACTUAL evolved
balanced reference prior and the actual canonical QSE source/receiver
solutions,

    int_I epsilon P_Q(p,A_p,u)du ->0,
    k int_I E_native(u)du ->0.                                  (2)

Here P_Q is the complete physical QSE current of BOTH original slots,
including every actual receiving response and every physical jump tail.
E_native includes the physical activity epsilon. In contrast,

    liminf int_I epsilon (pk)^beta
          kappa_(p,A_p,u)^(sigma-2) V_Q(p,A_p,u)du >0,            (3)

where kappa=||(p Sigma)^(-1/2)l(u)|| and V_Q is the full two-slot
Fisher. The integrated mass error epsilon p kappa^sigma tends to zero.

Thus the evolved continuous prior does not automatically restore the
enhanced reserve on this reference history. This is a comparison on a
genuine interval with cheap native fidelity and energy, not an assertion
about the original macroscopic stage or its declared raw selected law.

## 2. Fixed reference fields, balanced labels, and explicit scales

Use RPF's terminal data at u=1. The rare center is z_r=(0,2); the common
centers are z_0=(0,0), z_+=(1,0), z_-=(-1,0), with proportions

    alpha_0=1/2, alpha_+=alpha_-=1/4.

Put w=1/k and B_k=1/[2(1-w)]. The initial rare mass is B_k w;
the three common masses are B_k(1-w)alpha_j=alpha_j/2; the far
spectator mass is M_s=1-B_k. Thus each original label has mass exactly
1/2. The total prior has mass one and remains this SAME full prior
throughout the analysis.

Take rho=k^[-1/(sigma+2)]. Choose polynomial radii and distances

    R_s=k^L, D_s=k^(L+2), R_o=k^(L+4),

with L sufficiently large for the fixed sigma and required error powers.
The spectator center z_s has |z_s|=D_s. Its positive terminal bump is
one on B_(R_s)(z_s), zero outside B_(2R_s)(z_s). The outer negative
cutoff equals one on a ball containing all these sets and has its
transition at scale R_o. The actual terminal function is

    F=-zeta+2phi_rho+2phi_s.

Its two positive bumps are disjoint, and zeta=1 on both supports.
Let U be the exact backward expectation under the fixed reference row,
and set

    v0=[(U-delta)_+/(1-delta)]^q,
    v1=[(-U-delta)_+/(1-delta)]^q,

with fixed delta=1/4 and integer q>=4. These are exactly the compact,
classical RPF fields. In particular v0 v1=0, v0+v1<=1, and

    A_ref v_i>=0 globally.                                      (4)

The same initial native fidelity budget controls every later time and
the full native energy:

    D_p=O(k^(-e_sigma)), e_sigma=beta+2/(sigma+2)>1,
    int E_native <=2D_p.                                        (5)

The true outer/spectator errors can be made smaller than this order by
the fixed exponent L and the arbitrary-power small-jump estimate in
RPF. Polynomial scales suffice: k times each requested tail error
tends to zero. In particular kD_p tends to zero.

The future and past reference increments satisfy the full-law bound
P(|X|>r)<=C epsilon r^(-sigma), uniformly on subintervals. Consequently
the actual prior mu_(p,u), on bounded sets, converges vaguely and
uniformly in u in I to

    mu_*=sum_j (alpha_j/2) delta_(z_j).                           (6)

The rare labeled mass tends to zero; the spectator escapes to infinity
in these coordinates. This is only a limiting assertion used after
exact inequalities on the full prior.

## 3. The rare native support stays small on the continuous prior

The scalar positive feature splits EXACTLY into a rare component and a
far component. Indeed F<=2phi_rho+2phi_s. If z is outside both
B_(3rho)(z_r) and B_(3R_s)(z_s), a future increment must have size at
least rho or R_s to reach the corresponding positive bump. Therefore

    U(u,z)<=C epsilon rho^(-sigma)+C epsilon R_s^(-sigma)<delta

for small p, uniformly in u. Here epsilon rho^(-sigma) tends to zero
because 1/(sigma+2)<1/2. It follows that

    supp(v0) subset B_(3rho)(z_r) union B_(3R_s)(z_s).             (7)

These two sets are separated. We may write v0=v_r+v_s, with disjoint
smooth components obtained using cutoffs in zero collars. This is a
decomposition of the SAME feature, not two independently optimized
QSE slots.

Let nu_r be the restriction of the full actual prior to B_(3rho)(z_r),
and m_r its mass. Rare exit and RPF's uniform target-ball hitting
bound give

    m_r=B_k/k+o(1/k),
    k m_r ->b=1/2,
    m_r^(-1) int v_r^2 dnu_r ->1.                              (8)

For completeness, the rare cohort remains in the rare ball except for
mass O(w epsilon rho^(-sigma)); each common cohort contributes at most
C(epsilon rho^2+epsilon^N)=o(w); the far cohort contributes an arbitrarily
small polynomial tail after the declared choice of D_s. Fidelity gives
int(1-v_r^2)dmu_rare=o(w). All estimates are uniform in u. They also
prove p|log m_r| tends to zero. No density lower bound is involved.

Similarly the far component obeys

    int v_s^2 dmu_(p,u) ->M_s,                                  (9)

uniformly. Its own labeled mass has defect O(D_p), while the other
cohorts enter its remote support with vanishing probability.

The packet width k^(-1/2) is indeed larger than sqrt(p) because pk
tends to zero. None of (7)--(9) compares these two widths or assumes
that the continuous source density resembles an atomic density.

## 4. Actual balanced color0 optimization: the far component pays its baseline

Let s be the actual scalar source minimizer for v0. It is supported
where v0 is, and write s=s_r+s_s using (7). This decomposition is only
used to estimate its one coupled objective

    Q0=c[N_p(s)+k int(v0-s)^2dmu].                               (10)

For fixed u,A define

    D(A,u)=sum_j alpha_j exp[-|z_j-z_r|_(Sigma^-1)^2/2],
    A_r(A,u)=D(A,u)/2,
    t_*(A,u)=1/[1+D(A,u)],
    f(A,u)=(1/2)D(A,u)/[1+D(A,u)].                              (11)

These quantities are uniformly positive where appropriate and smooth
on the compact parameter rectangle.

Choose a fixed bounded output set E containing neighborhoods of all
the common centers and z_r, with boundary avoiding those centers. Put
E_s=B_(D_s/4)(z_s), disjoint from E for small p. On E the exact Gaussian
rare-source sandwich from SPF gives

    int_E P^(1-p)[K(s_r^(2/p)mu)]^p
        >=(A_r+o(1)) S_r^2,
    S_r=[m_r^(-1)int s_r^(2/p)dmu]^(p/2).                        (12)

The error is uniform and independent of the trial s_r. The corresponding
whole-output upper coefficient also tends to A_r, by SPF's Gaussian
tail argument even though the spectator mass escapes.

For the far part use the exact power-mean inequality

    P R^p >=K(s^2 mu).

Integrating over E_s yields

    int_(E_s)P R^p >=(1-o(1))int s_s^2dmu,                     (13)

because every far source is at distance at least D_s/5 from the
complement of E_s for small p. The error is a Gaussian tail at variance
p, uniformly in the actual source. Adding its far fidelity penalty and
minimizing the elementary scalar quadratic gives a lower bound
M_s-o(1), by (9). The coefficient 1-o(1) in (13) is retained before that
minimization; no factor k multiplies a discarded source error.

The disjoint output regions E and E_s therefore give the lower bound

    Q0 >=M_s+(A_r+o(1))r_r^2
                  +(k m_r)(u_r-r_r)^2-o(1),                    (14)

where r_r is the normalized rare L2 norm of s_r, u_r is the normalized
rare L2 norm of v_r, and S_r>=r_r.

For the matching upper bound take the single admissible trial source

    s_trial=t_* v_r+t0 v_s, t0=k/(k+1).

Concavity of x^p gives N_p(s_trial)<=t_*^2 N_p(v_r)+t0^2 N_p(v_s).
The first term has coefficient A_r+o(1). The second satisfies

    N_p(v_s)=M_s+o(1).                                         (15)

To check (15) on the full prior, its lower bound is int v_s^2dmu.
On E_s, Holder gives N_p(v_s;E_s)<=P(E_s)^(1-p)mu(v_s^(2/p))^p,
whose upper limit is M_s because P(E_s)=M_s+o(1). Outside E_s, the
colored Gaussian tail after taking its p-th power is at most
C exp(-cD_s^2), including any base mass there. This proves the upper
bound. The far trial fidelity penalty is O(1/k).

Strict convexity of the rare scalar quadratic in (14) now proves,
uniformly in (A,u),

    Q0 ->M_s+f(A,u),
    r_r ->t_*, S_r ->t_*,
    m_r^(-1)int|s_r-t_*|^2dmu ->0.                             (16)

This is the actual coupled full-prior optimizer. No separate rare or
far minimizer has been substituted for it.

## 5. The common slot and the full value limit

The common native feature v1 is zero on the rare and spectator cores
and close to one on its own common cohorts. Its native square mass is

    U1=int v1^2dmu=1/2+o(1).

The exact general QSE inequalities give U1<=Q1. For an upper bound use
s=t0 v1. It remains to show N_p(v1)<=1/2+o(1).

On the remote spectator output region B_(R_s/4)(z_s), the source
feature v1 vanishes on B_(R_s/2)(z_s) for small p: U remains uniformly
close to +1 there, by the actual future-increment tail estimate.
Its colored Gaussian contribution to that output region is therefore
bounded by C exp(-cR_s^2) after the p-th power. On the complement,
Holder bounds N_p(v1) by the base output mass to the power 1-p times
the total colored source mass to the power p. The base output mass is
1-M_s+o(1)=1/2+o(1). The far cohort outside this core contributes only
O(epsilon R_s^(-sigma)); every other tail remains in the same full
prior and the same Holder bound. Thus

    Q1 ->1/2.                                                  (17)

Since M_s tends to 1/2, (16)--(17) prove the uniform full value limit

    Q_total=Q0+Q1 ->1+f(A,u).                                   (18)

The common native deficit on the ENTIRE prior is approximately 1/2,
because it vanishes on the spectator. Therefore the global common
deficit Fisher estimate CDF38 cannot directly turn this into a small
copy. The next section handles all non-rare copy without dropping that
spectator or assuming a pointwise derivative consequence of (18).

## 6. Local rare Fisher and the exact amplitude average

On the bounded output region E, the far colored source is negligible
relative to the rare one, including its first source moment. Indeed
the actual rare source has S_r bounded below, so its Gaussian lower
bound is

    m_r K_(pSigma)(0) S_r^(2/p) exp(-C/p),

whereas the far upper bound is C K_(pSigma)(0)exp(-cD_s^2/p).
Their ratio, even multiplied by D_s or any fixed polynomial, tends
to zero uniformly. Hence the actual colored posterior mean on E
tends uniformly to z_r. The base posterior Gaussian-noise estimate
int P|E[Z-Y|Y]|^2<=p tr(Sigma) is still valid on the full prior.

The matching variational bounds in Section 4 force

    int_E P R0^p ->A_r t_*^2.

SPF's lower-bound-plus-total-mass argument then gives the output-power
L1 limit on E and the actual local Fisher matrix limit

    p^2 int_E P R0^p (grad log R0)^tensor2
       ->T(A,u),
    T=t_*^2 sum_j (alpha_j/2)e^(-|z_j-z_r|_(Sigma^-1)^2/2)
               [Sigma^-1(z_r-z_j)]^tensor2.                    (19)

All statements are uniform on [A0,A1]xI. This uses the same source
optimizer as (16), including its far component.

Let F_p(A,u)=partial_A Q_total at frozen mu_u,v_u. The exact Gaussian
envelope formula gives

    F_p={c p(1-p)/2}sum_i int P Ri^p
                 grad log Ri . [p partial_A Sigma] grad log Ri.

It is nonnegative. Let F_p^r be just its color0 contribution on E.
Then F_p-F_p^r is nonnegative and, by (19),

    F_p^r ->(1/2)partial_A Sigma:T=partial_A f(A,u).              (20)

Integrate the exact covariance derivative over A, keeping the SAME
physical law and fields. Equations (18) and (20) imply

    int_(A0)^(A1)[F_p-F_p^r]dA
      =Q_total(A1,u)-Q_total(A0,u)-int_(A0)^(A1)F_p^r dA ->0,     (21)

uniformly in u. The left side is genuinely nonnegative. This step is
an integral identity for derivatives of the same finite-p function;
it does not infer pointwise derivative convergence from small values.

The positive temporal covariance copy uses -partial_u Sigma in place
of partial_A Sigma. By the positive-semidefinite comparison after (1),
its contribution outside the local rare piece is at most
C(F_p-F_p^r). Integrating (21) in u and using Fubini chooses A_p in
[A0,A1] such that this whole remaining temporal copy tends to zero.
It includes the ENTIRE common slot and the ENTIRE far-output remainder
of color0. For that same A_p, (19) gives

    int_I Copy_total(p,A_p,u)du
       =f(A_p,u_a)-f(A_p,u_b)+o(1).                            (22)

Uniformity permits the amplitudes A_p to vary with p; no convergence
of A_p is needed. The fixed-law rectangle is indispensable. If the
physical law were separately optimized for each A, (21) would no
longer be this covariance identity.

## 7. Exact current balance, source material, and native energy

The literal QSE chain rule on the actual reference law is

    dQ_total/du =-Copy_total+epsilon P_Q
                   +sum_i int pi_i A_ref v_i dmu,
    pi_i=2ck(v_i-s_i).                                         (23)

The current in (23) is the full completed current. The receiving
source is the actual canonical continuation, and all h in R are
integrated. The Gaussian copy appears exactly once. At times in I
the prior is the actual continuous kinetic stable law; I avoids the
atomic birth time. Smooth bounded fields and the finite-p Gaussian
envelopes justify the chain rule, with full tails retained.

The last term is nonnegative by (4) and pi_i>=0. Since pi_i<=Ck,
it is bounded after integration by CkD_p. Indeed

    int_I sum_i int A_ref v_i dmu
      =int(v0+v1)dmu|_(u_a)^(u_b) <=D_p,

because v0+v1<=1, and actual labeled fidelity gives its initial value
at least 1-D_p. Thus the source-material contribution is o(1).
The energy contribution k int_I E_native is also o(1), by (5).

Finally, the endpoint values from (18) cancel (22) in the integrated
identity (23). This proves (2), including the actual entire current.
There has been no estimate of only a relaxed floor and no omission of
a favorable common receiving square. Their aggregate is determined
by this exact identity and the vanishing remainder copy.

## 8. Positive enhanced demand and precise interpretation

Equation (19) has a strictly positive contraction with l(u)l(u)^T
uniformly on the parameter rectangle. The vectors from z_r to the
three common centers span the plane, their weights are positive, and
l(u) never vanishes. Consequently p V_Q has a uniform positive lower
bound on I. Also kappa is comparable to p^(-1/2). Therefore

    (pk)^beta kappa^(sigma-2)V_Q >=c k^beta.

Multiplication by the actual native activity epsilon=C_* k^(-beta)
and integration over I prove (3). The same scaling gives

    int_I epsilon p kappa^sigma du
          <=C k^(-beta)p^(1-beta) ->0.

For any fixed coefficients C0,C1 and a0>0, the corresponding integrated
enhanced reserve with only C0 kE_native on the left and the usual
C1 p kappa^sigma mass error on the right therefore fails along the
selected reference-amplitude sequence. The same statement holds for
additional errors whose actual integrated size tends to zero.

One may choose H=k^h with 1<h<e_sigma. If the QPW arithmetic also
requires b=ah<1-beta+a beta, choose h sufficiently close to one;
this is possible for each fixed 0<a<1 and beta<1. These arithmetic
observations concern this reference comparison only.

The substantive unresolved interfaces are unchanged:

1. RPF establishes A_ref v_i>=0, not by itself every original native
   full-J/cap-chain constraint. A separate stronger construction must
   be checked before importing such hypotheses.
2. The row here is the same constant q0 for every A. It is not proved
   to be the declared actual QSL/WCM raw optimizer.
3. The balanced cohorts are born a fixed multiple of the shrinking
   remaining observer age before T. The original fixed macroscopic
   birth stage is not supplied. Existing positive-age concentration
   prevents simply inserting an O(1)-mass shrinking common block at
   that stage; this note does not evade that obstruction.

The result resolves the evolved-continuous-prior comparison for this
reference family. It is not a counterexample to the exact kinetic
regularity target, and it does not claim a completed native-stage
counterexample.
