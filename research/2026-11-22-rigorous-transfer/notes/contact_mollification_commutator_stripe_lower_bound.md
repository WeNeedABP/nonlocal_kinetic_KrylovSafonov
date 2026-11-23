# A sharp spatial mollification loss for genuine contact lifts

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **MCS35-contact**.
Status: **written auxiliary obstruction; independent audit requested**.
This is not a target counterexample. It quantifies the exact native-field
pairing which is not controlled by the positive contact stress or the paid
contact curvature/material derivative. The full original source fails away
from contacts in the example.

## 1. Inputs and statement

Use the exact periodic construction and Schur-complement proof in
`challenge_contact_source_periodic_stripe_diagnostic.md`, version
`5e725280243de5c1231d067dda214b3901bbbec3`, independently reviewed in
`../audits/contact_audit_periodic_stripe_source_diagnostic.md`, version
`ce169aac463d5158cb056ba740e41f7fbd8b92a7`.
Use the positive stress identity in
`contact_positive_stress_and_original_row_current.md`, version
`e7b1b3e8f7b97a8f38760bfdf7058e213dcbae7f`.

Work in d=1 on a fixed compact time interval. Let Q(r)=q(r) Qbar(r),
where Qbar is a fixed smooth positive definite transported matrix and
0<q(r)<=q_f<=1. No lower bound for q is needed in the geometric estimates.
Let

    G_L(x,v)=exp[-(1-cos(2 pi x/L))/4],
    m=(1/(2 pi)) int_0^(2 pi) exp[-(1-cos theta)/4] dtheta.

Then 0<m<1. Let U_L be the upper full-phase envelope for Q and G_L.
Choose ANY measurable genuine contact representation kappa_(r,z) with
barycenter z. For a fixed nonnegative smooth compactly supported sender
w(r,x,v), of mass M>0, put

    mu_L(dr,dy)=dr dz w(r,z) kappa_(r,z)(dy).

Let S_L be its positive segment stress, so

    mu_L-w dr dz = partial_a partial_b (S_L)_(ab).

Then

    trace |S_L|(all space-time) <= C M L^2,             (M1)

but

    int S_L : D_z^2 G_L --> (1-m) M >0.               (M2)

For spatial mollification at ANY scale epsilon=epsilon(L) with
epsilon/L --> infinity,

    int |G_L^epsilon-G_L| dmu_L --> (1-m) M,            (M3)
    |int S_L : D_z^2 G_L^epsilon|
       <= C M (L/epsilon)^2 -->0.                     (M4)

Thus a mollification which makes the stress pairing small can erase a
fixed amount of the own feature on the actual contact lift. The loss does
not follow from the small contact displacement, even after full contact
velocity curvature and contact material derivative are also paid.

## 2. Every active contact is within one spatial period

Write Q=[[a,b],[b,c]] and e=a-b^2/c. The cited exact Schur formula is

    U_L(x,v)=(e/2)x^2-conv_x[(e/2)x^2-G_L(x)].

It is independent of v. Every scalar genuine contact x_i has

    |G_L'(x_i)|<=e L/2,
    0<=1-G_L(x_i)<=e L^2/8.                           (M5)

For all contacts in one active representation the scalar supporting
slope p is common and satisfies p=e x_i-G_L'(x_i). Consequently all
x_i lie in [p/e-L/2,p/e+L/2]. Their barycenter x is in the same interval,
so |x_i-x|<=L for EVERY contact, regardless of its weight.

The strict quadratic in the Schur coordinate zeta=v+(b/c)x has zero
Jensen defect in an active representation. Therefore all its contacts
have the same zeta, and

    v_i-v=-(b/c)(x_i-x),    |y_i-z|<=C L.             (M6)

The fixed compact time interval bounds b/c independently of q. In
particular all contact and segment points over the support of w lie in
one fixed compact phase region when L<=1.

The explicit stress is

    S_L=int w(r,z) dr dz kappa_(r,z)(dy)
            int_0^1 (1-a)(y-z) tensor (y-z)
                         delta_(z+a(y-z)) da.

It is positive semidefinite, with trace mass one half of the contact
variance. Equation M6 proves M1. Equivalently the exact deficit identity
and 1-U_L<=e L^2/8 give the same estimate.

## 3. The native pairing has a nonzero limit

Equation M5 and e<=C q_f give

    int G_L dmu_L=M+O(q_f L^2 M).                     (M7)

The periodic function G_L-m has a primitive bounded by C L. Integration
by parts in x against w gives

    int G_L w dr dz=m M+O(L ||partial_x w||_L1).       (M8)

Taylor's formula with exact barycenter cancellation is valid at each
fixed L, without any uniform bound on the derivatives of G_L. It gives

    int S_L:D_z^2 G_L
       =int G_L(dmu_L-w dr dz).

Equations M7--8 prove M2. If a compactly supported test is desired, replace
G_L by chi G_L, with a fixed smooth chi equal to 1 on the compact containing
all contacts and all their segments. The displayed identity and its value
are unchanged. No use of an inadmissible noncompact distributional test
is needed.

## 4. Every coarser spatial mollification loses the own tag

Let eta be a fixed smooth compactly supported nonnegative spatial kernel
of integral 1, and G_L^epsilon=eta_epsilon *_x G_L. The bounded periodic
primitive used above gives the uniform estimate

    ||G_L^epsilon-m||_infinity <= C L/epsilon.        (M9)

At all contacts G_L=1+O(q_f L^2), uniformly. Hence

    |G_L^epsilon-G_L|
       =(1-m)+O(L/epsilon+q_f L^2)

there, proving M3 after integration against mu_L. Moreover
||D_z^2 G_L^epsilon||_infinity<=C epsilon^(-2), so positivity and M1
give M4. This argument covers epsilon tending to zero arbitrarily
slowly, as well as a fixed mollification scale.

The conflict is exact: at the native scale the stress has a nonzero
pairing; at coarser scales the stress is harmless but the substitution
of the mollified feature costs a nonzero amount on the contact measure.

## 5. All contact curvature terms vanish in the example

Take the original row equal to the reference constant lambda row. Since
G_L is independent of v, its full paired velocity curvature, full jump
energy and exponential-chain remainder B_G all vanish. By the Schur
formula, U_L-G_L is also independent of v and vanishes on each genuine
contact fiber, so its COMPLETE receiving gap D vanishes there. The
original-row residual J_k itself is zero for this choice of row.

For a fixed compact source support and all its contacts, M5--6 imply

    |Y G_L|=|v G_L'|<=C q_f L.                       (M10)

Thus even these strengthened contact quantities do not control M2--3.
In particular, the obstruction in this example cannot be attributed to
a rough coefficient commutator or a discarded receiving tail.

To place these quantities on the same native parameter scale as GQL35,
choose 0<r_*<1, eta_*>0,

    q_f=alpha^(r_*),    L=alpha^(1-r_*+eta_*),
    F_L=-(2/alpha) log G_L.

Then, uniformly at all own contacts in the stated compact source,

    |YG_L|<=C alpha^(1+eta_*),
    |YF_L|<=C alpha^(eta_*),
    F_L<=C alpha^(1-r_*+2 eta_*) -->0.              (M11)

The same bounds hold for any smaller positive q(r), including the
logarithmic GQL schedule. The complementary field obtained by changing
cos to minus cos has product exactly exp(-1/2) with G_L and obeys the
same conclusions. These are geometric/contact estimates; no original
law identity is inferred from an arbitrary choice of w.

## 6. Exact missing hypothesis and next action

At noncontact phases where |sin(2 pi x/L)|=1,

    |YF_L|=pi |v|/(alpha L),

and |YG_L| is comparable to |v|/L. The full original PDE/source hypothesis
on a fixed nonzero velocity region fails. Thus M1--11 refute only a
proposed CONTACT-DATA bound for the native stress pairing or spatial
mollification error. They do not refute a bound using the full original
source on regions traversed between contacts.

The next concrete interface must explicitly charge such noncontact
regions. An original-row process with source-paid genuine contact
resets is one possible test: its full original source is valid on each
segment, and every reset has an exact favorable exponential gain. Its
law and reset ledger must be derived before it is used for communication.
