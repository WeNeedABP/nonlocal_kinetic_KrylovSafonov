# Exact live labels and two-direction posterior dissipation

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **SCP35-contact**.
Status: **proved finite-law consequence; independent audit requested**.

The original own-height guards put the two live populations on disjoint
fixed bands of ONE common native feature. A smooth saturated function
of that feature is therefore exactly their immutable entrance label at
every live source. This supplies an O(h alpha), rather than merely
O(alpha), observed Brier bound at the actual reference-piece scale.
It also supplies an all-order absolute-jump budget for the unsmoothed
classifier, because it is flat and binary at every actual live source.

After the exact residual collapse, a constant-reference observer with
half the physical amplitude commutes with the reference kinetic part.
The remaining observed jumps are positive in the oblique direction
(s w,w). NPC's full-mark current bound then pays their entire negative
Brier current, while retaining both vertical and oblique dissipation.
No native field is approximatively substituted for a posterior here.
The observation age remains comparable to the implementation mesh.

## 1. Exact common feature and actual finite-law inputs

Use COL35,
`challenge_collapsed_physical_carrier_and_common_native_feature.md`,
exact **2fe65b2d223cddbe7a7cf99210bc10fcca835cdc**. Its underlying
actual law is audited IPB35, exact
**8de427d5326bea10958946dce12d203798c73ef0**, with audit
**29520e2030ec3b64091fafabbf7681af60e7ffd1**. COL retains all actual
terminal receivers and uses virtual continuation only for bounded
weak-test identities. Its complete proof is the input, not a claim
of a newly constructed rough-row Markov process.

Let n_i,a_i be the actual physical and residual occupations for the
two entrance colors, and n=n_0+n_1, a=a_0+a_1. Initial weights may be
normalized to sum to one. Let G=G0 be COL's ONE shared original native
feature. Its sender-only product calculation, including complete
receiving tails, proves

    0<=G<=1,
    int [|YG|+J_G+Gamma_1 G]d(n+a)<=C alpha,          (S1)
    J_G=(1/2)int |delta_w^2 G|nu(dw).

The common native own-height guards give fixed numbers 0<b<a_*<1,
independent of alpha, stage and mesh, such that

    G>=a_* on every live color-0 source,
    G<=b   on every live color-1 source.              (S2)

For example COL C26 permits
a_*=exp(-d_sep/8), b=exp(-3d_sep/8). The inequalities refer to
literal original phase values, not conditional means. Noncalendar
physical and auxiliary exit probabilities satisfy

    p_p+p_a<=C alpha.                                (S3)

All these statements use COL's legal order: choose finite source and
receiving boxes, the native classical stage and library, and only
then the implementation mean h. No uniform h(alpha) is inferred.

## 2. A smooth classifier is exactly the live immutable label

Choose a fixed smooth nonincreasing function psi:[0,1]->[0,1] with

    psi=1 on [0,b],       psi=0 on [a_*,1],

and put X=psi(G). This saturation observation was pointed out by
`/root/original_communication`; the conditional variance consequence
below was also checked independently by `/root/proof_challenge`.
At every live source of color i,

    X=i,          YX=0,          D_v X=0.             (S4)

Smoothness makes the derivatives zero also at the plateau endpoints.
Thus X is an EXACT common phase representation of the entrance bit
on the live occupations, not an O(alpha) approximation to it.

At any such sender, Taylor's formula uses psi'(G)=0 and gives, for
EVERY true receiver,

    |X(receiver)-X(sender)|
                  <=(1/2)||psi''||_infinity |Delta_w G|^2. (S5)

Because X(sender) is either zero or one, all its first increments
have the same sign. Hence, pointwise on actual live sources,

    J1_X:=int|Delta_w X|nu(dw)=J_X,
    Gamma_1 X<=J1_X<=C Gamma_1 G.                    (S6)

This full first-increment integral is finite for EVERY 0<sigma<2.
There is no conflict with the divergence of first variation for a
generic smooth field at sigma>=1: X is locally flat at these senders.
Combining S1, S4 and S6 gives

    int [|YX|+J1_X+Gamma_1 X]d(n+a)<=C alpha.         (S7)

The bounds concern original true receivers. X is allowed to take
intermediate values there, including at a terminal exit. No source
equation or binary assertion is assigned to an exterior receiver.
In particular, later smoothing of X generally destroys flatness and
does NOT retain finite first-increment variation when sigma>=1.

## 3. The pooled collapsed row also represents both actual colors

Write n_I for pooled physical occupation with the held residual index
I. COL defines

    q_eff(z,w)=c+sum_I (dn_I/dn)(z) R_h^I(w)/(h nu(w)),
    c<=q_eff(z,w)=q_eff(z,-w)<=Lambda_e,              (S8)

with structural Lambda_e. In a generic projected experiment the two
immutable colors need not have this same conditional row. In the
present native construction S4 removes that ambiguity EXACTLY:

    n_1=X n,       n_0=(1-X)n,
    n_(1,I)=X n_I,  n_(0,I)=(1-X)n_I.               (S9)

Thus the conditional held-index averaging in S8 agrees with each
color's averaging on its own source support. At n-null sources choose
any allowed row. Both colors consequently obey the same weak row:

    int (Y+L_(q_eff))phi dn_i
         =<kappa_(p,i)+kappa_(a,i)^virtual-mu_(0,i),phi>. (S10)

The virtual auxiliary terminal law has mass p_(a,i); the difference
from the actual auxiliary receiver law has total variation at most
2p_(a,i), exactly as in COL C9. The actual unbounded terminal-height
ledger is unchanged. For bounded tests in the open calendar strip,
S10 has a nonnegative removal measure of mass p_(p,i)+p_(a,i).
Calendar completion and the initial birth are time-edge terms, not
part of this small interior removal bound.

The representation S10 is an identity for the EXISTING physical
carrier. It does not assert uniqueness or identify arbitrary-start
laws for the merely measurable q_eff. Also, S9 is special to the
literal separated live bands S2; it is not a generic Markov-projection
principle for hidden held indices.

## 4. Half-amplitude observation and the exact label Brier bound

Fix an interior calendar margin tau>0, 2h<tau, and h<=s<=2h. Let
P_s^0 be the kinetic stable semigroup with constant amplitude

    c_0=c/2.

Its receiving phase is (x+s v+I_s,v+J_s), and its density is denoted
p_s^0. The actual physical pieces have amplitude c. The checked
Hou--Zhang two-sided profile from NPC35 implies the uniform comparison

    p_s^0(y)<=C p_s^c(y).                            (S11)

Indeed fixed-amplitude scaling multiplies both noise coordinates by
the same fixed factor. The profile
(1+|z|)^(-1-d-sigma)[1+inf_(u in [0,1])|x-u v|]^(1-d-sigma)
changes by bounded factors under that fixed dilation. The two
amplitudes and their ratio are fixed structural numbers. This proves
S11 on the ENTIRE receiving phase, not just a Gaussian core.

The exact kernel input and its scope are NPC35,
`contact_native_feature_posterior_full_mark_current.md`, exact
**215895212b035ea72f3ebee7ce3910887cafc093**, audited at
**6bf413f76eb3d2065f953ae0b1cfd5f6dc37df75**; SKR28 v2,
**d6d1362764f835a282ded962c6af64925e17fe31**; and the primary source
H. Hou--X. Zhang, arXiv:2410.18614v2, Theorem 1.1 (1.13)--(1.14),
https://arxiv.org/html/2410.18614v2 . Only autonomous reference kernels
are used, never a rough original-row heat kernel theorem.

Disintegrate n_i=mu_i(t,dz)dt, using actual live physical calendar
occupation. Define at each t

    u_i(t,y)=(P_s^0)^*mu_i(t)(y),
    u=u_0+u_1,       p=u_1/u,
    B_s(t)=int u p(1-p)dy.                           (S12)

The observer's output calendar is t+s; no receiving source is refitted
to an unrelated time. Let v_G(y) be the conditional variance of the
common source G under this same pooled observation. Conditional total
variance and S2 give pointwise

    v_G(y)>=p(y)(1-p(y))
        [E(G|color0,y)-E(G|color1,y)]^2
                >=(a_*-b)^2 p(y)(1-p(y)).            (S13)

NPC N3--N6, S11 and S1--S3 therefore imply

    int_0^(T-tau) B_s(t)dt<=C h alpha.               (S14)

This is the TRUE immutable-color Brier uncertainty. No derivative of
an approximate label error appears. Equivalently one may apply NPC's
variance estimate directly to the exact saturated X, using S7. The
strict live band is the extra hypothesis that permits the stronger
conclusion compared with a generic source-label fidelity estimate.

## 5. Full phase Fisher and absolute derivatives of the true posterior

The source label I is Bernoulli under the conditional receiver law.
Its conditional variance is p(1-p), and

    E[|I-p| |receiver]=2p(1-p).                       (S15)

NPC's relative-score and quotient identities consequently imply,
for every fixed nonzero phase multi-index beta,

    |S_s^beta D^beta p|<=C_beta p(1-p),
    S_s=diag(s^(1+1/sigma)I,s^(1/sigma)I).            (S16)

This follows either by induction in u p=u_1 or directly from NPC
N12 with S15. It is stronger than replacing the conditional first
absolute centered moment by a square root. In particular, r=h^(1/sigma)
and S14 give

    int_0^(T-tau)int u [r^(sigma+2)|D_x p|^2
                       +r^(2-sigma)|D_v p|^2]dy dt<=C alpha, (S17)

    int_0^(T-tau)int u [r^(sigma+2)|D_x^2 p|
              +r^2|D_xD_v p|+r^(2-sigma)|D_v^2 p|]dy dt
                                                        <=C alpha. (S18)

All derivatives and their weights are on the SAME observed physical
carrier u. The estimates hold for every sigma, with no full-space
density bound or altered source prior. The weights remain intrinsic;
unweighted spatial derivative bounds are not asserted as h tends to zero.

## 6. Exact conjugation retains positive vertical and oblique currents

At fixed s let D_s w=(s w,w), D_0 w=(0,w), and define

    D_b(t)=int u(t,y)int
                    |p(t,y+D_b w)-p(t,y)|^2nu(dw)dy,
                      b=0 or s.                     (S19)

Conjugate S10 by the constant-reference P_s^0. Its kinetic generator
A_0=v.grad_x+L_(c_0) commutes with its own semigroup. Therefore the
frozen observation obeys, in the open calendar strip,

    partial_t u_i=A_0^*u_i
       +(P_s^0)^* L_(q_eff-c_0)^*mu_i-k_i^O.         (S20)

Here k_i^O is the actual S10 removal measure observed at its retained
phase, with its original source calendar parameter. The second term
in S20 is literally the original residual source/mark integral. A
source velocity mark w becomes an output mark D_s w. The first term
retains the vertical c_0 diffusion and the ordinary kinetic transport.
No stable-observer transport commutator has been discarded.

Since q_eff-c_0>=c/2 and is even, NPC's FULL-mark current identity
applied to the exact bit I gives its Brier first variation at least

    (c/2)D_s(t)-C B_s(t)/h.                          (S21)

The vertical constant-reference current is exactly c_0 D_0(t), and
the transport contributes zero to the full phase integral. The
nonnegative removal measure contributes a loss bounded by its mass:
the two Brier Euler derivatives are p^2 and (1-p)^2, both in [0,1].
Actual finite receiving secants have the same bound. All tail incoming
terms are retained as in NPC; no arbitrary conditional output row is
inserted into a new law.

Consequently, for every nonnegative smooth calendar cutoff zeta
compactly supported in (0,T-tau),

    (c/2)int zeta(t)[D_0(t)+D_s(t)]dt
       <=C h^(-1)int zeta B_s dt
          +int |zeta'|B_s dt
          +||zeta||_infinity (p_p+p_a).              (S22)

One can derive S22 first with finite symmetric mark annuli, a positive
denominator regularization and smooth time tests. NPC's relative paired
kernel estimate controls the inner current; its true incoming-tail
argument controls the full outer passage. The jump square in S19 is
finite at every fixed stage and h by the relative derivative bounds
and the bounded posterior. Ordinary transport is removed by its
unit-Jacobian flow before the phase cutoff is removed, so no first
velocity moment is imposed on a stable tail. Bounded entropy Euler
derivatives and finite removal mass justify the receiving and time
regularizations. Alternatively the exact finite receiving secants give
the same inequality for a time-atomic termination measure.

Combining S3, S14 and S22 yields the structural native estimate

    int zeta(D_0+D_s)dt<=C_zeta alpha.               (S23)

There is no moving-native-feature reaction in S20--S23: the observed
populations are the original immutable colors themselves. S4 and S13
are what made their fine Brier small enough to pay the rough current.

## 7. Exact scope after this improvement

The current now uses one actual physical carrier, exact immutable
color measures, a common original projected row on their disjoint
live source supports, and a commuting future reference observer.
Its full-mark negative current is O(alpha), and it retains two
positive posterior jump energies. Full phase absolute Hessian and
Fisher estimates are available on that same observed carrier.

The observations in S11--S23 still have s comparable to the ACTUAL
implementation h. The second jump direction changes position by s w;
a direct macroscopic spatial shift through that direction has rate of
order s^sigma. Neither S14 nor its h factor has been proved at an
unrelated fixed macroscopic observation age. The bounds therefore do
not yet imply spatial communication, a uniform local diffusion model,
or the target Holder estimate. A new use of kinetic transport across
ages or another quantitative communication argument is still required.
