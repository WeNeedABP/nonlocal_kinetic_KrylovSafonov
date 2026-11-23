# CFE35 — Cofactor label entropy leaves an explicit off-contact face transfer

20 November 2026. Author: `/root/original_law`.
The plateau-label refinement and the flat-gap Gaussian diagnostic were
proposed by `/root`; all identities below are derived explicitly here.
**Scoped finite-stage identities and diagnostic, version 2; independent
audit requested.** The unrestricted target remains open. Version 1,
`bce40bd8cf009918c6b928096fe1afe71fe46867`, is preserved exactly in
`../provenance/original_versions/original_cofactor_label_entropy_bce40bd8.md`.
Version 2 makes the additional full-phase C2 hypothesis of the auxiliary
pointwise-cofactor decomposition explicit; it is not native automatic.

Inputs read: NLR35 v2,
`envelope_native_union_label_regularization_v2.md`, blob
`b0d6ac553343ed0379f9c8d77413c3eae95a96dc`; PFK35, blob
`08adde14771b96c0d5b1f31801d25a60a533fb3a`; NMC35, blob
`a184897d6fc9dd7f61f0823978ad869e63374a71`; and LFB35, blob
`20d4bce2b0f93009e72f1b5f18f8af535523dfed`.

The distinction is exact: native plateau labels have zero physical
derivatives at genuine contacts. The regularized mean label can still
vary along a filled convex face, where the canonical occupation vanishes
but its cofactor matrix does not. A Sobolev value trace does not remove
that matrix contribution.

## 1. A native plateau label is exact at every selected contact

Choose a smooth bounded function g_0, with `0<=g_0<=1`, that is identically
zero on a fixed neighborhood of zero and identically one on a fixed
neighborhood of one. Put

    ell_n(t,z)=g_0(W_n(t,z)).

Use `delta eta ell_n` as the NLR native feature. Its bounded composition
remainder is paid by the same union birth. NLR's fixed compact contact
height bound gives `dist(W_n,{0,1})<=C alpha_n`; hence for all sufficiently
late stages every selected genuine contact lies strictly inside one of
the two plateau ranges. At such a contact,

    ell_n is exactly 0 or 1,
    grad_z ell_n=0,       D_z^2 ell_n=0,       Y ell_n=0. (C1)

These are ordinary classical derivatives at that finite stage, not
derivatives of a limiting binary field. There is also the genuine
all-receiver estimate

    |L_k ell_n|+Gamma_k(ell_n)<=C alpha_n B_alpha,         (C2)

where `B_alpha=alpha_n^(-1) integral |Delta W_n|^2 k nu`.
Indeed, at a plateau source, a receiver with sufficiently small
`|Delta W_n|` stays on the same plateau; otherwise boundedness gives
`|Delta ell_n|<=C|Delta W_n|^2`. Integrate this inequality and use
`|Delta ell_n|^2<=|Delta ell_n|`. Every original mark is retained.

On any canonical normal carrier on which the SAME union birth budget has
been proved, C2 gives an O(alpha_n) bound. A budget on ordinary centres
alone is not silently moved to that carrier.

## 2. Ordinary contact gradients, and an auxiliary smooth-obstacle decomposition

Let `Gamma=conv(g_eta)` be the finite-stage NLR convex envelope, with
`g_eta=q+R^U+delta eta ell_n` near every legal contact. Additional bounded
features may be kept as in NLR. Define

    b=delta^(-1) partial_eta Gamma,
    H=D_z^2 Gamma,       mu=det H,       A=cofactor H.

For almost every eta and ordinary phase point, b is the selected mean
plateau label. At every genuine contact where the eta derivative exists,
the point mass at that contact is an admissible optimal representation,
so the envelope derivative gives

    b=ell_n  on the contact set C={Gamma=g_eta}.          (C3)

The H1 locality property then implies `grad b=grad ell_n=0` for ordinary
almost every point of C. This is a statement relative to phase Lebesgue
measure, not yet to a singular cofactor measure.

For the remainder of this section ONLY, impose the additional auxiliary
hypothesis that the obstacle is locally C2 in the FULL phase on a
neighborhood of the entire active compact. The target's classical
hypotheses do not provide C2 in x, and this hypothesis is not supplied
merely by saying that a native stage is classical. Under this extra
hypothesis the local envelope is C1,1 in phase: translate every point of
an active compact representation by the same small phase vector and use
the finite full-phase C2 bound of the obstacle. Convexity supplies the
opposite Hessian bound. The constant may depend on this auxiliary smooth
stage; no native uniform C1,1 bound is claimed.

On the open noncontact set O, `det H=0` almost everywhere. An active
representation there contains a nontrivial segment through the centre,
and Gamma is affine on that segment. At points of second differentiability
its Hessian therefore has a null direction.

Under this same extra smooth-obstacle hypothesis, for the pointwise
positive cofactor matrix

    M=R A,       R=C_0+YGamma>=0,

one consequently has, at that finite stage wherever the integrals are
defined,

    integral_C grad b dot M grad b=0.                   (C4)

In this auxiliary scope the whole possible label Dirichlet contribution
is on O. It need not
vanish: when H has rank `2d-1`, A is nonzero in its null direction.
In particular M may charge a filled face even though mu is zero there.
This is a literal contact/noncontact decomposition in the stated smooth
scope. In the unrestricted native class, singular Hessian/cofactor mass
may already be present at a finite stage. Neither the ordinary gradient
locality assertion nor C4 supplies its gradient trace. A smoothing passage
must retain that additional possible defect as well as the off-contact
face contribution.

## 3. The exact smooth parameter-cofactor identity

For this section work with a smooth phase/parameter regularization, convex
in z and concave in eta. Retain `b=Gamma_eta/delta`. The cofactor Piola
identity gives

    partial_eta mu
       =A:D_z^2 Gamma_eta
       =delta div_z(A grad_z b).                         (C5)

Differentiating `Gamma_eta mu` and applying the product rule yields

    delta^2 grad b dot A grad b-Gamma_etaeta mu
       =delta^2 div_z(b A grad b)
                          -partial_eta(Gamma_eta mu).    (C6)

The two terms on the left are nonnegative, since Gamma_etaeta<=0.
With ordinary compact phase and eta cutoffs, this gives an unweighted
cofactor Dirichlet budget. Boundary terms retain the cofactor trace and
the eta-boundary mass; neither is zero by convention.

The required current has the additional weight R. Multiplying C6 and
keeping every product derivative gives

    delta^2 R grad b dot A grad b-R Gamma_etaeta mu
       =delta^2 div_z(R b A grad b)
           -partial_eta(R Gamma_eta mu)
           +delta^2 b[mu Yb-A grad R dot grad b].         (C7)

Here `R=C_0+YGamma` with C_0 independent of eta, so
`R_eta=delta Yb`. The last bracket in C7 is the actual additional term;
the original identity `Y ell_n=0` at genuine contacts does not allow it
to be erased. It contains the off-contact extension and the normal-map
motion of the selected mean label.

C5--7 are asserted as exact identities at the smooth regularized stage.
Passing a regularization to the finite classical envelope must retain its
face measures. In particular C4 for the genuine contact part does not
say that all regularized cofactor energy disappears in that passage.

## 4. The corresponding normal entropy identity exposes its boundary price

There is an especially transparent version in normal coordinates. Let
Phi be the phase Legendre dual, include eta as an external feature normal,
and write

    D=partial_t-B^T p dot grad_p,
    R=C_0-DPhi>=0,       l=-Phi_eta/delta.

For an affine feature obstacle, Phi is jointly convex in phase normals
and eta. Thus `Phi_etaeta>=0`; also

    R_eta=delta D l.

For a smooth scalar function H_0 and a compact eta cutoff chi, integration
by parts gives the EXACT identity

    integral chi R Phi_etaeta H_0''(l)deta
       =delta^2 D integral chi H_0(l)deta
            +delta integral chi' R H_0'(l)deta.         (C8)

It can be integrated in physical time and transported normal measure,
retaining the actual time faces and normal cutoff terms. For binary Brier
entropy `H_0(l)=l(1-l)`, C8 becomes

    -2 integral chi R Phi_etaeta deta
       =delta^2 D integral chi l(1-l)deta
            +delta integral chi' R(1-2l)deta.           (C9)

Even if the genuine normal contact label is exactly binary away from
switching faces, the second term survives. Broadening or normalizing chi
does not justify dropping it. C9 is the parameter form of the face balance
in LFB35, now directly tied to the finite-stage cofactor response C6--7.

The constant C_0 cofactor contribution has zero double divergence in
physical space. Its positivity is useful for the current identity, but
its label-face Dirichlet term is not new original jump dissipation.

## 5. Exact transfer across one flat two-contact face

The surviving extension issue can be computed without any limiting PDE.
Let

    z_theta=z_0+theta d,       d=z_1-z_0,
    R_theta=(1-theta)R_0+theta R_1,       0<=theta<=1.

Up to the fixed nonnegative geometric weight of the face, its matrix
current is `R_theta d tensor d dtheta`. For any smooth physical test phi,

    integral_0^1 R_theta d/dtheta[d/dtheta phi(z_theta)]dtheta
       =R_1 d dot grad phi(z_1)-R_0 d dot grad phi(z_0)
          -(R_1-R_0)[phi(z_1)-phi(z_0)].                (C10)

This follows from two ordinary integrations by parts. It explicitly
retains the endpoint gradient terms; removing them changes the current.

Suppose the true plateau label ell is zero near z_0 and one near z_1.
Then C10 gives

    face matrix applied to ell =R_0-R_1,
    face matrix applied to H_0(ell)=0
                     if H_0(0)=H_0(1)=0.              (C11)

The second equality uses both zero endpoint values and zero endpoint
gradients. By contrast, the affine centre label along the same face is
`b(z_theta)=theta`. Its label Hessian along the face is zero, while

    face matrix applied to H_0(b)
                    =R_1 H_0'(1)-R_0 H_0'(0).           (C12)

For Brier this equals `-(R_0+R_1)`. Thus ell and b agree at both actual
contact endpoints but give different entropy currents through the face.
There is no contradiction: they are different extensions on a set seen
by the cofactor matrix and unseen by the canonical occupation.

In particular even exact native plateau purity and zero genuine-contact
derivatives do not turn C12 into original jump entropy. A proof must pay
the difference C11--12 or use a current which never creates it.

## 6. A flat-gap example makes the Gaussian coefficient loss explicit

In one spatial dimension let

    r=(|x|-1)_+,
    gamma(x)=r+r^2/2,
    Gamma(x,v)=gamma(x)+v^2/2.

Then

    gamma''=1_(|x|>1)dx+delta_(-1)+delta_1.

Restrict normal coordinates to `[-2,2] x [-2,2]`. The corresponding
canonical image is the sum of the two finite colour measures

    mu_0=[delta_(-1)+1_(-2,-1)dx] tensor 1_(-2,2)dv,
    mu_1=[delta_1+1_(1,2)dx] tensor 1_(-2,2)dv.           (C13)

There is no occupation mass in the open gap `|x|<1`. Nevertheless the
constant-reserve cofactor component has `M_xx=C_0 dx dv` there. It is the
local constant part of the positive kinetic canonical current with
`R=C_0+v gamma'(x)`, with C_0 chosen large on the physical compact. Normal
cutoffs can be kept outside that compact. The constant component by itself
is a null cofactor current, not a separately asserted kinetic law.

The centre label is zero to the left, one to the right, and
`b=(x+1)/2` in the gap. It is even Lipschitz. For a fixed interior velocity
interval,

    integral_(|x|<1) M_xx |partial_x b|^2 dx dv>0.        (C14)

Choose a smooth true plateau label ell which makes the same endpoint
assignments. Its derivatives vanish on the occupation support near the
endpoints. Equations C11--12 describe exactly their different face
extensions.

Let G_e be the ordinary full-phase Gaussian of variance e^2, put
`P_e=G_e*(mu_0+mu_1)`, and convolve the local face matrix as well. On
`|x|<=e^2`, `|v|<=1`, for small e,

    P_e<=C e^(-1) exp[-1/(2e^2)],
    (M_xx)_e>=c C_0.

The first bound follows from the distance at least `1-e^2` to each
spatial source; the second follows from the constant matrix on a fixed
neighborhood of the gap. Hence

    integral ((M_xx)_e)^2/P_e dx dv
                        >=c e^3 exp[1/(2e^2)].          (C15)

In contrast, classifying a noisy source by the sign of its x-coordinate
makes an error at most `C e exp[-1/(2e^2)]`. Thus the Gaussian Bayes risk
of these two separated colours is exponentially small while the squared
matrix-to-density coefficient grows exponentially. Compact smoothing of
the corners at width much smaller than e^2 preserves these bounds with
harmless constant changes.

This is an auxiliary convex-current diagnostic, not an actual native
sharp-failure family. It proves that tiny contact-label observation risk
alone cannot replace the missing face-current estimate. In particular a
polynomial coefficient bound proved for true small velocity jump segments
cannot be reassigned to this canonical cofactor matrix.

## 7. Concrete remaining obligation

The native construction supplies exact binary plateau labels and a small
full original jump budget on genuine contacts. Its centre mean has H1
regularity; SCT35, and the separately investigated intrinsic exposed-face
representative, identify its value on compatible canonical occupations.
Neither value statement controls the off-contact cofactor face current.

A closing estimate must now do one of the following concrete jobs: bound
the C11--12 extension discrepancy by the actual native birth/receiver
budget; produce a gauge-invariant coloured current whose face transfers
already use the true plateau label; or prove a native-specific constraint
which excludes opposite-colour faces carrying that current. C6--10 show
the exact terms to retain. No generic Sobolev representative or uncoloured
matrix-density argument has been used to declare them paid.
