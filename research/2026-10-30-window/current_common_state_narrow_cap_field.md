# A common state row with a sharp field and full curvature/source budgets

Date: 2026-10-30. Author: /root/sharp_current.
Status: new auxiliary construction, author reconstructed; independent
audit requested. The exact unrestricted target remains open.

This sharpens CSO's common-row cap construction. Move the two cap levels
within O(alpha) of one half and soften the row at alpha^2. Both cap
compensators then have total O(alpha) mass on the SAME mixed law. Their
normalized difference is one continuous field with the original exact
anchors, a 1+O(alpha) sharp modulus, and GLOBAL paid source, energy and
absolute velocity curvature. The row never observes the initial tag.

## NCF1. Full ancient inputs and the explicit common row

Use the exact STF/STE/MRP ancient sharp field U_alpha in reflected
forward convention, both original normalized anchors, and the prescribed
initial tagged common-receiver probability. Retain the initial bit I,
positive tag masses, a fixed beta moment and

    E|U_alpha(0,Z0)-I|<=C alpha,
    0<alpha<=min(1/4,beta/8),       0<beta<min(1,sigma).

Write F=clip_[0,1]U_alpha and define

    kappa=1/2-alpha,        gamma=1-2F,
    m=(lambda+Lambda)/2,   a=Lambda/2,
    eta(t)=(1+t)^(-1),     m0(w)=min(1,|w|^2),
    H(r)=max(-1,min(1,r)).

The ONE deterministic state multiplier is

    q_alpha(t,z,w)=m-a H(gamma(t,z)D_w U_alpha(t,z)
                                 /(alpha^2 eta(t)m0(w))).       (NCF1.1)

It is independent of I, increment-even, continuous in (t,z) for each
nonzero mark, and lies in

    lambda/2<=q_alpha<=Lambda+lambda/2.                          (NCF1.2)

For a scalar u put

    c0(u)=min(u,kappa),       c1(u)=min(1-u,kappa),
    g_alpha(u)=[c0(u)-c1(u)+kappa]/(2kappa),
    G_alpha(t,z)=g_alpha(U_alpha(t,z)),
    B_alpha(t,z)=clip_[0,1]G_alpha(t,z).                         (NCF1.3)

There exists one conservative actual law Q_alpha on [0,infinity),
from the unchanged initial tagged probability, with the EXACT row
(NCF1.1), transport X'=V, no continuous velocity covariance and zero
symmetric-truncation drift. No uniqueness or Markov-selection theorem
is asserted.

Let

    D_alpha(T)=alpha[1+log(2+T)](2+T)^(alpha/sigma).

On this SAME law, for every T>=0,

    E int_0^T int |D_w G_alpha(t,Z_t)|nu(dw)dt <=C D_alpha(T),
    E TV(S^G;[0,T])<=C D_alpha(T),
    E TV(S^G;[0,T])^2<=C[D_alpha(T)+D_alpha(T)^2],              (NCF1.4)

where `G_alpha(t,Z_t)=G_alpha(0,Z0)+M^G_t+S^G_t`, M^G is a true
square-integrable martingale with M^G_0=0, and S^G is continuous
predictable BV. Its martingale bracket and unclipped jump energy are
at most C[D_alpha(T)+D_alpha(T)^2]. The clipped common field has

    sup_(theta<=T) E|B_alpha(theta,Z_theta)-I|
       +E TV(S^B;[0,T])
       +E int_0^T Gamma_(q_alpha) B_alpha(t,Z_t)dt
                                               <=C D_alpha(T), (NCF1.5)

with the supremum over ALL bounded stopping times. Constants are
independent of T and alpha in the displayed range.

## NCF2. The transformed field is still sharp to the required order

The function g_alpha is continuous and nondecreasing. It equals

    u/(2kappa),                         u<=kappa,
    1/2,                               kappa<=u<=1-kappa,
    1-(1-u)/(2kappa),                   u>=1-kappa.

Its global Lipschitz constant is

    1/(2kappa)=1/(1-2alpha)<=1+4alpha.

It fixes zero and one EXACTLY. Consequently G_alpha has the original
unit-separated anchor values and the SAME initial near-bit law up to
a structural factor. Its same-time modulus is at most

    (1+4alpha)d_k(z,z')^alpha,                                (NCF2.1)

and its spacetime modulus has the same 1+O(alpha) form by STE. This
is exactly the precision needed by OLU's spatial classifier. No fixed
factor larger than one was substituted for 1+O(alpha).

For u in [0,1], direct inspection gives |g_alpha(u)-u|<=alpha.
Outside that interval both clipping maps agree. In particular,

    |B_alpha-F|<=alpha,                                      (NCF2.2)
    dist(g_alpha(u),[0,1])=dist(u,[0,1])/(2kappa).

AHB therefore supplies the new-law maximal overshoot estimate

    ||sup_(t<=T)dist(G_alpha(t,Z_t),[0,1])||_2
                                                <=C D_alpha(T). (NCF2.3)

## NCF3. Two simultaneous cap supermartingales

Write e_i=1-2i, Y_i=i+e_i U_alpha and C_i=min(Y_i,kappa).
On the active part Y_i<=kappa,

    e_i gamma>=1-2kappa=2alpha.                              (NCF3.1)

Let x=e_i D_w U_alpha, g=e_i gamma and
delta=alpha^2 eta(t)m0(w). For every original row k in [lambda,Lambda],

    e_i(q_alpha-k)D_w U_alpha
       <=[(Lambda-lambda)/2]|x|-a |x|min(g|x|/delta,1)
       <=-(lambda/2)|x|+a delta/(4g)
       <=-(lambda/2)|D_w U_alpha|+(a/8)alpha eta(t)m0(w). (NCF3.2)

The paired generator adds a factor one half. Define

    c_*=(a/16)int m0(w)nu(dw),
    s_alpha(t)=c_* alpha log(1+t).

Start from MRP's original law and change its row to q_alpha only on
an even finite annulus E_n. The finite positive likelihood gives an
equivalent actual law with the stable bounds (NCF1.2). The exact
unclipped field drift is the finite-annulus expression in (NCF3.2).
Tanaka's formula for the concave cap therefore gives, for BOTH i,

    C_i(t)=C_i(0)+N_i(t)+s_alpha(t)-A_i(t),             (NCF3.3)

where A_i is continuous, predictable and increasing. The cap's left
slope may be chosen one at its kink; (NCF3.1) holds there too. Its
jump and continuous-martingale concavity corrections are nonpositive
and enter A_i with positive sign. Thus there is no boundary indicator
gap in the algebra.

All finite-horizon localized expectations are paid directly by the
new-law stable moments and deterministic ancient range, not by a
likelihood norm. The likelihood constants may depend on n.

## NCF4. Each full capped curvature is paid

At a fixed state let s_i be the cap's predictable slope, in [0,1].
For a velocity mark w let J_i(w)>=0 be the PAIRED concavity gap, so

    D_w C_i=e_i s_i D_w U_alpha-J_i(w).

The jump concavity compensator in A_i has density
`(1/2)int q_n(w)J_i(w)nu(dw)`. Therefore (NCF3.2) and q_n>=lambda/2
give the measure inequality

    dA_i >=(lambda/4)int_(E_n)
                           [s_i|D_w U_alpha|+J_i(w)]nu(dw)dt
           >=(lambda/4)int_(E_n)|D_w C_i|nu(dw)dt.       (NCF4.1)

The FIRST line uses only the original active curvature where the cap
has nonzero slope and the favorable concavity gap everywhere. Unlike
an indicator-only curvature estimate, its final integrand is continuous
in the field values even at the cap threshold.

Since G_alpha=(C0-C1+kappa)/(2kappa), it follows that

    d(A0+A1) >=(lambda kappa/2)
                         int_(E_n)|D_w G_alpha|nu(dw)dt. (NCF4.2)

This restores global curvature of the transformed common field,
including paths that have left their initial near-bit branch.

## NCF5. Both compensators are small without selecting a tag

The key endpoint identity uses their SUM. For every real u,

    kappa-dist(u,[0,1])<=c0(u)+c1(u)<=2kappa,
    |c0(u)+c1(u)-kappa|<=|u-i|       for each i in {0,1}. (NCF5.1)

The initial sum is therefore within O(alpha) of kappa in expectation.
Adding (NCF3.3), taking expectations and using AHB's new-law overshoot
bound gives

    E[A0(T)+A1(T)]
       =E[C0(0)+C1(0)]-E[C0(T)+C1(T)]+2s_alpha(T)
       <=C alpha+EO_T+2s_alpha(T)
       <=C D_alpha(T).                                  (NCF5.2)

Each A_i is nonnegative, so BOTH are paid on the entire mixed law.
No separate wrong-tag source estimate or optional-stopping assertion
was needed to obtain this fact.

Set A=A0+A1 and Y=C0+C1-kappa-2s_alpha. Then
`Y=Y0+N-A`, with upper bound kappa and lower bound
`-O_T-2s_alpha(T)` on [0,T]. Integration by parts in A Y at bounded
localizations, followed by Cauchy--Schwarz, gives

    EA_T^2/2<=kappa EA_T+E[A_T(O_T+2s_alpha(T))],

and hence

    EA_T^2<=C[D_alpha(T)+D_alpha(T)^2].                 (NCF5.3)

Fatou removes the localizations. In particular all needed finite-
horizon martingales can be promoted to true square-integrable ones
using the phase-growth envelope and these L2 bounds.

## NCF6. Exact row identification and passage to full marks

For a compact smooth phase test, the generator with q_alpha is
continuous in the base state by dominated convergence: the centered
test difference is bounded by C m0(w), while q_alpha is continuous
at each nonzero mark. The omitted E_n^c generator tends to zero
uniformly in state, tag and old row. Stable path/control compactness
therefore identifies the prescribed q_alpha itself in a subsequential
actual limit, as in CER/CSO.

Both capped supermartingales pass by continuity and the common moment
envelopes. For each fixed annulus E_m, (NCF4.1) says that

    C_i-s_alpha+(lambda/4)int_0^.int_(E_m)|D_w C_i|nu(dw)dt

is a supermartingale along every sufficiently advanced approximation.
The curvature integrand is continuous and the annulus finite. Its
passage follows by the same compact localization and uniform
integrability argument as TSC. Local Doob--Meyer gives limiting
continuous A_i. Uniqueness of the predictable decomposition retains
the curvature domination. Increase m to obtain full-mark (NCF4.1)
and (NCF4.2), with a possible additional nonnegative limiting drift.

The expectation estimates (NCF5.2)--(NCF5.3) hold on the limiting law
directly from its decompositions and its own overshoot bound. Finally
use AHB's diagonal finite-horizon construction. The deterministic
q_alpha is the same formula on every horizon, so it remains identified
on one global actual law. Neither initial consistency of finite-
horizon solutions nor uniqueness of their martingale problems is
required.

## NCF7. A common BV-source field and all stopping times

Subtracting the two limiting cap identities cancels s_alpha EXACTLY:

    G_alpha(t,Z_t)=G_alpha(0,Z0)
          +[N0(t)-N1(t)]/(2kappa)+[A1(t)-A0(t)]/(2kappa). (NCF7.1)

Thus its source S^G is continuous predictable BV with
`TV(S^G)<=A/(2kappa)`. Equations (NCF5.2)--(NCF5.3) prove the source
claims in (NCF1.4); (NCF4.2) proves its full curvature claim.
The corrected common field is a true square-integrable martingale
on each finite horizon by (NCF5.3) and the field moment envelope.

For a stopping time theta<=T, optional sampling with the initially
measurable bit retained gives

    E|B_alpha(theta,Z_theta)-I|
       <=E|G_alpha(0,Z0)-I|+E TV(S^G)+E O_T^G
       <=C D_alpha(T).                                  (NCF7.2)

Clipping G_alpha adds two convexity compensators. Their expected total
mass is bounded by the terminal overshoot plus twice the original
source variation. Thus `E TV(S^B)<=C D_alpha(T)`. Square the
[0,1]-valued clipped TAG DEFICIT `I+(1-2I)B_alpha`, whose jump energy
equals that of B_alpha. Its terminal square is at most its terminal
deficit, and its initial square is nonnegative. Ito's identity therefore
bounds its jump energy by that terminal deficit and twice its source
variation. This proves (NCF1.5).

Finally,

    E|G_alpha(T,Z_T)-I|^2<=C[D_alpha(T)+D_alpha(T)^2],

using its clipped deficit and maximal squared overshoot. Subtracting
S^G and using (NCF5.3) bounds the corrected martingale's terminal
square about I by the same quantity; its bracket and unclipped
field jump energy satisfy the assertion following (NCF1.4).
No continuous martingale part of a merely continuous field was
discarded.

## NCF8. Exact gain and remaining target obligation

For each fixed T all source, curvature, optional-deficit and energy
budgets are O(alpha). The field has exact anchor values, sharp modulus
1+O(alpha), and one explicit deterministic continuous state row common
to both populations BEFORE any alpha limit. Original finite-channel
capped receiver estimates therefore follow directly from (NCF7.2),
and OLU's spatial classifier applies with structural constants.

The full curvature also gives small action on G_alpha for any bounded
even comparison row c(w):

    E int_0^T |(L_(q_alpha)-L_c)G_alpha(t,Z_t)|dt
                                                <=C D_alpha(T).

This still does not identify the forward generator on arbitrary
smooth tests or show that a scalar law preserves the bit. The explicit
q_alpha retains its nonlinear dependence on the ORIGINAL field's
second differences at all marks. Markov uniqueness, a scalar forward
defect estimate, and an upper bound for the mixed coefficient current
remain unproved. No unrestricted Holder theorem is claimed.

Dependencies: CSO's common-row cap idea in
`scalar_common_state_optional_deficit.md` (original frozen version
3e817826d72fc72a7489edf084f67e882c2d349e); MRP's original field law;
CER's continuous-generator passage; TSC's finite-annulus and
supermartingale interfaces; AHB and its independent audit for the
explicit all-horizon envelope. NCF3--7 supply the new narrow-cap source,
full transformed-curvature and global-BV arguments.
