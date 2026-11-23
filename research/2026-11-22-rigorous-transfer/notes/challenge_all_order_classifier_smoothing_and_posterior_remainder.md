# All-order classifier smoothing and a literal posterior remainder test

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **ASR35**.
Status: **proved auxiliary interface; independent audit requested**.

An exact smooth live classifier has finite first jump variation even
when sigma>=1, because its derivatives vanish at every live source.
This extends the useful L1 fidelity part of SRA35 to every order
0<sigma<2. Its smoothed version has paid full PAIRED curvature,
material action and energy on the actual occupation. No first-variation
claim for that smoothed function is made at sigma>=1.

For the full kinetic observation, the small-mark Taylor remainder is
dominated by the SAME observed carrier divided by h. The new O(h alpha)
L1 fidelity therefore permits a signed test against the ACTUAL
receiving posterior. All receiver values and actual exit terms remain
explicit. This does not supply a uniform mesh or spatial communication.

## 1. Exact classifier, actual law, and provenance

Use the even IPB35 law, exact
**8de427d5326bea10958946dce12d203798c73ef0**, with actual physical and
auxiliary occupations n,a and m=n+a. BVO35, exact
**72ae0e9d9b54803536b6d2fecfb458e43e7f9c50**, gives

    a_tilde=sum_I(R_h^I)^*n_I=a+e_a,
    e_a>=0,    ||e_a||=h p_a.                         (A1)

Every held residual row is constant, even, and in [eta0,M] at all
marks. Physical motion is the full constant-c kinetic reference.
p_p and p_a denote true noncalendar physical and auxiliary exits.
Source values on virtual continuations are never used.

COL35,
`challenge_collapsed_physical_carrier_and_common_native_feature.md`,
exact **2fe65b2d223cddbe7a7cf99210bc10fcca835cdc**, independently audited
at **07a8f1523e9e55e565e4f871706a201cfc99f42e**, gives one original
feature G0 with full O(alpha) action on both own-height laws and two
fixed separated live bands. The exact saturation consequence was
identified by `/root/original_communication` and `/root/contact_envelope`.
Its complete source is SCP35-contact,
`contact_separated_label_posterior_and_two_direction_current.md`, exact
**b5c0031a012264a08b63ebb68981af038d1dc6cc**, Section 2.

Choose a smooth function psi on [0,1], constant zero on the upper live
G0 band and constant one on the lower live band, and put X=psi(G0).
Then 0<=X<=1 globally, and X equals the immutable entrance color at
EVERY live source. In particular

    YX=grad_v X=0                         at live sources,
    |Delta_w X|<=C|Delta_w G0|^2          for every receiver. (A2)

The second assertion is Taylor's theorem with psi'(G0(sender))=0
and a uniformly bounded psi''. It does not require the receiver to be
live or to have a lower feature bound. Hence the unit-row first variation

    J1_X(z)=int |X(z+(0,0,w))-X(z)|nu(dw)

is integrable on m and satisfies

    D_X:=int[|YX|+J1_X]dm=O(alpha).                    (A3)

The constant depends only on the fixed gap and the actual resource
constants. At each live source all increments of X have one sign,
so its paired absolute curvature is in fact J_X=J1_X. This is a
special property of the ORIGINAL live classifier. A generic smooth
function at sigma>=1 does not have finite J1.

Set E_*=D_X+p_p+p_a. In the legal native order all three terms are
O(alpha). The statements below retain E_* explicitly. They apply to
either live population or their fixed mixture, with the same X.

The source of the subcritical first-variation argument being extended
is SRA35,
`challenge_subcritical_reference_smoothing_and_full_action.md`, exact
**7bb36801d9c3e9dd3dbc42bdb0b8752a20781524**, audited at
**cfe6e89c6bf84b0a80438e5c1df66bfe1da115f8**. The relative kinetic
kernel derivatives are the already checked SKR28/Hou--Zhang input;
no new original rough-row kernel theorem is assumed.

## 2. L1 reference fidelity at every fixed multiple of the actual mesh

Let P_s be the full constant-c kinetic semigroup on spacetime:

    P_s H(t,x,v)=E H(t+s,x+s v+I_s,v+J_s).

Choose a bounded smooth extension H in [0,1] equal to X on the live
source region. It may differ from X at exterior receivers. Such a
difference is charged only to the actual true exit. Keep a calendar
margin tau>0 and let m_tau=m|{t<=T-tau}. For each fixed L>=1 and
0<s<=Lh<tau,

    int m_tau(dz) E_z|H(Z_s)-X(z)|<=C_L h E_*.        (A4)

The proof is SRA's actual-interval count. Stop X at the true guard
exit. A2--A3 permit its literal total-variation formula: continuous
velocity derivatives vanish at live sources and the compensated jump
formula there has absolutely integrable first increments. Its expected
variation is bounded by the integral of |YX|+c J1_X. Equivalently,
X is constant on the entire pre-exit path and any final value is the
actual complete receiving value. No small-jump drift is inserted.

For auxiliary starts use the exact physical-birth intensity a/h.
For physical occupation use exponential memorylessness and Fubini:
the future reference agrees with the same physical piece with weight
at least exp(-L), and every actual source integrand or the unique
physical exit is counted over at most s preceding starting times.
This proves A4 for both n_tau and a_tau. The calendar margin excludes
the completion edge T, and the bounded extension contributes at most
one at a genuine guard exit. Constants may depend on the FIXED L;
no estimate uniform as L tends to infinity is asserted.

For r=h^(1/sigma), h<=s<=2h, the checked relative kernel estimate is

    |D_x^(j_x)D_v^(j_v)p_s|
       <=C_j (h r)^(-j_x)r^(-j_v) p_s.               (A5)

It follows from the matching derivative upper and density lower
profiles of Hou--Zhang, arXiv:2410.18614v2, Theorem 1.1:
https://arxiv.org/html/2410.18614v2 .
Only the autonomous isotropic reference is used. Source-velocity
derivatives have the same r scale because they combine s D_x and D_v.

Subtract the numerical constant X(z) in the differentiated kernel.
For every nonzero fixed derivative order, A4--A5 give

    int |D_x^(j_x)D_v^(j_v)P_sH|dm_tau
       <=C_j h E_* (h r)^(-j_x)r^(-j_v).             (A6)

No derivative of that subtracted constant is taken. In particular
the ABSOLUTE second derivatives obey

    int[r^(sigma+2)|D_x^2P_sH|+r^2|D_xD_vP_sH|
                         +r^(2-sigma)|D_v^2P_sH|]dm_tau
                                                       <=C E_*. (A7)

These L1 estimates now hold at every sigma. The smallness comes from
the original exact live classifier, not from an unproved L1 estimate
for a generic exponential feature at sigma>=1.

## 3. Full outer resolvent domination at every order

COL35 Section 2 proves the upper constant-row estimate

    R_h^I(w)<=C h |w|^(-d-sigma),    w!=0.             (A8)

The matching lower bound needed here follows from the same stable-floor
decomposition: the remaining constant even process stays within L
u^(1/sigma) with a structural positive probability, and convolution
with the isotropic floor gives

    p_u^I(w)>=c u/(u^(1/sigma)+|w|)^(d+sigma).

Integrate u in [h,2h]. Thus R_h^I>=c r^(-d) on |w|<=2r and
R_h^I(w)>=c h |w|^(-d-sigma) on |w|>r. Constants may change with the
fixed factor 2. There is no need to use a power formula near the origin;
the bounded, logarithmic, and power-singular resolvent cases all work.

For nu_r=1_(|w|>r)nu this proves

    nu_r<=C h^(-1)R_h^I,
    R_h^I*nu_r<=C h^(-1)R_h^I.                       (A9)

For the convolution bound, on |y|<=2r its left side is at most
r^(-d-sigma) because R_h^I has mass one. This is bounded by its right
side using the local lower bound. On |y|>2r split |w|<=|y|/2 and its
complement. In the first part A8 bounds R_h^I(y-w) by
C h |y|^(-d-sigma), and nu_r has mass C/h. In the second part the
tail density is bounded by C |y|^(-d-sigma), and R_h^I has mass one.
The outer lower bound proves A9. Every full mark is retained.

Apply A9 before summing the actual held-index occupations in A1.
All these velocity operators preserve calendar and position. Therefore

    m_tau*nu_r <=(C/h)(a_tau+e_(a,tau)).              (A10)

The explicit positive error has mass at most h p_a and is used only
against bounded tests. A10 does not assign a source to its states.

## 4. Full paired action of one specified smooth field

For h<=s<=2h let f_s=P_sH. At a fixed source z and |w|<=r, A5 and local
logarithmic kernel comparison yield

    |delta_w^2 f_s(z)|
       <=C(|w|/r)^2 E_z|H(Z_s)-X(z)|,
    |Delta_w f_s(z)|
       <=C(|w|/r) E_z|H(Z_s)-X(z)|.                 (A11)

These inequalities use the SAME numerical source value X(z), even at
the intermediate translated kernels. The first estimate integrates
against nu at every sigma<2. For the energy, square the second estimate
and use that the expectation on its right is at most one. A4 then
pays the inner paired curvature and energy by C E_*.

For |w|>r write e_s=|f_s-X|. The literal receiving bounds are

    |delta_w^2 f_s|<=|delta_w^2 X|+e_s(z+w)+e_s(z-w)+2e_s(z),
    |Delta_w f_s|^2<=3|Delta_w X|+3e_s(z+w)+3e_s(z).

The original terms are paid by A3. The sender errors are paid by A4
times nu_r(total)=C/h. The receiver errors are paid by A10 and A4 on
a_tau, plus the bounded mass h p_a. Consequently

    int[J_(f_s)+Gamma_1(f_s)]dm_tau<=C E_*            (A12)

for every sigma in (0,2). This retains both receiving signs and the
complete outer tail. It does not assert J1_(f_s)<infinity at sigma>=1.

Choose one nonnegative smooth theta supported in (1,2), with integral
one, and define

    g_h=int_1^2 theta(u)P_(hu)H du.                   (A13)

All preceding derivative, curvature and energy bounds pass to g_h by
triangle or Jensen inequalities. Also

    int|g_h-X|dm_tau<=C h E_*.

Because the full spacetime reference semigroup commutes with its
generator, integration by parts in the smooth age gives

    A_c g_h=-(1/h)int_1^2 theta'(u)P_(hu)H du.

Subtract X(z), use integral theta'=0, and apply A4. Combining with
|L_c g_h|<=c J_(g_h) proves

    int[|Yg_h|+J_(g_h)+Gamma_1(g_h)]dm_tau<=C E_*.   (A14)

Thus the original-coordinate full action of this one smooth field is
paid on the SAME actual operational carrier at all fractional orders.
The mesh is still selected after the classical stage; these statements
do not give a uniform lower bound on that mesh.

## 5. Actual receiving posterior and a full kinetic Taylor remainder

Let mu be any positive submeasure of m_tau, with retained finite latent
indices if desired, and let h<=s<=2h. Write K=P_s for the full kinetic
observation, u=K^*mu, b=K^*(X mu), and pi=b/u. Since X is the exact
binary source label, this is the ACTUAL same-prior label posterior.
Jensen and A4 give the direct receiving L1 estimate

    int u |pi-H(receiver)|<=C h E_*.                 (A15)

There is no replacement of that posterior by an unrelated feature.
With the larger fixed calendar margin 4h<tau, the Markov property and
A4 at ages at most 4h also give

    int u |g_h-pi|<=C h E_*.                         (A16)

Indeed, compare g_h(Z_s) first with H(Z_s), insert the numerical X(z),
and use reference increments from ages s to s+uh. Both terms are
bounded by A4. This uses only a fixed larger L, not a coarse observer.

Let q(z,w) be any even source row in a fixed bounded interval, with
all retained latent information permitted. For 0<delta<=1 define

    A_delta(z)=(1/2)int_(|w|<=delta r) w tensor w q(z,w)nu(dw),
    Q_delta=K^*(A_delta mu),
    D_(s,j)=s partial_(x_j)+partial_(v_j).

A source velocity shift becomes receiver direction D_s w=(s w,w).
Kernel Taylor expansion gives the EXACT distribution identity

    K^* L_small^*(q mu)
       =sum_ij D_(s,i)D_(s,j)(Q_delta)_ij+R_delta.    (A17)

Relative fourth derivatives and their bounded local translations give
the SAME-CARRIER remainder estimate

    |R_delta|<=C delta^(4-sigma) h^(-1) u.            (A18)

There is no Gaussian carrier replacement in A18. The fourth-order
remainder is bounded at each source by
C |w|^4 r^(-4) k_s(z,y); integrate |w|<=delta r and then mu.
Odd Taylor terms cancel by the actual source evenness.

Testing A17 against the ORIGINAL receiving extension H gives

    <R_delta,H>
       =int[L_small^q(P_sH)-A_delta:D_v^2(P_sH)]dmu.  (A19)

The derivative on the right is the STARTING velocity derivative.
It is exactly the pullback of D_s on the receiver, so no orientation
change is hidden. The first term is bounded by the full paired action
A12. The second is bounded by A6 times
||A_delta||<=C(delta r)^(2-sigma). Hence

    |<R_delta,H>|<=C[1+delta^(2-sigma)]E_*.

Now use A18 and A15, on their literal common carrier, to obtain

    |<R_delta,pi-H>|
                         <=C delta^(4-sigma)E_*,
    |<R_delta,pi>|<=C[1+delta^(2-sigma)+delta^(4-sigma)]E_*.
                                                        (A20)

The same statement holds with pi^2 in place of pi. Apply the argument
to H^2 and use |pi^2-H^2|<=2|pi-H|. Its source classifier is still X,
since X^2=X live; its native first variation is bounded by 2J1_X.
The statements also hold separately for a retained binary source
subpopulation, since its observed carrier is bounded by u.

For the COMBINED Brier entropy remainder there is a sharper direct
identity, already implicit in NPC/SCP's frozen-feature calculation:
the zero-mass kernel remainder is tested by (X(z)-pi(y))^2. Therefore

    |<R_delta_total,pi^2>-2<R_delta_color1,pi>|
       <=C delta^(4-sigma) B_s/h,
    B_s=int u pi(1-pi)<=C h E_*.                     (A21)

Thus this combined remainder costs C delta^(4-sigma)E_* directly.
A20 is a separate literal posterior test, not merely the combined
entropy cancellation. Neither estimate drops a full large-mark
current; A17--A21 concern only the specified small-mark expansion.

## 6. Exact remaining limitation

In the native regime E_*=O(alpha), A6--A7, A12--A14 and A20 are
O(alpha), while A4, A15 and A16 are O(h alpha). The bounds use the
actual complete law, its exact classifier, its own receiving posterior,
and its honest terminal corrections. They are valid for every
0<sigma<2 with even original and held rows.

The observer age remains comparable to the actual h. The auxiliary
law may require h far smaller than any prescribed function of alpha
from its current implementation proof. These estimates do not propagate
the small posterior uncertainty to a fixed positive observation age,
identify a local adjoint equation after discarding the retained jump
current, or force spatial communication. The unrestricted target is
still open.

