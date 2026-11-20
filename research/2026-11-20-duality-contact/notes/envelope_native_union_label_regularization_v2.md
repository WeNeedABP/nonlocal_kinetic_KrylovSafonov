# NLR35 — Native union birth and Sobolev regularity of the genuine contact label mean

20 November 2026. Author: `/root/envelope`.
**Written auxiliary theorem, version 2; independent review requested.**
The unrestricted target remains open. The regularized label below can be
mixed. No conclusion that it is binary, no original-law reassignment,
and no common spatial component is asserted.

This is a native use of PFK35, rather than an arbitrary smooth-feature
application. The perturbing feature is the actual original scalar field.
Its derivatives need not be bounded uniformly: its original equation and
the positive union birth pay its entire nonlocal composition defect.

## 1. Inputs and conventions

Use the fixed-strip native classical diagonal and full original receivers
of NCI, blob `c45d18bd327ed2d39805ddb4a85b829cb6dd9aa8`, and LPB, blob
`c591ecec4c62239a4c9f26567af3cba1280250a2`. The forward convention is the
same fixed time/space reflection used in SRD35,
`envelope_signed_raw_height_duality_log_tail_price.md`, blob
`bb6255911310755104b0321499c154c5bac368fb`:

    Y=partial_t+v dot grad_x,
    L_k f=(1/2) integral delta_w^2 f k(w)nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,
    YW_n-L_(k_n) W_n=h_n,
    lambda<=k_n(t,a,w)=k_n(t,a,-w)<=Lambda.                (N1)

At each fixed alpha, the original classical index is chosen sufficiently
late so that `||h_n||/alpha` tends to zero on every declared source compact.
All envelope contacts are confined to those original classical sources
before any native limit is taken. The actual original exterior values
remain in every operator and every squared jump integral below.

The relevant convex constructions are PND35,
`ebbf244de082db52f75b9aa725eef4035eb4cd9f`, FNC35,
`640b3bba2df20341e969bb3a0020dda7ae754bcf`, and PFK35,
`alternative_primal_feature_contact_kernel_and_compactness.md`, blob
`08adde14771b96c0d5b1f31801d25a60a533fb3a`. Their exact full-primal
Danskin and saddle arguments will be applied, with the one-sided source
reserve proved here replacing an absolute source bound.

For the final finite-domain assertion use the simultaneous native Gamma
limits in EPI32,
`research/2026-11-19-morning-continuation/notes/native_extended_native_potential_supersolutions.md`,
blob `8c218a21e0987fd8a33ace309f21f89b049754a7`, after the same fixed
coordinate reflection. Its two nonnegative limits `H_0,H_1` have disjoint
finite domains. This is an inherited result, not proved anew here.
The label-normal face balance LFB35, blob
`20d4bce2b0f93009e72f1b5f18f8af535523dfed`, remains a relevant warning:
regularity of a mean label does not erase a mixture of genuine labels.

## 2. The signed union has a uniform logarithmic lower tail

Suppress n and put

    R_0=W/alpha,        R_1=(1-W)/alpha,
    R^U=W(1-W)/alpha.                                    (N2)

On the fixed strip LPB gives, globally on the original receiving phase,

    R_i(t,a)>=-ell_alpha(t,a),
    ell_alpha<=K[1+L_gamma(r_t(a))],
    gamma=2alpha,       L_gamma(r)=(r^gamma-1)/gamma.       (N3)

Here `r_t` is any one of SRD's fixed equivalent transported phase norms;
constants may depend on the declared strip and norm. The classical
stage is chosen after LPB's possibly exponentially large exterior radius.
No new exterior bound is postulated.

The two inequalities in N3 give
`-alpha ell<=W<=1+alpha ell`. The concave polynomial `w(1-w)` therefore
satisfies

    R^U>=-ell-alpha ell^2
        >=-C[1+L_(2gamma)(r_t)].                         (N4)

For the second step use

    L_gamma(r)^2=(2/gamma)[L_(2gamma)(r)-L_gamma(r)],
    2alpha/gamma=1.

Thus the squared union still has a uniformly integrable logarithmic-power
negative tail, now of exponent `4alpha`. Take this exponent below one
fixed number less than `min(1,sigma)`. At each fixed classical stage
the original union is bounded; in the native estimates N4 pays its entire
negative tail without a factor `1/alpha` loss.

There is also the exact global upper comparison

    R^U<=R_0,                 R^U<=R_1,                  (N5)

because the differences are respectively `W^2/alpha` and
`(1-W)^2/alpha`. Hence any legal active representation giving the local
upper bound for either raw envelope in PND also gives an upper bound
for the union envelope. No martingale identity for the union has to be
invented to obtain that bound.

## 3. The exact positive original birth

Define the nonnegative full original birth

    B_alpha(t,a)=(1/alpha) integral
                     |W(t,a+(0,w))-W(t,a)|^2 k_a(w)nu(dw). (N6)

The original chain identity, with all tails, is

    (Y-L_k)R^U=(1-2W)h/alpha+B_alpha.                    (N7)

Indeed `L_k(W^2)=2W L_k W+integral |Delta_w W|^2 k nu`.
This fixes the sign: the birth is favorable for a lower convex envelope
in the `Y-L` convention. It is not discarded as a small source.

Choose one smooth bounded real function g that equals the identity on
`[-1/4,5/4]`, with bounded first and second derivatives. Set

    u=g(W).

The genuine all-tail Taylor remainder gives

    (Y-L_k)u=g'(W)h-J_g,
    J_g=integral[g(W_receiver)-g(W)-g'(W)Delta_w W]k nu,
    |J_g|<=C integral |Delta_w W|^2 k nu
          =C alpha B_alpha.                             (N8)

Consequently, for fixed `0<delta<=1` and `|eta|<=2`, the literal original
perturbation

    R_eta=R^U+delta eta u

satisfies, at every declared contact source,

    (Y-L_k)R_eta
       >=(1-C delta alpha)B_alpha-epsilon_n,
    epsilon_n=C_K ||h_n||/alpha ->0.                    (N9)

The constant `C_K` uses the local bounded range of W on the fixed legal
contact compact. There is no extra `O(delta)` source in N9. Taking
alpha sufficiently small retains at least `B_alpha/2`. This argument
requires no uniform bound on any original derivative of W.

## 4. An optional separating family on labelled phase space

To obtain a canonical entire contact kernel, choose smooth bounded
functions `psi_m(a,u)` that separate probability measures on every
compact labelled phase set. They can be compactly supported in a and
smoothly extended over the bounded range of g. Choose positive weights
`a_m` summable in all the bounded derivative norms appearing below.
For an independent fixed `0<tau<=1` and `xi in [-2,2]^N`, put

    V_xi(a,W)=sum_m a_m xi_m psi_m(a,g(W)),
    R_(eta,xi)=R^U+delta eta g(W)+tau V_xi(a,W).           (N10)

The weights can be chosen so that

    |(Y-L_k)V_xi(a,W)|<=C[1+|h|+alpha B_alpha]            (N11)

uniformly in xi. Here is the full composition estimate. For a smooth
bounded `Psi(a,r)=psi(a,g(r))`, subtract its linear r-increment from
each jump. On `|w|<=1`, Taylor's formula in `(v,r)` bounds the remaining
paired expression by

    C[|w|^2+|Delta_w W|^2+|Delta_-w W|^2].

The first-order v terms cancel under the original even row. On
`|w|>1`, boundedness of Psi and its r-derivative gives the same bound
with `|w|^2` replaced by one, using `|Delta W|<=1+|Delta W|^2`.
The original h multiplies `Psi_r`; the explicit transport term is
`v dot grad_x Psi`, bounded by the chosen phase-support norms. Integrating
these bounds proves N11. It uses no derivative of the row.

For alpha small, N9--11 imply

    (Y-L_k)R_(eta,xi)>=B_alpha/2-epsilon_n-C tau.          (N12)

The unperturbed case `tau=0` suffices for all label-mean regularity and
birth estimates below. Fixed positive tau is used only for canonical
kernel uniqueness and strong convergence of all its moments. Bounds
for the native label mean can be chosen uniform for `0<=tau<=1`.

## 5. Full-primal envelope and the ordinary-center reserve

Fix `c>0` and a transported positive quadratic

    q(t,a)=c a^T Qbar(t)a/2,        Yq=0.

The original exterior can be merely Borel. Regularize the WHOLE obstacle
by a common cutoff, rather than adding a possibly Borel feature to a
continuous base. Write `V=delta eta g(W)+tau V_xi(a,W)` and choose one
constant `B_*` with `|V|<=B_*` for all declared parameters. If
`ell_-(t,a)=-C[1+L_(4alpha)(r_t(a))]` is the lower floor N4, set

    g_(eta,xi)(t,a)=q(t,a)+chi(t,a)[R^U(t,a)+V(t,a)]
                         +(1-chi(t,a))[ell_-(t,a)-B_*].

Here chi is smooth, equals one on the entire common legal contact compact
and a neighborhood, and is supported inside the original classical
region. Then g is continuous, is affine in every feature parameter,
agrees with the ORIGINAL obstacle near every contact, and satisfies
`g_(eta,xi)<=q+R_(eta,xi)` globally for all parameters. It has the common
lower bound `q+ell_- - B_*`. The contact compact is determined from this
lower bound and the N5 upper witnesses BEFORE choosing chi. Thus the
construction is not circular. All original receiving gaps below use
`R_(eta,xi)`, not its cutoff extension. Write

    Gamma_(eta,xi)=conv(g_(eta,xi)),
    K_(eta,xi)=Gamma_(eta,xi)-q.                          (N13)

All the preceding bounded perturbations have a common size independent
of the native stage. N4, N5 and the PND local upper bound confine every
supporting normal and every positive-weight genuine contact to a common
compact. The common cutoff can therefore be fixed after this compact is known,
and its transition lies inside the original classical source region.

At an ordinary differentiability point, let mu be any optimal probability
measure with full mean phase equal to the center z. PFK's fixed-measure
time comparison and common contact normal give the exact identity

    YK_(eta,xi)(t,z)=integral YR_(eta,xi)(t,a)dmu(a).       (N14)

Define at each original contact the full positive and negative paired
curvatures `P_K,N_K` and the true receiving gap D as in PFK10. The
global N4 lower tail and contact bounds give `N_K<=C_c`. Combining N12
with the original receiving decomposition gives

    YK >= integral[P_K+D+B_alpha/2]dmu
                                      -C_c-epsilon_n-C tau. (N15)

For every nonnegative smooth compact center-time test chi,

    integral chi integral[P_K+D+B_alpha/2]dmu dt dz
       <=(C_c+epsilon_n+C tau) integral chi
                                             -integral K Ychi. (N16)

The last expression has a bound uniform in the native stage and in all
feature parameters. All stable marks remain in P_K, D and B_alpha.
The operator has not been applied to q or Gamma separately at infinity.
The original receiving gap is unchanged by subtracting the actual bounded
feature perturbation from K, exactly as in FNC/PFK.

## 6. Native mean label: H1 in both x and v, and strong compactness

At almost every native parameter eta, every optimal measure has the SAME
mean label

    b_n(t,z,eta,xi)=integral g(W_n(t,a))dmu(a),
    partial_eta Gamma=delta b_n.                         (N17)

This is the ordinary one-coordinate envelope theorem. Uniqueness of the
entire measure is unnecessary for N17.

Gamma is convex in the full phase center and concave in eta. Its center
slopes and its eta slope are uniformly bounded on the declared nested
compacts. The PND/PFK saddle identity therefore proves

    b_n bounded in L2_loc(time,eta,xi; H1_center),          (N18)

where `H1_center` contains BOTH spatial and velocity derivatives. Its
constant may depend on c, delta and the local margins, but not on n or
alpha, and can be chosen uniformly for `0<=tau<=1`.

The one-sided derivative in N15 and the local phase slope bound give
uniform local BV in time for Gamma. The bounded parameter slopes and
summable feature tails give strong local `L1` compactness of Gamma as in
PFK5. Coordinate concavity in eta then gives, after a subsequence,

    b_n -> b strongly in every finite local Lq
                         on the joint center-feature carrier. (N19)

This is a direct regularization of the actual native contact label mean.
No uniform classical derivative of W enters its proof. The limit b lies
in `[0,1]`, but can take values strictly between zero and one.

For fixed positive tau, the separating labelled features additionally
select a unique entire labelled contact measure for product-almost every
parameter. PFK's mass/full-mean-phase perturbation proof gives at most
`2d+1` positive atoms; there is no extra mean-label constraint. The same
concavity compactness argument gives strong convergence of every labelled
moment and almost-everywhere weak convergence of the labelled kernels.
For a vanishing tau sequence, that stronger conclusion is not asserted;
N18--19 for b remain uniform.

## 7. Genuine binary atoms and same-colour original receiving heights

At every contact, the supporting plane and compact contact bounds give
`R^U(t,a)<=C`. N3 gives `-C alpha<=W(t,a)<=1+C alpha`. If W is in
`[0,1]`, then `W(1-W)>=min(W,1-W)/2`; outside that interval N3 already
controls its distance. Hence

    dist(W(t,a),{0,1})<=C alpha.                         (N20)

For small alpha, g is the identity at all these contacts. Assign each
contact its nearest label `i in {0,1}`. Both its label discrepancy and
its genuine normalized same-colour height satisfy

    |W(t,a)-i|<=C alpha,       R_i(t,a)<=C.                (N21)

The barriers in EPI are bounded on this fixed compact. Thus these atoms
have uniformly bounded nonnegative EPI height of their own colour. Along
the same simultaneous Gamma subsequence, every limiting labelled atom
belongs to the exact finite domain of its own H_i. The two domains are
disjoint. This support assertion uses the genuine original atoms, not
their mean phase.

There is a stronger receiving identity. For every original receiver y,

    R_i(y)=R^U(y)+|W(y)-i|^2/alpha
       <=R^U(y)+2|W(y)-W(a)|^2/alpha+C alpha.             (N22)

The second term is paid by B_alpha. On every fixed mark annulus
`r<=|w|<=R`, the original union receiver values are paid by the same
P_K+D budget: pair the two receivers, use the bounded contact level,
and discard only the positive/negative terms in their correct directions.
N4 bounds their negative part on this compact receiving set. Consequently
N16 and N22 give a uniform bound for the nonnegative EPI same-colour
receiving height integrated in the labelled contact kernel, on each such
annulus. The constant `C alpha` is integrated only over a finite annulus;
it is not multiplied by the infinite small-mark mass.

For fixed positive tau, pass by the joint kernel convergence and the
spacetime Gamma lower bound. The nonnegative varying-integrand Fatou
argument used in EPI/VCP gives, on every compact center-feature patch,

    integral sum_i mu_i(t,z,eta,xi;da)
             integral_(r<=|w|<=R) H_i(t,a+(0,w))nu(dw)
                  dt dz d eta d pi(xi) < infinity.       (N23)

Taking countably many annuli shows that for almost every retained
labelled original atom `(x_a,v_a,i)`, the entire original velocity fiber
`H_i(t,x_a,v)` is finite for Lebesgue-almost every v. Two positive atoms
of opposite labels at the same center cannot have exactly the same
original spatial position on that full-measure carrier: their two
full-measure finite velocity fibers would intersect, violating EPI's
disjointness. No quantitative spatial separation is claimed from this
ordinary-time conclusion alone.

The simpler square label estimate also follows directly from N8:

    integral chi integral mu(da) integral
       |g(W_receiver)-g(W(a))|^2 k_a nu <=C alpha.         (N24)

N23 is stronger than N24 for finite-height purposes; a receiving label
merely tending to i would not by itself bound its height divided by alpha.

## 8. Remaining mathematical obligation

The kernel is composed of genuine asymptotically binary original atoms,
and its mean label is Sobolev regular in both center space and velocity.
Those statements do not force the mean label to be binary. A measure can
mix two separated genuine colours while its mean phase and mean label
vary smoothly through changes of weights. The full-mean simplex
diagnostic in PFK still applies to this inference.

Nor does the feature response identity become a physical kinetic law:

    Y b_n=delta^(-1) partial_eta
                           [integral YR_(eta,xi)dmu].    (N25)

The derivative is in the external label parameter. N16 bounds its
undifferentiated source, including the positive original birth, but not
an arbitrary physical contact-current trace. The exact next obligation
is a source-sensitive estimate on the mixed-label variance or on its
physical communication, using the SAME reserve N16 and original
receivers N22--23. Generic normal-image absolute continuity is not
needed and is not claimed.


## Version record

Version 1 is preserved without changes in
`envelope_native_union_label_regularization.md`, exact blob
`fb271c352738744f27d92817081453b63812a28f`. Version 2 makes the common
whole-obstacle cutoff explicit after `/root/duality_alternative` identified
that the original exterior label features may be merely Borel. The
original source identities, birth reserve, and full original receiving
values are unchanged.
