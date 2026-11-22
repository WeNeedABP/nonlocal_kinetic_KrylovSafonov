# One actual physical carrier after collapsing residual excursions

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **COL35**.
Status: **proved auxiliary weak-law and native-feature identities; audit requested**.

The independent exponential residual intervals can be collapsed exactly
in the physical occupation equation. The resulting row is measurable,
even, and uniformly comparable to the full stable row. Its constants do
not depend on the observation mesh, classical stage, or number of held
controls. The actual true terminal measure is retained, together with
an explicit signed auxiliary-exit correction. This is an equation for
the EXISTING physical carrier, not an assertion of uniqueness or a new
rough-row process construction.

There is an important distinction between a deterministic native feature
and an immutable entrance bit. A common feature multiplies every latent
held-control occupation in the same way and therefore closes with the
pooled effective row. Separate entrance-color laws need not project to
that same row. The note also proves that one common original native
feature has paid full action on both own-height populations.

## 1. Exact input law and full receiver conventions

Use the all-order, EVEN IPB35 law,
`communication_independent_poisson_balanced_full_native_law.md`, exact
**8de427d5326bea10958946dce12d203798c73ef0**, audited at
**29520e2030ec3b64091fafabbf7681af60e7ffd1**. Fix one classical stage,
one finite constant-row library, and one physical observation mean h.
Every physical piece has generator

    A_c=Y+L_c,   Y=partial_t+v.grad_x,
    0<c<lambda,   nu(dw)=|w|^(-d-sigma)dw,
    0<sigma<2.

The following residual piece freezes calendar time and position and
has its previously selected CONSTANT even row b_I(w), with

    0<eta0<=b_I(w)=b_I(-w)<=M.                         (C1)

The row index I is selected at the physical birth, before that piece's
fresh noise, and is held through the ensuing residual piece. The two
durations are independent Exp(mean h). All stable marks remain present.
The entire experiment stops at its first genuine guard exit or at
calendar T, with its complete original terminal receiver. Calendar
completion occurs only in a physical piece.

Let n_I be physical spacetime occupation with held next-row index I,
n=sum_I n_I, and let a be actual residual spacetime occupation. These
are finite positive measures. The exact BVO35 identities are used below:

`communication_balanced_base_clock_and_velocity_observer_domination.md`,
exact **72ae0e9d9b54803536b6d2fecfb458e43e7f9c50**, audited at
**79ec25bf9fa1bf67ceb784c51c516ab102fea65f**.

For the constant row I let P_u^I be its full velocity semigroup and
let R_h^I be its probability resolvent,

    R_h^I=(1/h) int_0^infinity exp(-u/h) P_u^I du.      (C2)

The observation compensator gives actual residual-start measure n_I/h.
Completing a residual interval virtually, by its SAME constant row up
to its independent exponential observation, gives

    a_tilde=sum_I (R_h^I)^*n_I=a+e_a,
    e_a>=0,   ||e_a||=h p_a,                         (C3)

where p_a is the probability of true auxiliary termination. The base
(t,x) of e_a is exactly h times the base distribution of that exit.
No original source is assigned to the virtual continuation.

Write mu0 for the initial phase law, kappa_p for the actual physical
terminal law, and kappa_a for the actual auxiliary terminal law. Thus
kappa_p+kappa_a is the true terminal probability law, and ||kappa_a||=p_a.
The physical terminal law includes calendar T and every noncalendar
physical guard exit.

## 2. A uniform all-order upper bound for each constant residual kernel

For every even row satisfying C1 its velocity heat kernel obeys

    p_u^I(w)<=C u/(u^(1/sigma)+|w|)^(d+sigma)
             <=C u |w|^(-d-sigma),    w!=0.           (C4)

Only the constant-row statement is needed. Here is a direct proof,
including the all-order extension of SRA35 Section 4. Split off an
isotropic eta0/2 stable process. Its density is comparable with

    q_r(w)=C_r r^(-d)(1+|w|/r)^(-d-sigma),
    r=u^(1/sigma),

where C_r is the fixed normalizing constant, independent of r. This is
the usual constant isotropic stable density estimate, also used in
SRA35. Equivalently it follows from the velocity marginal estimate for
the constant isotropic kinetic kernel in Hou--Zhang,
arXiv:2410.18614v2, Theorem 1.1 and Lemma 1.5:
https://arxiv.org/html/2410.18614v2 .
No state-dependent kernel theorem is invoked.

Split the remaining Levy process at |w|=r. Its small compensated marks
have uniformly bounded fixed exponential coordinate moments after
division by r, because for each fixed theta and coordinate j,

    u int_(|w|<=r)
      [exp(+-theta w_j/r)-1-+theta w_j/r] b(w)nu(dw)
                                                       <=C_theta. (C5)

The paired signs in C5 mean either consistent choice. The estimate is
the second-order exponential remainder and uses sigma<2. Evenness
ensures that this truncation introduces no deterministic annular drift.
Consequently all fixed polynomial moments of this small-mark increment
divided by r are uniformly bounded. The polynomial translation bound
for q_r then shows that convolution with the isotropic floor preserves
an upper bound C q_r.

The remaining large marks form a compound Poisson law of parameter
bounded structurally. Its one-jump density is at most C q_r; the lower
floor left in the excess row ensures the normalizing large-mark rate
is bounded below structurally as well. The elementary convolution bound
q_r*q_r<=C q_r and the Poisson series preserve the same upper estimate.
This proves C4 uniformly over all merely measurable even mark rows C1.
All complete receiving tails have been included.

Integrating C4 in C2 gives an even probability density satisfying

    R_h^I(w)<=C h |w|^(-d-sigma),     w!=0.             (C6)

There is no atom at zero: the full isotropic floor already supplies
a density at every positive time, and the exponential duration is
positive almost surely. Its possible integrable density singularity
at zero causes no problem.

For sigma<1 the same upper bound also holds for the literal
UNCOMPENSATED non-even constant rows of SBV/SRA. In that case use the
bounded exponential moment of total small-jump variation in SRA rather
than C5. The resulting collapsed row need not be even. The main theorem
here uses C1 and therefore retains source evenness for every sigma.

## 3. Exact collapse, including the actual and virtual terminal laws

Every surviving residual observation is a new physical birth. Its
counting measure is a/h. Every physical observation is an auxiliary
start, with counting measure n/h. Summing the true physical Dynkin
identities against a bounded smooth spacetime test phi gives

    int A_c phi dn
       =<kappa_p-mu0,phi>+(1/h)<n-a,phi>.             (C7)

This formula includes the full physical terminal receiver; there is no
discarded source or time boundary. Compact smooth tests suffice, and
bounded-generator approximation gives the stated bounded version.
The physical count is integrable by IPB, so the summed identities are
legitimate before any native estimates.

By C3,

    sum_I (1/h)int(R_h^I phi-phi)dn_I
                                    =(1/h)<a+e_a-n,phi>.

Adding this to C7 yields the EXACT single-carrier weak identity

    int A_c phi dn
      +sum_I (1/h)int(R_h^I phi-phi)dn_I
                   =<kappa_p+e_a/h-mu0,phi>.          (C8)

The measure e_a/h has a direct endpoint interpretation. Conditional
on the unique true auxiliary exit, continue its same held constant
row until the independent exponential observation. Memorylessness
identifies the mean remaining occupation divided by h with that full
virtual endpoint law. Hence put

    kappa_a_tilde=e_a/h,
    rho_a=kappa_a_tilde-kappa_a,
    ||rho_a||_TV<=2p_a.                              (C9)

In particular the right side of C8 is equivalently

    <kappa_p+kappa_a-mu0,phi>+<rho_a,phi>.            (C10)

The original true terminal height ledger remains the one for
kappa_p+kappa_a. C9--C10 compare only bounded tests. They neither
replace the true exit height by its virtual value nor supply a source
inequality beyond the legal region.

Let pi_I=dn_I/dn, chosen as Borel Radon--Nikodym versions, and define

    q_eff(z,w)=c+sum_I pi_I(z) R_h^I(w)/(h nu(w)),
    nu(w)=|w|^(-d-sigma).                             (C11)

At n-null sources extend this row arbitrarily within the same bounds.
C6 shows

    c<=q_eff(z,w)=q_eff(z,-w)<=c+C.                   (C12)

These constants depend only on the structural parameters in C1 and c,
not on h, the classical stage, or the finite library cardinality. The
resolvent part is a finite jump measure of total mass 1/h. For sigma>=1
its symmetric compensated and uncompensated paired descriptions agree;
there is no hidden first-order drift. Therefore C8 becomes

    int (Y+L_(q_eff))phi dn
             =<kappa_p+kappa_a_tilde-mu0,phi>
             =<kappa_p+kappa_a-mu0,phi>+<rho_a,phi>. (C13)

This is an equation for the EXISTING physical occupation n. It does not
claim a Markov projection theorem, uniqueness for q_eff, or density
regularity of n. The finite latent index has been integrated out only
through the exact conditional weights in C11.

Inside the open calendar strip (0,T), the initial and completion-time
terms vanish for supported tests. The remaining killing measure
kappa_p_noncalendar+kappa_a_tilde is nonnegative, of total mass p_p+p_a.
If one instead writes the actual receiver law, its additional signed
correction is exactly rho_a. Neither formulation drops a time edge.

## 4. Native action and the held-index distinction

For a bounded smooth original feature G define its full paired
curvature and unit-row energy by

    J_G=(1/2)int |delta_w^2 G|nu(dw),
    Gamma_1 G=int |G(z+(0,0,w))-G(z)|^2 nu(dw).

If the actual IPB resources give

    int[|YG|+J_G+Gamma_1 G]d(n+a)<=D_G,               (C14)

then C12 immediately gives the SAME-CARRIER estimate

    int[|(Y+L_(q_eff))G|+Gamma_(q_eff)G]dn
                                                        <=C D_G. (C15)

For the native exponential feature on its own-height law, D_G=O(alpha)
by IPB I21. No receiver comparison between n and a is needed for C15.
In particular every small and large effective mark is paid.

The latent identity is particularly simple for this deterministic
phase feature: for every index I the weighted physical measure is
G n_I. Summing any full generator/product-rule test therefore gives
the same q_eff for the pair (n,Gn), with the exact native drift and
jump cross terms retained. This remains true if G is nonlinear or soft.

By contrast, if n_i denotes the phase occupation of an IMMUTABLE
initial color i, its conditional held-index weights dn_(i,I)/dn_i may
differ between colors. One cannot infer that each n_i separately has
row q_eff from C13. Even a common extended-state policy does not justify
that additional projected claim. The deterministic native feature is
the reason the weighted weak identity closes here.

For clarity, the residual contribution also has direct stopped-excursion
bounds. For 0<=G<=1, stopped Dynkin and C9 imply

    sum_I (1/h)int |R_h^I G-G|dn_I
                 <=sum_I int |L_I G|da_I+p_a,         (C16)

where a_I is actual residual occupation with held index I. The stopped
square identity likewise gives

    sum_I (1/h)int E|G(v+W_E^I)-G(v)|^2 dn_I
       <=2 sum_I int[Gamma_I G+2|L_I G|]da_I+2p_a.   (C17)

Here E is the full independent Exp(h) duration. At a true exit compare
the bounded virtual value only with the bounded actual exit value.
The factors two allow this one correction. No source after exit is
used. C16--C17 are supplementary; C15 already follows from full actual
paired resources and C12.

## 5. A common original feature on the two own-height populations

This section supplies the common G needed in C14 when the two starting
populations use different own-height ledgers. The sender-only product
argument was pointed out independently by `/root/contact_envelope`.

Let F0,F1 be the complete ZBU32 heights, and put

    G_i=exp(-alpha F_i/2),   C_prod=G0 G1.

Use the actual own-height guard F_i<H_alpha with

    F0+F1>=d_sep/alpha,
    H_alpha=d_sep/(4alpha),                           (C18)

where d_sep>0 is a fixed lower bound valid for small alpha and large
classical stage. The exact ZBU source is

`../../2026-11-19-morning-continuation/notes/
zero_birth_original_anchor_union_law.md`,
blob **13364903477669cc33c67f721b252a011b191c57**,
identified by its exact ZBU32 text and hash if the historical path is
resolved differently by the repository catalog. The formula used here
is its ZBU6 and the product lower bound is ZBU13. No envelope value
replaces these original complete fields.

For any full receiver, write Delta for its first increment. The exact
identity

    G1(sender) Delta G0
          =Delta C_prod-G0(receiver) Delta G1        (C19)

uses only the SENDER denominator. On the color-1 live law it is at least
g_*=exp(-d_sep/8)>0. Since 0<=G0(receiver)<=1, C19 proves

    Gamma_1 G0<=C[Gamma_1 C_prod+Gamma_1 G1].         (C20)

The paired product identity is

    G1 delta_w^2 G0
      =delta_w^2 C_prod-G0 delta_w^2 G1
        -Delta_+G0 Delta_+G1-Delta_-G0 Delta_-G1.      (C21)

Integrating, using Cauchy--Schwarz and C20, gives

    J_G0<=C[J_Cprod+J_G1+Gamma_1 C_prod+Gamma_1 G1].  (C22)

Finally

    YG0=(Y C_prod-G0 YG1)/G1.                        (C23)

There is NO requirement that G1 at a distant receiver stay above a
positive constant. Thus every genuine tail receiver is included.

Here are the product bounds needed for these formulas. Write the two
opposite-anchor barrier corrections as b0,b1, and the ZBU classical
cutoff as E_j. Cancellation of the raw field gives exactly

    C_prod=exp[-(1+b0+b1+2E_j)/2].                    (C24)

ZBU4 bounds |Y b_i|+J_(b_i) by C alpha globally on the source strip.
The barrier is exp(alpha ell(d)), with ell smoothed only at bounded
radius and equal to log at large radius. Its radial derivative bound
and the velocity-Lipschitz property of d give, uniformly in the sender,

    |Delta_w b_i|<=C alpha |w|,                    |w|<=1,
    |Delta_w b_i|<=C alpha log(2+|w|)(2+|w|)^alpha,
                                                        |w|>1.

For 2alpha<sigma/2 these inequalities imply Gamma_1 b_i<=C alpha^2.
The ZBU cutoff obeys

    J_(E_j)<=C M_j R_j^(-sigma),
    Gamma_1 E_j<=C M_j^2 R_j^(-sigma),

and its material derivative is zero on the chosen live source box for
large j. The argument 1+b0+b1+2E_j is globally bounded below by d_sep.
Taylor's formula for its exponential, with bounded first and second
derivatives on that range, now proves

    |Y C_prod|+J_Cprod+Gamma_1 C_prod
       <=C alpha+C(M_j+M_j^2)R_j^(-sigma)             (C25)

on the live box. This controls complete receivers, including the
cutoff annulus and exterior. Since M_j<=C(1+R_j)^alpha, its extra term
tends to zero at fixed small alpha. Choose j large enough to make it
o(alpha), in the established order. There is no exterior source claim.

IPB pays the original own G1 resources on its color-1 law, whose clock
is structurally bounded. C20--C25 therefore transfer O(alpha) full
material, paired-curvature and energy budgets to the common G=G0 on
that law. Its color-0 law already pays those same G0 resources directly.
The pooled actual law consequently satisfies C14 with D_G=O(alpha),
and C15 is valid for this ONE shared native feature.

The same product identity transfers first-increment variation when
the sigma<1 SBV version is used. It does not add that resource at other
orders.

## 6. Fixed feature separation, honest exit order, and exact remaining scope

The guards C18 give a pointwise fixed gap on the two live populations:

    G0>exp(-d_sep/8)             on live color 0,
    G0<=exp(-3d_sep/8)           on live color 1.      (C26)

This follows just from the original heights and their global sum. It
does not require a receiver floor or an approximate immutable-label
replacement. Choose the legal source/velocity boxes, then the classical
stage, library and h as in IPB/KVO. With H_alpha as above, velocity
radius of order alpha^(-1/sigma), bounded initial heights, and fixed
T, the genuine noncalendar exit mass p_p+p_a is O(alpha). Its height
part uses the full true terminal-height ledger; its box part uses the
full stable maximal estimate and the direct natural-clock bound.
The common product estimates C25 may be imposed simultaneously by
enlarging the classical stage before choosing h.

Thus the pooled physical carrier has all of the following at once:

* the exact weak equation C13 with a uniformly stable comparable even
  row and an explicit true-exit correction;
* full O(alpha) action and energy of one deterministic native feature;
* two live source populations on separated fixed levels of that feature;
* actual source and receiver values, without a projected common-row
  assertion for their immutable entrance labels.

NPC35's same-prior posterior can now be formed from this physical n and
this G. Its O(h alpha) conditional-variance premise holds at observation
ages comparable to the ACTUAL implementation h, through the physical
reference-piece calculation. This observation does not make that bound
uniform at an unrelated age, nor does it choose h uniformly from alpha.
The signed current and the moving-feature product reaction must still
be combined at their exact observer ages. Fine spatial communication,
and hence the unrestricted target, remain unresolved by this note.

