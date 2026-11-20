# DCP35 — Deficit-dependent curvature and source-matched reference propagation

20 November 2026. Author: `/root/envelope`. **Written auxiliary theorem;
v2 with explicit majorant obstacle; independent delta review requested.**
The original Hölder theorem remains open.

This note improves the collision price in JPF/JPE from a fixed amplitude
error to an error that vanishes at an envelope maximum. The resulting
nonlinear comparison has the natural quadratic kinetic scale after
integration. It retains the contact receiving gap and the genuine exit
values. It does not prove that the contact pushforward has a density or
that complementary contact laws overlap.

Input: ECR35, `envelope_nonsmooth_contact_kinetic_comparison.md`, v2
`932eab201fe6a245074b3dbfcb6f5496917ce173`. Its exact setup is retained:
0≤f≤M on whole phase, legal compact attained contacts, original full receiving
fibers, C1(t,x,v)/C2_v regularity at contacts, increment-even rows
lambda≤k≤Lambda, and transported positive quadratic q=z^TQ(t)z/2.
The globally continuous auxiliary majorant fhat≥f equals f near every legal
contact; the envelope uses fhat and every original PDE receiver and D_i uses
f. This concrete construction resolves the exterior measurability point.
Its nonsmooth-face extension is a written theorem awaiting independent review.

The earlier scale ledger
`research/2026-11-20-duality-regularisation/notes/root_contact_regularisation_scale_ledger.md`,
blob `2de6475e9a88ef6deda8984b5705f4ce2824c464`, was read. Its limitation is
correct for its amplitude-only upper bound. The estimate below uses a new
deficit-dependent bound and does not rewrite that earlier result.

## 1. The positive curvature uses the contact deficit

Write

    Gamma=conv(q−fhat),    U=q−Gamma,       H=M−U≥0,
    a=sigma/2 in (0,1),    p=1−a,
    S(t)=||Q_vv(t)||.

At an attained active contact z_i, put h_i=M−f(z_i)=M−U(z_i). For every
velocity increment w, convexity of Gamma and boundedness U≤M give BOTH

    delta_w^2 U(z_i) ≤ w^TQ_vv w,
    delta_w^2 U(z_i) ≤ 2h_i.

Thus

    (delta_w^2 U(z_i))_+ ≤ min(S(t)|w|^2, 2h_i).               (D1)

This estimate holds on the FULL receiving range. No near/far tail substitution
is made. If h_i=0 the positive second difference vanishes identically. If
h_i>0, integrate D1 in polar coordinates and split at
R=(2h_i/S)^(1/2). Since Q is positive definite, S>0. Direct integration yields

    integral (delta_w^2 U(z_i))_+ nu(dw)
      ≤ C_(d,sigma) S(t)^a h_i^(1−a),                         (D2)

where one permissible constant is

    C_(d,sigma)=|S^(d−1)| 2^(1−a)
                         [1/(2−sigma)+1/sigma].

The exact barycentric identity is

    H(z)=Σ_i theta_i h_i
                +(1/2)Σ_i theta_i |Q^(1/2)(z_i−z)|^2.         (D3)

The concavity of r^(1−a) and D3 imply

    Σ_i theta_i h_i^(1−a)
      ≤ (Σ_i theta_i h_i)^(1−a) ≤ H(z)^(1−a).                 (D4)

Let

    D(t,z)=Σ_i theta_i integral (U−f)(t,x_i,v_i+w)
                                      k(t,z_i,w)nu(dw) ≥0.  (D5)

The selected contacts and their actual source rows are used in D. ECR35 gives
the full global Jensen comparison before any positive-part estimate, so D2–D4
prove

    YU ≤ L_lambda U + A + C0 (Lambda−lambda) S(t)^a H^(1−a) −D,

equivalently

    YH ≥ L_lambda H −A−C0 (Lambda−lambda)S(t)^a H^(1−a)+D.     (D6)

This holds a.e. on the declared sender region. C0=C_(d,sigma)/2 suffices.
If the original inequality has an additional favorable contact term −B_f,
replace D throughout by D+Σ theta_i B_f(z_i). In particular ACH's exponential
birth remains available; no upper bound on it is required for D6.

If Lambda=lambda, the new error is exactly zero. The full receiving tail
has already been included in D2, so D6 does not contain an extra amplitude
tail price.

## 2. Reference process, actual exit values, and the direction of time

For concreteness use Y=partial_t+v dot grad_x. Start from (t0,x0,v0) and run
the constant-row stable reference BACKWARDS in calendar time:

    R_r=(t0−r, X_r,V_r),
    V_r=v0+L_r,
    X_r=x0−integral_0^r V_u du,

where L is the symmetric stable Lévy process with generator L_lambda.
Its spacetime generator is −Y+L_lambda. For the reversed kinetic direction
Y=partial_t−v dot grad_x, replace the sign of the X drift accordingly.

Let tau be the first exit from a declared relatively compact sender region
where ECR35 and D6 hold, also stopped before the bottom time face. A jump exit
uses the ACTUAL global value H(R_tau). No killed-zero value, reflected value,
or omitted receiving term is substituted. For 0≤r≤T define

    m(r)=E H(R_(r wedge tau)),       d0=H(t0,x0,v0),
    J(r)=E integral_0^(r wedge tau) D(R_u) du.                 (D7)

The extended stopped Dynkin formula applied to D6 gives

    m(r)+J(r)
      ≤ d0+A r+C0(Lambda−lambda)
           integral_0^r S(t0−u)^a
                         E[1_(u<tau) H(R_u)^(1−a)] du.       (D8)

Because the stopped H is nonnegative, Jensen for the live subprobability
measure gives

    E[1_(u<tau)H(R_u)^(1−a)] ≤ m(u)^(1−a).                    (D9)

Every resource in D8 belongs to this SAME reference law. This is a new
comparison experiment; no original-law own-height occupation has been
transferred to it without the estimate proved here.

### 2.1 Why the a.e. comparison is enough for Dynkin

On a fixed compact live region, ECR35 makes U locally Lipschitz in t, C1 in x,
and C1,1 in v, with locally bounded derivative and stable-generator terms.
The bounds may depend on the finite classical stage. First choose a smooth
cutoff chi equal to one on a neighborhood of the closure of the live region
and supported in a slightly larger legal sender region; work on a compact
interior time interval. Put V=chi U, extending it by zero. The ordinary
smooth approximation applies to V, whose regularity is global on that time
interval. The constant-row stable generator commutes with convolution. The
transport commutator for the local approximation is

    Y(U*rho_epsilon)−(YU)*rho_epsilon
        =integral (v−v') dot grad_x U(t',x',v')
                              rho_epsilon(t−t',x−x',v−v') d(t',x',v'),

which tends uniformly to zero on the compact live region because grad_x U
is locally bounded and |v−v'|≤C epsilon. The corresponding expression with V
has the same property globally. Local velocity second-difference bounds and
global boundedness dominate its full collision integral. Time derivatives
converge in L1_loc to the weak derivative.

For a jump exit, U and V may have different terminal values. Add the exact
terminal difference U(R_tau)−V(R_tau) to the stopped Dynkin identity for V.
It is zero at every continuous exit because chi is one in a neighborhood of
the live boundary. Every nonzero difference comes from a jump into the set
where chi differs from one, at a strictly positive velocity distance from
the live set. The jump-compensation identity therefore gives its expectation
as the absolutely integrable live occupation of

    integral [U(t,x,v+w)−V(t,x,v+w)] lambda nu(dw).

At live senders U=V and YU=YV; this is exactly L_lambda U−L_lambda V.
Consequently the addition restores the FULL original generator and the
ACTUAL terminal U value. Only bounded Borel exterior data are needed for
this finite-rate compensation. This step avoids incorrectly mollifying an
uncontrolled exterior time trace or deleting the true receiving tail.

For positive reference age the unrestricted phase law has a bounded smooth
density. One direct verification is its Fourier transform:

    exp[−c_lambda integral_0^r |eta−u xi|^sigma du]

up to the deterministic starting translation. At fixed r>0, the integral is
a positive definite homogeneous function of (r xi,eta), bounded below by
c r(|eta|^sigma+|r xi|^sigma), by compactness of the unit sphere and the fact
that eta−u xi cannot vanish identically unless xi=eta=0. Its exponential and
all polynomial multiples are integrable, which gives the stated smooth
density by Fourier inversion. The live law is dominated by this law.
Consequently the L1_loc derivative convergence is legitimate on every
reference age strip [delta,T], after an ordinary bounded-density argument.
On [0,delta] use the uniform compact derivative/generator bounds and let
delta decrease to zero. Stop first in a compact subregion if necessary,
then increase to the declared stopping region. This proves the asserted
extended Dynkin formula. Nonnegative D may alternatively be truncated and
recovered by monotone convergence.

This argument supplies the calculus at each finite classical stage. It does
not claim a new structural derivative bound for f or U.

## 3. Bihari estimate with the exact fractional exponent

Put

    B(u)=C0(Lambda−lambda)S(t0−u)^a,
    beta(r)=integral_0^r B(u)du.

For each fixed r≤T, D8–D9 imply, for 0≤s≤r,

    m(s)≤d+B_integral(s),
    d=d0+A r,
    B_integral(s)=integral_0^s B(u)m(u)^(1−a)du.

If d>0, let n(s)=d+B_integral(s). Then m≤n and

    (n^a)'=a n^(a−1) B(s)m(s)^(1−a)≤a B(s).

Thus n(s)≤[d^a+a beta(s)]^(1/a). If d=0, first replace d by ε>0 and pass to
zero. Reinsert this bound into D8, retaining J rather than dropping it:

    m(r)+J(r)
      ≤ [(d0+A r)^a+a beta(r)]^(1/a).                         (D10)

Since a∈(0,1),

    m(r)+J(r)
      ≤ C_a [d0+A r+(Lambda−lambda)^(1/a)
                    (integral_0^r S(t0−u)^a du)^(1/a)].       (D11)

In particular, if S≤q_bar on the live time interval,

    m(r)+J(r)
      ≤ C_(d,sigma) [d0+A r
                +(Lambda−lambda)^(2/sigma) q_bar r^(2/sigma)]. (D12)

The estimate is an upper bound, not a claim of a matching lower rate. The
sublinear differential inequality permits a positive amount to develop even
when d0=A=0; it is essential not to infer uniqueness at zero.

The previous amplitude-only estimate had price q_bar^(sigma/2) r. Its
deficit-dependent replacement D12 has price q_bar r^(2/sigma). This is why
the old unfavorable power q_bar^(sigma/2−1) disappears after division by the
quadratic scale. The calculation does not yet settle contact-law overlap.

## 4. What transfers to the actual selected contacts

At every live reference point choose a Borel attained contact representation
as in ECR35. Keep the explicit coupling between that reference sender and its
selected contacts. At reference age r, its total contact deficit and metric
displacement obey, by D3,

    E[1_(r<tau) Σ_i theta_i (M−f(R_r^i))]
      +(1/2)E[1_(r<tau) Σ_i theta_i
                         |Q(t0−r)^(1/2)(z_i−Z_r)|^2]
      =E[1_(r<tau)H(R_r)] ≤ m(r).                             (D13)

If Q≥q_* I, D12 therefore gives

    E[1_(r<tau) Σ_i theta_i |z_i−Z_r|^2]
      ≤ (C/q_*) [d0+A r
                +(Lambda−lambda)^(2/sigma)q_bar r^(2/sigma)]. (D14)

The quantity is a genuine squared cost of the declared positive coupling.
It is not a second moment of the unrestricted stable reference process.
The latter need not have finite second moments when sigma<2.

For the exponential f=exp(−alpha F/2), M=1, suppose all these contacts stay
in a fixed compact where f≥c_*>0. Then

    F=−(2/alpha)log f≤2(1−f)/(alpha c_*),

and the contact own-height is bounded by 2m(r)/(alpha c_*). This includes
the REAL propagation cost q_bar r^(2/sigma)/alpha; structural original
own-height O(1) is not asserted after propagation unless that ratio is paid.

## 5. Exact anisotropic quadratic scale

Over an interval of duration T, choose a characteristic origin and

    Q_0=M diag(R_x^(−2) I, R_v^(−2) I),
    Q_t=M_t^(−T) Q_0 M_t^(−1),       M_t(x,v)=(x+t v,v).

Then

    (Q_t)_vv=M(R_v^(−2)+t^2 R_x^(−2))I.

Using (u+v)^a≤u^a+v^a and then the elementary power inequality,

    (integral_0^T ||(Q_t)_vv||^a dt)^(1/a)
      ≤ C_sigma M [T^(2/sigma)/R_v^2
                         +T^(2+2/sigma)/R_x^2].              (D15)

The exact metric contact cost at time t is

    |Q_t^(1/2)(Delta x,Delta v)|^2
      =M [|Delta x−t Delta v|^2/R_x^2+|Delta v|^2/R_v^2].     (D16)

For a fixed comparison duration T, another useful choice is

    Q_0=q diag(T^(−2)I,I).

For |t|≤T, S(t)≤2q and D16 becomes

    q[|Delta x−t Delta v|^2/T^2+|Delta v|^2].

Consequently D12–D13 imply

    E_live Σ theta_i |Delta v|^2
      ≤ C[(d0+A T)/q +(Lambda−lambda)^(2/sigma)T^(2/sigma)],

    E_live Σ theta_i |Delta x|^2
      ≤ C[T^2(d0+A T)/q
                  +(Lambda−lambda)^(2/sigma)T^(2+2/sigma)].   (D17)

The second line uses |Delta x|^2≤2|Delta x−t Delta v|^2+2T^2|Delta v|^2.
The same upper bound without the factor q^(-1) pays the integrated D in D12.
Every constant and contact-legality region still depends on the declared Q
and original finite stage as specified in ECR35; no finite-domain face is
removed by changing the quadratic.

## 6. Precise gain and remaining mathematical obligation

The newly supported mechanism is the chain

    positive curvature at contacts
      ≤ quadratic cap AND actual contact deficit
      ⇒ deficit-dependent full-row comparison
      ⇒ source-matched Bihari propagation and integrated receiving gaps.

This is stronger than the saved amplitude-only ledger. It supplies a
natural kinetic squared-displacement scale for the contact coupling.

It remains insufficient by itself for the target. Contact pushforwards
can concentrate even when their smooth reference senders have densities.
Wasserstein closeness at the natural kinetic scale does not imply a common
positive full-phase overlap. Nor may the integrated D, evaluated at selected
contacts, be treated as an estimate on arbitrary receiving laws. The next
concrete test is whether D13 together with the SAME integrated D in D12 and
the two complementary original features forces communication, or whether a
quantitative normal-map estimate is still necessary. These are explicit
open obligations; no Hölder exponent is claimed here.

## Version provenance

The first reviewed version, `248f97964eb5856caccf80f8ab8910b34be63282`, is
preserved in
`../provenance/envelope_versions/envelope_deficit_dependent_curvature_and_propagation_v1.md`.
The v2 change supplies ECR35's explicit continuous majorant convention while
retaining the ORIGINAL full receiver gap U−f. All scalar inequalities and
Bihari exponents are unchanged.
