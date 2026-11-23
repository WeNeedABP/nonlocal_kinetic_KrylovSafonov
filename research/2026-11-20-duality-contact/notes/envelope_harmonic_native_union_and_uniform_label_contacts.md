# HNU35 — A literal harmonic native union, uniform contacts, and a common center law

20 November 2026. Author: `/root/envelope`.
**Native auxiliary construction; independent audit requested.**
The exact unrestricted target remains open. The final center law is common
to the two target labels; their genuine contact kernels are still different.

Exact inputs:

* ZBU32, `research/2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`, `13364903477669cc33c67f721b252a011b191c57`;
* RCH35, `root_reference_density_contact_receiver_height.md`, `95081ce2870df75dfa007ca4adc87be926b4dd1c`;
* NIC35, `envelope_normalized_individual_contact_localization.md`, `f319504f4284835c39aec2e03eff58e77d2e327a`;
* OAC35, `ba7a51ce6a7c8c6ace436fb301994cddeb1bc58a`;
* LSP35, `envelope_native_source_paid_label_penalty_and_reselection.md`, `8b6facc10880fe5961a009ff10333741f638b430`, with independent audits `59ce91e2cd1699d9f65f910fab73fafdb9773026` and `9eee2ffdb7e3f8bf6a1ccc67ddc7acfd2798dde1`.

The current approach/index material was searched for a harmonic-mean union
before this construction; none was found in the inspected current records.
The barriers, original native fields, and positive-age witnesses are inherited
exactly from the named sources. No new source-free barrier claim is made.

## H1. Exact native fields and the sum which contains no raw W

Use ZBU's fixed reflection and its convention

    D=partial_t+v dot grad_x,       D W_j+L_(k_j)W_j=h_j^raw,
    |h_j^raw|<=h_j,
    lambda<=k_j(t,z,w)=k_j(t,z,-w)<=Lambda.

The same argument works after the fixed opposite reflection. Keep the
original convention consistently throughout this note. At each fixed
alpha, the classical index j is taken after every required source/contact
radius. ZBU supplies globally nonnegative original heights

    h_0=(W_j+G_0+E_j)/alpha,
    h_1=(1-W_j+G_1+E_j)/alpha,
    E_j=delta_j+2M_j[chi(v/R_j)+chi(x/R_j)],
    M_j<=C(1+R_j)^alpha,       R_j -> infinity.          (H1)

Here the cutoff chi is ZBU's exterior cutoff, zero on the unit ball and
one outside twice that ball. The G_i are the actual opposite-anchor
barriers, not freely adjustable new functions. In the original source
box they give

    |(D+L_(k_j))h_i|<=A_j,
    A_j=C_0+[h_j+C M_j R_j^(-sigma)]/alpha.             (H2)

Although ZBU only needs the upper inequality in its application, (H2)
follows directly from its absolute material/paired-increment barrier
bounds and the two-sided raw source bound. No uncontrolled lower source
of h_i is being postulated.

Set

    S=h_0+h_1=(1+G_0+G_1+2E_j)/alpha.                 (H3)

The raw W cancels EXACTLY. For all sufficiently small alpha,

    S>=s_*/alpha,       s_*>0 structural.              (H4)

For example ZBU's lower bound `2 exp(-c_0 alpha)-1` permits one fixed
`s_*=1/2`. The source of S is the explicit sum-barrier source and is
bounded by `C_0+C M_j R_j^(-sigma)/alpha` on the source box. It does
not contain the raw source h_j/alpha.

All original receiving values in H1 are retained. In particular the
nonlocal operator is not replaced by a zero-exterior operator.

## H2. Nonnegative harmonic union and its exact full birth

Define the literal original fields

    r=h_0/S in [0,1],
    F=h_0 h_1/S=S r(1-r)>=0.                           (H5)

There is no sign problem and no additional union barrier. The elementary
height comparison is

    F<=min(h_0,h_1)<=2F.                               (H6)

The second inequality chooses the smaller height: the larger height is
at least S/2. At an exact own anchor the corresponding h_i and F are
zero. At a finite classical approximate anchor, F is bounded by the
same o_j(1) own-height error.

For `phi(a,b)=ab/(a+b)`, writing `r=a/(a+b)` gives

    phi_a=(1-r)^2,       phi_b=r^2.

At an arbitrary ORIGINAL receiver with values `(S',r')`, the exact
Taylor remainder is

    phi(h')-phi(h)-grad phi(h) dot(h'-h)
                                    =-S'(r'-r)^2.      (H7)

Consequently the complete paired original-row chain identity is

    (D+L_k)F
      =(1-r)^2(D+L_k)h_0+r^2(D+L_k)h_1-B_F,
    B_F=integral S(t,x,v+w)|r(t,x,v+w)-r(t,x,v)|^2
                                                   k(w)nu(dw). (H8)

Since `(1-r)^2+r^2<=1`,

    (D+L_k)F<=A_j-B_F.                                 (H9)

The birth is nonnegative and includes EVERY original receiving velocity.
Its integrability follows near zero from the finite-stage classical
velocity derivatives and in the tail from ZBU's sub-sigma growth of S.
Equation (H7), rather than a formal local Hessian approximation, proves
the full nonlocal chain rule.

## H3. Exact ratio source and a small plateau source

Let `a_0=(D+L_k)h_0` and `a_S=(D+L_k)S`. The product identity
`h_0=S r` gives

    (D+L_k)r
       =(a_0-r a_S)/S
            -(1/S) integral Delta_w S Delta_w r k(w)nu(dw). (H10)

The material and jump product rules both appear. The row remains the
same original row at the same sender. By H2--H4, the first term is at
most `C alpha A_j` in absolute value. In particular the cancellation
in H3 is used; separate lower sources are not assumed.

Here is a uniform local estimate for the remaining term which avoids
any Borel-exterior continuity premise. Fix a structural source compact
K. Choose a smooth even mark cutoff zeta_j, equal to one for
`|w|<=R_j/4` and zero for `|w|>=R_j/3`, and define there

    B_j^loc(t,z)=lambda integral zeta_j(w)
                         S(t,x,v+w)|Delta_w r|^2 nu(dw). (H11)

For j sufficiently large all these receivers lie in the original
classical box. This unweighted quantity is continuous on K. It can be
extended as a nonnegative continuous function on phase by a fixed
source cutoff equal to one on the whole contact compact later used.
The full original birth satisfies `B_F>=B_j^loc`.

On `|w|<=R_j/4` the exterior correction E_j is constant. The G_i have

    integral |Delta_w G_i|^2 nu(dw)<=C_K alpha^2        (H12)

uniformly for sources in K and small alpha. For completeness, the small
marks use ZBU's global first derivative bound `C alpha`. For large
marks, at a fixed compact source the exact power barrier obeys
`|Delta G_i|<=C_K alpha log(2+|w|)(2+|w|)^alpha`; this follows by the
mean value formula for `exp(alpha ell)` and the logarithmic definition
of its fixed smooth profile. Taking `2alpha<sigma/2` makes the squared
tail integral uniform. No derivative of W or of k enters H12.

Since `Delta S=(Delta G_0+Delta G_1)/alpha` in this inner region,
Cauchy--Schwarz and H4 give

    |(1/S) integral_(|w|<=R_j/4) Delta S Delta r k nu|
       <=C_K alpha^(3/2) sqrt(B_j^loc)
       <=C_K alpha B_j^loc+C_K alpha^2.                (H13)

For the complementary marks use `|Delta r|<=1` and
`|Delta S|/S<=1+S'/S`. On K, the explicit H1--H3 fields give

    S'/S<=C_K[(1+|w|)^alpha+1+M_j].

Thus the full outer commutator is bounded by

    C_K[R_j^(alpha-sigma)+(1+M_j)R_j^(-sigma)].         (H14)

All constants can be uniform for alpha below a fixed structural
ceiling. Equations H10--H14 prove

    |(D+L_k)r|<=a_j+epsilon_alpha B_j^loc,
    epsilon_alpha=C_K alpha,
    a_j=C_K[alpha A_j+alpha^2+R_j^(alpha-sigma)
                               +(1+M_j)R_j^(-sigma)]. (H15)

At fixed alpha the j-dependent terms vanish, and
`limsup_j a_j<=C_K alpha`. The genuine C_0 alpha contribution remains.

Now choose one smooth plateau function g_0, zero on `[0,1/4]`, one on
`[3/4,1]`, and taking values in `[0,1]`. Put

    ell=g_0(r).

The exact original-row composition remainder is bounded by
`C integral |Delta r|^2 k nu`. On the inner marks H4 turns this into
`C alpha B_j^loc`; on the outer marks boundedness costs at most
`C R_j^(-sigma)`. Therefore

    |(D+L_k)ell|<=C a_j+C epsilon_alpha B_j^loc,
    Gamma_k(ell)<=C epsilon_alpha B_j^loc+e_j,
    e_j=C_K R_j^(-sigma).                              (H16)

Renaming fixed constants in a_j and epsilon_alpha gives the joint
native field/label hypothesis required by LSP, with the displayed
vanishing additive energy tail e_j. In the LSP source calculation that
tail contributes exactly at most `kappa e_j/2`; its candidate label
jump ledger contributes at most `C e_j T`. It is not discarded.

## H4. Pure phase-MEAN witnesses on every positive-age sender

Fix nested compact sender sets `U compactly contained in U_plus` and
a fixed positive reference-age time band on which RCH and NIC apply
to BOTH original heights h_i. Enlarge U_plus and the time buffer before
the construction if bounded receiver-center tests will later be needed.
All inherited entrance/source/contact-legality premises of RCH remain.

For EACH `z in U_plus`, NIC's original exponential primal envelope has
an active barycentric representation `mu_(i,z)` with mean EXACTLY z.
Every atom lies in one structural compact and satisfies

    h_i(atom)<=M_w.                                    (H17)

This is a statement about a primal phase-mean representation for every
sender, not merely existence of one exposed contact at almost every
normal. It follows from RCH's pointwise envelope bound and NIC's
all-individual-contact estimate. The constants retain C_0, the positive
reference age, the actual density lower bound, and the fixed metric.

Since `S>=s_*/alpha`, H17 makes `r` within `C alpha M_w` of i. Thus,
for alpha sufficiently small, the plateau label at EVERY such atom is
EXACTLY i. Also F<=h_i there. Let q_Q be the fixed transported quadratic
used to obtain these witnesses. Their compactness and H17 give a uniform
bound

    integral(q_Q+F)dmu_(i,z)<=C_w,       z in U_plus.   (H18)

Both colours have these witnesses; their measures can be different.

## H5. A quadratic local bound with an arbitrarily large recession slope

Write `q_Q(z)=a|A_t z|^2/4`, after fixing an equivalent transported
matrix and harmless fixed constants. Let

    psi(u)=sqrt(1+|u|^2)-log(1+sqrt(1+|u|^2)),
    q_L(t,z)=a L^2[psi(A_tz/L)-psi(0)].                 (H19)

Then `Dq_L=0`, `q_L>=0`, and OAC's Hessian calculation proves

    D_z^2 q_L <=(a/2)A_t^T A_t,
    q_L(t,z)<=q_Q(t,z).                                (H20)

The local quadratic bound is independent of L. The asymptotic linear
slope in any Euclidean direction is at least
`a L min_t s_min(A_t)`, which can be made arbitrarily large. Subtracting
the constant in H19 changes no Jensen gap, full jump difference, or
material source. The OAC combined-tail calculation still applies with
its actual finite L-dependent constants.

For a fixed j choose a smooth phase cutoff chi_j equal to one on
`|x|,|v|<=R_j/2` and zero outside `|x|,|v|<3R_j/4`. Define global bounded
classical auxiliary inputs

    F_hat=chi_j F,
    ell_hat_i=i+chi_j(ell-i).                           (H21)

They are nonnegative/bounded as appropriate and are constant outside
the classical cutoff support. No Borel-only exterior field is
convolved. The ORIGINAL F and ell continue to enter every source/tail
comparison below.

Form the LSP value with q_L, F_hat, ell_hat_i, and target i. For j large,
the inherited witnesses in H18 lie in chi_j=1 and have label i, so they
give ZERO label penalty. By H20,

    0<=Gamma_(kappa,i)<=C_w on U_plus,                  (H22)

uniformly in kappa, L, and the late native stage. The lower bound uses
all three nonnegative terms in the LSP cost.

Let delta be a fixed phase margin from U to U_plus. Every phase normal
of this convex value at a center in U satisfies

    |p|<=P:=C_w/delta.                                 (H23)

Choose L ONCE so that

    a L min_t s_min(A_t)>P+1.                          (H24)

This choice depends only on the fixed witness data and declared geometry,
not on kappa or on the native indices.

## H6. Every actual penalized atom is uniformly legal and of bounded height

Let b be the unique mean label and `eta=kappa(b-i)`. The effective
support obstacle, with its irrelevant constant recentered, is

    q_L+F_hat+eta(ell_hat_i-i).

The last term is nonnegative because i is an endpoint. Its supporting
value at the mean is

    gamma_eff=Gamma_(kappa,i)+(kappa/2)(b-i)^2
                    <=2Gamma_(kappa,i)<=2C_w.          (H25)

Hence EVERY positive optimal atom satisfies

    q_L(a)+F_hat(a)+eta(ell_hat_i(a)-i)
       =gamma_eff+p dot(a-z)
       <=A_*+P|a|,
    A_*=2C_w+P sup_U|z|.                               (H26)

By H24 the quantity `q_L(a)-P|a|` tends uniformly to infinity as
`|a|` grows. Thus H26 places all atoms in one fixed ball `B_(R_*)`,
independently of their weights, kappa, alpha, and j. Moreover

    F_hat(a)<=M_*:=A_*+P R_*.                          (H27)

This conclusion did not assume that the contacts were already legal:
it used only the GLOBAL nonnegativity in H21, the inherited witness
upper bound, and the fixed q_L. Now choose j so large that
`B_(R_*)` and a positive margin lie in chi_j=1 and in the original
source-valid box. Every atom is therefore an actual original source
with F_hat=F and ell_hat_i=ell. There is no circular cutoff choice.

By H6, at each atom one own original height is at most `2M_*`. Its ratio
label is consequently EXACTLY zero or one for sufficiently small alpha.
If b differs from its target, some positive atom has the opposite binary
label. At that atom the last term of H26 equals `|eta|`. Therefore

    |eta|<=M_*,       |b-i|<=M_*/kappa                 (H28)

on U. If b=i then eta=0, so the same statement holds. This additional
pointwise conclusion is stronger than the abstract LSP mean-square
bound and also provides kappa-uniform first-moment tightness of the
actual optimal measures. Vanishing weights cannot carry escaping phase
displacement in this native construction.

## H7. Paid global localization and all original receiver tails

At every now-legal contact the material derivatives in H21 agree with
the original ones. Since `0<=F_hat<=F` globally and equality holds at
the source,

    (D+L_k)F_hat<=(D+L_k)F<=A_j-B_j^loc.               (H29)

This is a SAME-row one-sided receiving comparison, not coefficient
commutation. Every original receiver was used in H8--H9 before this
favorable comparison.

The label modification is bounded and is supported, relative to such
a source, only at marks of size at least a fixed multiple of R_j. Thus

    |L_k(ell_hat_i-ell)|<=C R_j^(-sigma),
    Gamma_k(ell_hat_i)<=C epsilon_alpha B_j^loc+C e_j. (H30)

The material label derivative is unchanged there. Equations H16 and
H29--H30 supply the LSP source identity on the ENTIRE active compact.
The additive energy tail e_j is paid as stated after H16.

Outside that compact the global bounded cutoff fields have finite
stage-dependent derivatives, and are constant outside a compact phase
set. Their free-flow derivatives and full generators therefore have
some finite global upper bound. The OAC/LSP localization proof requires
only this crude outside bound: combine the sharp active-source
inequality on a center cutoff with the crude bound outside, pass the
finite-annulus laws, and stop honestly while sending centers remain in U.
The crude outside constant disappears from the stopped ledger. Thus
global validity of the sharp native source is not being assumed.

The true original receiver values can also be kept quantitatively in
the marked record. On the contact compact, H1 implies

    integral_(|w|>c R_j) F(t,x,v+w)nu(dw)
      <=t_j^F,
    t_j^F=(C_K/alpha)[(1+M_j)R_j^(-sigma)
                                     +R_j^(alpha-sigma)] ->0  (H31)

at fixed alpha. This bounds the positive original height lost by the
cutoff. The label penalty changes by at most kappa times the changed
candidate label; its corresponding marked tail cost is at most
`C kappa R_j^(-sigma)`. OAC's actual atom-marking probabilities have a
structural ratio to the pulled original mixture, so positive jump
compensation gives a total correction through a bounded stop of at most

    C T[t_j^F+kappa R_j^(-sigma)].                     (H32)

Inside the cutoff the literal original candidate and the bounded-field
candidate are identical. Outside it, H31--H32 bound the ACTUAL original
weighted receiver height and actual label-penalty difference. No large
jump exit is replaced by a bounded surrogate. Original exterior values
may be Borel: their positive compensation and the deterministic full-tail
majorant suffice; no continuity of that exterior is used in the
continuous-generator limit.

## H8. One fixed constant-row law works for both target labels

The convexity of Gamma and H20 give

    delta_w^2 K>=-C_q|w|^2.

Since K>=0 globally and K<=C_w at every live source,

    N_K:=integral[-delta_w^2 K]_+ nu
       <=integral min(C_q|w|^2,2C_w)nu
       <=C_(d,sigma) C_q^(sigma/2) C_w^(1-sigma/2).    (H33)

This uses the ACTUAL receiving K and works for every `0<sigma<2`.
It is independent of kappa and the native stage.

Let `lambda_*,Lambda_*` be OAC's pulled-row bounds for `N=2d+2`, and
choose the SAME constant center row

    k_ref=lambda_*/2.                                 (H34)

For any admissible pulled row and any real second difference a,

    (k_ref-k_hat)a<=-(lambda_*/2)|a|+Lambda_* a_-.

Thus the complete LSP source identity implies, on U, a bound of the
form

    D_flow K_i+L_(k_ref)K_i
      <=C_native+kappa a_j+C kappa e_j
           -(1/2)sum_l theta_l B_j^loc(a_l)
           -lambda sum_l integral G_l nu
           -(lambda_*/4)A_(K_i),                       (H35)

provided `kappa epsilon_alpha` is sufficiently small. Here C_native
includes the true A_j limit C_0, the fixed q_L combined-tail price,
and the real negative-curvature price H33. All are fixed structural
constants on this declared geometry. None is set to zero.

The finite-annulus/conditional argument now takes place on one fixed
constant stable process, independent of i, kappa, alpha, and j. It gives
H35's stopped expectation and supermartingale ledgers for BOTH fields
on that SAME law. At a common initial center prior in U, H22 gives
both initial costs at most C_w. If a literal pure point is used instead,
LSP's zero-penalty initialization also applies whenever that point lies
in the declared live positive-age scope.

The law is explicitly hypoelliptic and has the usual positive constant-row
kinetic density. If a killed positive density on a fixed compact is
needed, RCH Section 4's actual four-jump construction applies verbatim.
This is a fact about the displayed reference law; it is not a density
claim for either genuine-contact image.

Each field has its own minimum-cost active array and its own original-atom
marking of the SAME center jump. All original-row source/gap costs in H35
therefore remain paid on their actual selected contact kernels. The
strong-convexity and label-energy argument of LSP gives simultaneously

    E sum_(s<=tau)|Delta b_i(s,Z_s)|^2
                   <=C[epsilon_alpha+1/kappa+e_j]       (H36)

on the fixed strip, with the bounded source ledger understood. The
marked original receiver correction is H32. The pointwise estimate H28
also yields uniform target-label retention throughout U.

## H9. Legal limit order and a same-law receiver-height resource

The order is: choose the positive-age band, U_plus, the two RCH/NIC
witness families, a, L, and the resulting contact compact. Choose finite
kappa and sufficiently small alpha with `kappa alpha` small. Then take
the classical index j late enough for every contact, source, cutoff,
and tail estimate above. A diagonal can subsequently have

    kappa -> infinity,       kappa alpha ->0,
    kappa a_j's j-error ->0,
    t_j^F+kappa R_j^(-sigma) ->0.                       (H37)

The structural `a_j=O(alpha)` part is paid by `kappa alpha ->0`.
The positive C_0 in A_j survives. No exact zero entrance at the original
time-zero anchors is inferred from a positive-age RCH witness.

There is an additional receiving resource on this SAME center/contact
experiment. Fix a bounded receiving velocity ball and enlarge the
sender/witness domain so that `z+(0,theta_l w)` remains in its pointwise
upper-bound region for the corresponding bounded marks. The literal
candidate-cost identity, nonnegativity of F, Jensen for q_L, and the
nonnegative label penalty imply

    theta_l F(a_l+(0,w))<=K(z+(0,theta_l w))+G_l         (H38)

for receivers inside the cutoff. Integrate H38 against Lebesgue `dw`
on the fixed bounded mark range, NOT against the infinite measure
`nu(dw)` near zero. The C_w term then costs only its finite volume;
on a bounded ball `dw<=C nu(dw)`, so the G_l term is bounded by the
SAME full gap ledger. This proves a contact-weighted Lebesgue-velocity
receiving F bound at the actual source positions. No constant is
integrated against the stable singularity.

For an atom whose own colour is i, its own h_i at a receiver obeys

    h_i(receiver)
       <=F(receiver)+2S(receiver)|Delta r|^2
                         +2S(receiver)|r(source)-i|^2. (H39)

The first term is paid by H38; the second by the SAME birth. On fixed
receiving compacts the last term is O(alpha), by H27 and H4 and the
local upper bound `S<=C/alpha`. Integrate H39 against Lebesgue velocity
on the fixed receiver ball. H38 supplies its first term, and
`dw<=C nu(dw)` on the corresponding bounded mark ball supplies the
second from the full birth, including neighborhoods of the sending
velocity (the singleton has zero Lebesgue measure). All weights and
the actual source position/time are retained.

Thus the construction supplies compact actual own-height atoms, their
full bounded-velocity receiving heights, and small label reselection
on one explicit reference center law. It does not replace that law by
the contact image.

## H10. Exact remaining mathematical obligation

At each common center, the two contact measures have the SAME phase mean
but can be supported on DIFFERENT compact native colour sets. In the
limit their labels are respectively zero and one. Convex combinations
of two disjoint phase sets can have the same mean. The common positive
center density and the paid label jump work therefore do not alone
make the center itself an original finite-height point of either colour.

The remaining issue is now a same-law phase/receiver fidelity or contact
current statement. It must use the genuine atoms and their actual
receiving resources in H35 and H38--H39; it cannot identify their two
different representations merely because their means coincide. No
claim of a target Hölder estimate or of a complete communication
contradiction is made here.
