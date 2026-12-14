# Completing the native features to a simplex at a paid history cost

Date: 24 November 2026 UTC. Author: `/root`.
Identifier: **SPC38**, version 1.
Status: written proof of an auxiliary variational/history reduction. The
enhanced stable reserve for the completed objective is UNPROVED. No new
regularity sector and no target resolution are claimed.

## 1. Exact inputs and scope

All quantities below live on ONE conservative actual common law with finite
constant mass M. Work first at a fixed classical native stage, on a fixed
positive-age Gaussian band and a common finite symmetric mark annulus.
Keep the full receiving values when taking the existing annular limit.

The two original fields satisfy 0<=v_i<=1, v_0 v_1=0 and

    A_q v_i >= -F(t)+delta_v J_i+rho_v B_i,   i=0,1,       (1.1)

with A_q=Y+L_q, Y1=L_q1=0 and the original even row box a<=q<=b.
These are VSL37's actual powered-cap constraints, not extra PDE hypotheses.
VSL37 source: `../../2026-11-23-selected-repair/notes/potential_powered_cap_source_law_and_chain_birth.md`,
blob `2e9f66627ea66e4c359768e9340fdaa44491b746`.
The pooled action ledger is PTO37 v2,
`challenge_price_transport_and_pooled_native_action.md`,
blob `9d9658fc62b7ef59c2feadd6a1236d3d38b14f60`.
The one-slot quadratic envelope is QSE37, blob
`ffc8eb9089f566b50757e9585d72eb0c371b3139`; its selector interface is
QSL37, blob `6a6785bc7c7751d3f270abc2f932e53d56fc5a68`.
These sources are in the same preceding window's `notes/` directory.

The reduction can be stated directly assuming only the history bounds

    sup_t int (1-v_0-v_1) dmu_t <= G_* ,
    int int (|A_qv_0|+|A_qv_1|) dmu_t dt <= L_A,
    int int [Gamma_q(v_0)+Gamma_q(v_1)] dmu_t dt <= L_E, (1.2)

where Gamma_q(v)=int q(z,w)|v(z+Lw)-v(z)|^2 nu_sigma(dw).
For the native source-feasible class, PTO/VSL give these quantities in
terms of the honest entrance defects and D_F=M int F; no old optimizer
is substituted. For example L_A<=e_0+4D_F. A square entrance defect
e_sq=M-int(v_0^2+v_1^2)dmu_s satisfies e_sq<=2e_0, and the direct
square rule gives L_E<=e_sq+2D_F. The same statements apply to distinct
cohort entrances after their actual contributions have been added.

## 2. The completed fields and exact action/energy bounds

Define a THIRD actual field on the entire phase space by

    v_2=1-v_0-v_1.                                    (2.1)

Then v_i>=0 and sum_{i=0}^2 v_i=1. It is a smooth bounded classical
field at the fixed native stage; it equals one outside the two original
active supports. Its true exterior value is retained. It is not an
artificial colored source mass and receives NO independent source
constraint. Original disjointness remains a property of v_0,v_1 only.

Linearity and A_q1=0 give exactly

    A_qv_2=-A_qv_0-A_qv_1,
    Gamma_q(v_2)<=2 Gamma_q(v_0)+2 Gamma_q(v_1).        (2.2)

The energy estimate is pointwise before integrating ANY mark: apply
|a+b|^2<=2a^2+2b^2 to the two true receiving increments. Hence all
three action and energy histories satisfy

    int int sum_i |A_qv_i| <= 2 L_A,
    int int sum_i Gamma_q(v_i) <= 3 L_E.              (2.3)

No first-order absolute jump variation or derivative of a square root
appears. In particular this reduction retains every stable order 0<sigma<2.

## 3. The new objective, baseline and endpoints

Let K=K_Gamma, P=K*mu, 0<p<=1/4, m=2/p, k>=1 and c=(k+1)/k.
For any one bounded field v>=0 set

    Q_k(v;mu)=c inf_{s>=0}{int P^(1-p)[K*(s^m mu)]^p
                                  +k int(v-s)^2 dmu}.

Use the NEW three-slot objective and its actual baseline

    Q^(3)=sum_{i=0}^2 Q_k(v_i;mu),
    U^(3)=int sum_{i=0}^2 v_i^2 dmu,
    Z^(3)=Q^(3)-U^(3).                               (3.1)

Write Q^(2),U^(2),Z^(2) for the SAME PRIOR's two old slots, regardless
of which selector generated that prior. These are value comparisons,
not equalities of optimized laws. Conditional Jensen gives Q_k(v)>=int v^2.
Testing the source infimum with s=0 gives Q_k(v)<=(k+1)int v^2.
Therefore, with G=int v_2 dmu,

    0 <= Z^(3)-Z^(2)
       =Q_k(v_2)-int v_2^2 dmu <= k int v_2^2 dmu <= kG. (3.2)

The exact baseline identity, using v_0v_1=0, is

    M-U^(3)=2 int v_2(v_0+v_1)dmu <= 2G.             (3.3)

Thus every same-law coarse LOWER gap for the original two slots is
retained, while the fine UPPER gap incurs at most kG_*. In particular
this does not add a macroscopic baseline or a noise-independent floor.
If G_*=O(H^(-1))+e_0, the extra endpoint cost is O(k/H)+k e_0.
The entrance defects must be chosen with this k factor retained.

## 4. Actual Euler test and complete current

For each nonzero slot let its canonical optimum s_i satisfy

    R_i=K(s_i^m mu)/P,
    B_i^obs=K(R_i^(p-1)), J_i^obs=K(R_i^p),
    s_i+(B_i^obs/k)s_i^(m-1)=v_i,
    pi_i=2(k+1)(v_i-s_i),
    Psi_i=c[(1-p)J_i^obs+p s_i^m B_i^obs+k(v_i-s_i)^2]. (4.1)

There is no notational identification of B_i^obs with the original
chain birth B_i in (1.1). The one-slot QSE identity gives

    g_i=Psi_i-v_i^2>=0, int g_i dmu=Q_k(v_i)-int v_i^2.

Since 0<=s_i<=v_i and sum_i v_i^2<=1,

    0<=sum_i Psi_i<=c(3+k),
    0<=pi_i<=2(k+1)v_i.                              (4.2)

The canonical continuation of an absent slot is Psi_i=(k+1)v_i^2,
pi_i=2(k+1)v_i in its off-support Euler formula. On the actual sending
support where that slot vanishes, v_i=0 and pi_i=0. An absent third
slot therefore needs no fictitious positive colored density or cohort.

For a true oriented receiver z+Lw define

    P_i(z,w)=Psi_i(z+Lw)-Psi_i(z)-pi_i(z)[v_i(z+Lw)-v_i(z)].

Exactly as in QSE, P_i/c is the old power completion plus
k|Delta(v_i-s_i)|^2. Its literal Gaussian covariance derivative is
the corresponding one-slot Fisher derivative. Sum those three
derivatives ONCE; no extra covariance term is created by the infimum
or by (2.1). Denote this sum by Copy^(3) and the full physical sum
int q sum_i P_i dmu dnu by P^(3). On the finite annulus the envelope
and square chain rules yield exactly

    dZ^(3)/dt = P^(3)+Copy^(3)
          +int sum_i (pi_i-2v_i)A_qv_i dmu
          -int sum_i Gamma_q(v_i)dmu.                (4.3)

Whenever an infinite-mark passage is used, (4.3) is understood via
that same combined finite-annulus identity; no separately divergent
gain or loss is assigned a value.

## 5. The new material cost is paid on the original law

Set d_i=pi_i-2v_i. For k>=1, (4.2) gives |d_i|<=2k v_i.
Using (2.2),

    sum_i d_i A_qv_i
       =(d_0-d_2)A_qv_0+(d_1-d_2)A_qv_1.            (5.1)

Since v_i+v_2<=1 for i=0,1, |d_i-d_2|<=2k. Consequently

    int int |sum_i d_i A_qv_i| <=2k L_A.             (5.2)

Together with (2.3), the complete nonphysical debit in the gap
history, apart from the literal covariance copy, is at most

    2k L_A+3L_E.                                    (5.3)

If a proposed physical comparison additionally spends C_0 k times
the TOTAL three-slot native energy, its entire additional paid cost
is at most 3 C_0 k L_E. This is the SAME ledger, with coefficients
added; it is not an independent duplicate resource.

## 6. Selector construction interface and its limits

To seek a new current inequality on an optimizer, the row must maximize
the new raw test delta_w^2(sum_{i=0}^2 Psi_i), under exactly (1.1).
It is not asserted that QSL's previous two-slot optimizer also does so.

At a fixed finite annulus this new raw test satisfies the bounded-test
interface of QSL: each independent source infimum is strictly convex,
has the same canonical source equation, and has QSL's weak-prior
continuity and zero-slot Euler continuation. A finite sum preserves
those properties. The third field's lack of compact support does not
invalidate the tight-prior argument: it is bounded and continuous;
the quadratic integrand is bounded; the Gaussian tail Holder bound
used in QSL applies to every colored measure s_i^m mu<=mu. Any
nonzero third slot has positive colored mass on SOME compact by
tightness, supplying the same fixed-slot Gaussian lower bound.
When its colored mass tends to zero the bounded zero-slot continuation
is used. No uniform positive third-slot mass is assumed.

The constraints and their strict original reference do not change.
Only one original cap constraint is active at a phase, so the finite
annular SLO/QSL construction applies to this bounded three-slot test.
Its history again satisfies (1.1), hence (1.2). All required limiting
orders of that construction remain; a complete new small-mark estimate
is still needed for any claimed uniform full-current conclusion.

## 7. What has and has not been gained

The third slot removes a genuinely missing feature: an originally gray
source is now represented by its true complement. This reduction costs
O(k/H), including material action, energy and endpoints, on the native
source-feasible history. It is compatible with the conditional QPW
choice k=p^(-a), H=p^(-b), a<b.

The decisive remaining premise is a full physical comparison for this
NEW objective, for example

    P^(3)+C_0 k E^(3)
      >=a_0(pk)^(sigma/2) kappa^(sigma-2) V^(3)
                                  -C_1 p kappa^sigma M, (7.1)

with uniform structural constants and the same literal copy Fisher
V^(3). Equation (7.1) is NOT proved here. Simplex completion alone
does not give pointwise material-price coverage: when outputs of two
slots are near one but a source has v_0=v_2=1/2, both prices can be
very small. Those sources have small response rather than the earlier
high-response obstruction, but a valid allocation must prove that
distinction with the actual Fisher/current weights.

Next executable test: prove a finite-shift reserve first for an exact
binary partition, then retain a quantitative low-response/high-response
split for the three soft simplex amplitudes. A counterexample must keep
the third receiving slot and the whole stable tail.
