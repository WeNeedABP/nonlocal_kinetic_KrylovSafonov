# Compact entropy chains in the completed weighted chart

Date: 2026-11-03. Author: `/root/entropy_gate`.
Status: complete auxiliary derivation; independent audit requested.
This constructs the chain in its OWN chart. It neither imports the
old TEC chart identity nor identifies a source-history restriction
with a normal subcurrent. The active current and the completed total
current are carefully distinguished below.

## OCC1. Data, entropy sources, and the extra time stretch

Use TCM's nonnegative ACTIVE measure nu, supported in |v|<=R and a
fixed compact spatial strip, and its two exterior cemetery measures
at c_+=M and c_-=-M, M>R. Let

    mu^tot=nu+C^+ delta_M+C^- delta_(-M)

be the total positive phase measure. TCM gives exact mass and momentum
conservation, constant finite mass M_0, bounded positions, and bounded
velocities |v|<=M. Its raw hinge H is convex with moment Hessian

    D^2H=[[P,-j],[-j,rho]].

Assume additionally that, for each eta in C_c^2(R), the TOTAL entropy
moments satisfy a genuine finite-source identity

    partial_t rho_eta+partial_x j_eta=s_eta,
    rho_eta=integral eta(v)mu^tot(dv),
    j_eta=integral v eta(v)mu^tot(dv),                 (OCC1)

and that one finite positive time measure beta gives

    timeproj |s_eta| <= A_eta beta,
    A_eta<=C ||eta||_(C^2),                          (OCC2)

with a fixed velocity range and fixed cutoff constants understood.
FPE's compact-test equation and TCM's explicit signed sources provide
precisely such a beta; see OCC7. No absolute continuity of beta in
physical time is assumed.

Define the cumulative entropy and cumulative source

    C_eta(t,x)=integral_(y<=x) eta(v)mu_t^tot(dy,dv),
    G_eta(dt,x)=s_eta(dt,(-infinity,x]).

Distributionally,

    partial_x C_eta=rho_eta,
    partial_t C_eta=G_eta-j_eta,
    |G_eta(dt,x)|<=A_eta beta(dt).                  (OCC3)

The required chart potential is

    F(t,x)=H(t,x)+integral_(s<=t)(t-s)beta(ds).      (OCC4)

Thus D^2F is the positive moment matrix plus beta(dt)dx in its
time-time entry. This time stretch is REQUIRED for general finite
entropy sources. TCM alone cancels only the mass and momentum
sources; it does not make C_eta continuous through an arbitrary
entropy-source atom.

For example, a smooth spatial population at velocity zero can split
at one deterministic time into equal velocities +1 and -1. Its mass
and momentum sources vanish, so its raw hinge can have a bounded
Hessian. Yet a compact eta with eta(0)=0 and eta(+-1)=1 has an entropy
CDF jump. OCC4 includes that atom in beta and opens a time fiber in
the chart. This free diagnostic is not an original-row counterexample.

## OCC2. A common synchronized smooth chart and its determinant

Convolve the whole phase data, C_eta, s_eta and F by the SAME spatial
Gaussian and time probability kernel. At every positive pair of
scales the moment data are ordinary smooth densities. To simplify
notation suppress the scales. Write beta for its smoothed time
density and put

    A=Id+D^2F=[[1+P+beta,-j],[-j,1+rho]],
    pi=rho P-j^2=(1/2)integral (v-w)^2 mu^tot(dv)mu^tot(dw),
    J=det A=1+rho+P+pi+beta(1+rho).                (OCC5)

Every term in the last expression is nonnegative. In particular
rho/J<=1, pi/J<=1 and beta(1+rho)/J<=1. Let S=Id+grad F and let G
be its 1-Lipschitz inverse. Standard finite convex extensions can be
used on a larger chart box, exactly as in CBL/TCM. The relevant chart
images remain in one compact set whenever the total masses and beta
are uniformly bounded along the approximation under consideration.

## OCC3. The compact entropy pullbacks are uniformly Lipschitz

Define c_eta=C_eta composed with G at every positive smoothing.
From OCC3 and the adjugate of A,

    partial_(y_1)c_eta
       =[G_eta(1+rho)-j_eta+rho_eta j-rho j_eta]/J,

    partial_(y_2)c_eta
       =[G_eta j+rho_eta+rho_eta P-j_eta j+beta rho_eta]/J. (OCC6)

Here y=S(t,x). The following two exact pair identities supply the
necessary cancellation:

    rho_eta j-rho j_eta
       =(1/2)integral [eta(v)-eta(w)](w-v) mu^tot(dv)mu^tot(dw),

    rho_eta P-j_eta j
       =(1/2)integral (v-w)[v eta(w)-w eta(v)]
                                             mu^tot(dv)mu^tot(dw). (OCC7)

Consequently their absolute values are bounded respectively by
Lip(eta) pi and [||eta||_infinity+M Lip(eta)]pi. Also

    |rho_eta|<=||eta||_infinity rho,
    |j_eta|<=M||eta||_infinity rho,
    |j|<=M rho,
    |G_eta|<=A_eta beta.

Dividing each term in OCC6 by OCC5 proves

    ||grad c_eta||_infinity
       <=C_M[||eta||_infinity+Lip(eta)+A_eta].       (OCC8)

The bound is independent of the observation scales and of whether
beta has atoms before smoothing. No inverse-gap estimate is needed:
the differences of the SMOOTH entropy eta supply the missing gap
in OCC7. The source contribution is paid by the added
beta(1+rho) in the determinant, rather than evaluated at a singular
physical time without payment.

Moreover |c_eta|<=M_0||eta||_infinity. Thus a countable separating
family of compact C^2 entropies has locally uniformly convergent
subsequences with Lipschitz limits in the SAME chart. Its inverse
converges to the convex resolvent as in TCM. The resulting chart
values across a collapsed source-time fiber are the actual limits
of these synchronized approximants; an arbitrary pre/post value is
not substituted there.

## OCC4. The active horizontal current avoids exceptional base sets

Push the ACTIVE current from FSC/TCM through (S,a), leaving the
threshold unchanged. Its positive-scale horizontal density in chart
coordinates is

    Hhat_a=A H_a/J,
    H_a=(rho_nu^(<a),j_nu^(<a)).                   (OCC9)

For every fixed threshold strip |a|<=L,

    integral_(|a|<=L)|Hhat_a(y)|da<=C_(R,M,L,M-R). (OCC10)

Here is a pointwise proof, stronger than an integrated mass estimate.
The Id part is at most C_(R,L)rho_nu/J<=C_(R,L). The active-active
moment part has the symmetric expression FSC8; after integration
in a its numerator is bounded by C_(R,L)pi_active<=C_(R,L)pi.
For an active-cemetery pair the velocity gap is at least M-R.
Its linear-gap numerator is therefore at most a fixed multiple of
its squared gap. Both mixed terms are bounded by C pi/J. The added
time-diagonal term is at most 2L beta rho_nu/J<=2L. This proves
OCC10 for the complete synchronized positive-scale fields.

It follows that every limiting horizontal vector measure has total
variation whose projection onto the chart BASE y is absolutely
continuous, with bounded density on compact threshold strips. No
joint Lebesgue density in (y,a) is asserted: concentration in the
threshold variable remains possible. This base projection bound is
exactly what is needed for entropy functions c_eta(y), which do
not depend on a.

The added time stretch also preserves the uniform normal-current
mass bound. Its extra horizontal work is bounded either by OCC10
and the compact chart volume, or by the direct beta times mass
estimate from FSC6. The given vertical component and its true
boundary retain their finite mass bounds. Thus the whole lifted
current and its compact entropy pullbacks can be passed together.

There is a useful strengthening of the earlier construction: OCC10
does not require the separate active pair-pressure assumption FSC4.
It bounds the current directly in chart coordinates using pi/J<=1.
It also works for every synchronized positive time and space scale,
since time mixing preserves the active velocity interval and both
fixed cemetery velocities. A sequential small-time smoothing is not
needed for THIS pointwise determinant proof.

The missing positive pressure bound itself is then automatic from
the same convex completion. On a fixed compact physical box K,

    integral_K pi_active <=integral_K J=Leb_2(S(K)),

up to discarding the nonnegative other determinant terms. The chart
image lies in a fixed bounded box because grad F is bounded. At
fixed spatial smoothing, send the time smoothing to zero: the
spatially smoothed moment fields are bounded and converge in L1
in time, so their products pass in L1. This gives the same bound
for the synchronized physical-time active pressure. Outside a
fixed larger spatial box, compact support of the unsmoothed total
law and the Gaussian tail bound control rho_e^2 uniformly for
0<e<=1; velocities remain bounded. Thus the global Gaussian
pressure estimate FSC4 follows from the finite q,b data and their
completion. This implication was ALREADY established by the inherited
MI1--2 interaction identity in `../../moment_interaction.md`, blob
`eac872ed9584705971170a3f79db6be08550a871`, which was fetched and read
in full during this derivation. Its direct estimate is

    integral pi_active <=4R m_*^2+R m_* |q|+m_* |b|

after zero extension with the actual endpoint sources. The determinant
proof above is an alternative compatible with the present chart; the
removal of a separate pressure premise is not a first claim. The new
pointwise own-chart base-density bound OCC10 and its entropy-chain use
remain the relevant content here. The original WCP payment in FSC7
also remains valid. None of these estimates controls the old chart's
asymmetric tag term, whose inverse-gap structure is different.

## OCC5. A legal chain rule for this normal current

Let That be a subsequential normal-current limit and c_eta its
Lipschitz base potential. Its vertical component may be singular.
That creates no difficulty here because partial_a c_eta=0. Its
horizontal component has the base absolute-continuity property
OCC10, so

    W_eta=grad_y c_eta dot That_horizontal          (OCC11)

is a well-defined finite signed measure, independent of the ambient
Lebesgue-null choice of gradient.

To prove the product rule directly, mollify c_eta in y only. These
mollifications converge uniformly with uniformly bounded gradients;
the gradients converge at Lebesgue-almost every base point. OCC10
therefore gives dominated convergence against the horizontal
variation measure. The derivative in a is identically zero. Passing
the ordinary smooth current identity yields

    div(c_eta That)=c_eta div That+W_eta.           (OCC12)

Both the source/boundary term and W_eta have finite mass. This also
gives the usual absolutely continuous compact-entropy trace along
almost every curve of a normal-current decomposition. It does not
require evaluating a Borel physical entropy representative on a
singular chart fiber.

At positive smoothing the work is exactly grad c_eta dot Hhat_a.
Uniform convergence of c_eta, weak convergence of That and its
boundary, and OCC12 identify the distributional limit of this WHOLE
work with W_eta. The bounded-gradient and normal-mass estimates
give its measure compactness. Separate products of weak source
densities are not assumed to converge pointwise.

## OCC6. Exact active pair kernel and the cemetery distinction

The derivative and chart matrix cancel EXACTLY before taking limits:

    grad c_eta dot Hhat_a
       =[G_eta rho_nu^(<a)
             +rho_eta,total j_nu^(<a)
             -j_eta,total rho_nu^(<a)]/J.          (OCC13)

Define the positive ACTIVE pair measure at positive smoothing by

    dLambda_aa=(v-w)^2 nu(dv)nu(dw)/(2J),

with the physical arguments pulled to chart y. Its base marginal
is pi_active/J<=1. With

    Omega_eta,a(v,w)
      =[eta(v)1_(w<a)-eta(w)1_(v<a)]/(w-v),       v!=w,

the active-active term of OCC13 is exactly

                       integral Omega_eta,a dLambda_aa. (OCC14)

The active-cemetery term is exactly

    sum_(epsilon=+,-) C^epsilon eta(c_epsilon)/J
           integral (v-c_epsilon)1_(v<a)nu(dv).    (OCC15)

There is no omitted symmetrization or one-endpoint weight here.
If nu=B mu times the chosen phase cutoffs, Lambda_aa contains the
SYMMETRIC product B B' of the same two ordinary weighted labels,
and both phase cutoffs. It is not an old pair measure with only one
endpoint multiplied by B. The full ordered-pair convention supplies
the factor one half displayed above.

For eta with eta(M)=eta(-M)=0, OCC15 vanishes IDENTICALLY. The total
entropy CDF, j_eta and its direct entropy source then equal those
of the active law. Thus OCC13 reduces exactly to

    grad c_eta dot Hhat_a
       =G_eta rho_nu^(<a)/J+integral Omega_eta,a dLambda_aa. (OCC16)

This zero concerns the entropy WORK of the ACTIVE current. The
mixed terms still had to be paid to construct its normal lift in
OCC4; the cemeteries also affect J, G's inverse, and all chart-size
constants. No cemetery contribution has been deleted from a
different current.

For comparison, if one instead uses the TOTAL completed threshold
horizontal current, its work minus OCC13 is

    sum_epsilon C^epsilon 1_(c_epsilon<a)/J
                  [G_eta+c_epsilon rho_eta,total-j_eta,total]. (OCC17)

Even when eta(+-M)=0, its pair part is

    sum_epsilon C^epsilon 1_(c_epsilon<a)/J
                         integral eta(v)(c_epsilon-v)nu(dv). (OCC18)

For -M<a<M and eta>=0, only the negative cemetery enters and this
pair term is nonpositive. The accompanying G_eta term in OCC17
has no fixed sign. No smallness in h follows from these signs.
The current used in OCC9--16 is ACTIVE throughout, so OCC17--18
are a comparison, not an unrecorded change of the construction.

On a compact threshold strip, Omega_eta,a is integrable against
Lambda_aa uniformly in the approximants: its between-velocity
interval supplies one gap, and its below-both term is a bounded
secant of smooth eta. Both contributions are bounded by C_eta,L
times the active pair-pressure marginal after integration in a.
At the limit the WHOLE work identity passes by OCC12. A separate
pointwise identification of every pair kernel on a collapsed or
diagonal branch requires the appropriate joint pair limit; it is
not obtained by dividing two weak limits. The synchronized work
measure itself is already legitimate.

## OCC7. Actual FPE source payment and explicit h-dependence

Keep EXACTLY FPE/FAT's selected bounded-jump whole-graph law and its
one genuine annular source. Choose the entropy weight

    B=1+psi(a_h),       psi(r)=(1+r)log(1+r)-r.

The added constant makes B>=1. It changes neither the Bregman
remainders, the source increment, nor the decay term, so the actual
finite phase remainder Q_h is the same as for psi. The original
posterior a_h, original receiving trace gamma_h, and source coins
are unchanged.

For the compact phase cutoffs in FSC7, the ACTIVE eta-source is

    s_eta^act
       =zeta integral L_K(chi_R eta)dE
          +zeta integral chi_R eta dQ_h
          +integral chi_R eta(partial_t zeta+v partial_x zeta)dE,
    E=B dt mu.                                    (OCC19)

The TOTAL source adds exactly

                  -eta(M)q_+-eta(-M)q_-           (OCC20)

from TCM10. The complete original generator WITHIN THE INHERITED
BOUNDED-JUMP SCOPE of FPE/FAT is retained in OCC19, without an added
mark deletion or replacement process. Validity at every stable order
does not assert an extension to the unbounded full stable tail.
Bounded C^2 compact velocity tests have a uniform
generator bound. Therefore a single beta satisfying OCC2 can be
chosen with total mass

    beta((0,T))<=C_(R,zeta,K)[ |E|+|Q_h|+|q_+|+|q_-| ], (OCC21)

where K in this constant denotes the fixed row bounds, not a
fidelity threshold. FSC13 and TCM2 bound the last two terms by a
fixed cutoff constant times |E|+|Q_h|. Thus

    beta((0,T))+M_0 <=C_(R,zeta,M)[1+|E|+|Q_h|].   (OCC22)

All quantities are finite at FIXED h. They are not bounded uniformly
as h tends to zero by this construction.

One safe quantitative bound is available for the standard age in
FAT1 started with zero initial age and a fixed source rate lambda_0.
With c=1/h and 0<h<=1,

    E T_h(t)<=lambda_0,
    E T_h(t)^2<=lambda_0^2+lambda_0/(2h).

The actual source count has deterministic compensator lambda_0 dt;
the same moment formulas also follow directly from its compensated
count equation. Conditional Jensen gives the same second-moment
bound for a_h at ordinary times and the admissible entropy endpoints.
Since psi(a)<=a^2/2 and psi'(a)<=a,

    |E|<=C_T/h,
    E integral c a_h psi'(a_h)dt<=C_T/h^2.

At a genuine source,

    psi(a+c)-psi(a)<=c a+c^2/2.

Original compensation, using the predictable incoming a and the
same constant source rate, gives expected total positive source
gain at most C_T/h^2. The exact FPE balance with test one and the
nonnegativity of both source Bregman and non-source remainders then
gives their total at most this gain plus the initial entropy face.
Consequently

    |Q_h|<=C_T/h^2,
    beta((0,T))+M_0<=C_(R,zeta,M,T)/h^2.           (OCC23)

The same conclusion holds if an initial age is included with the
corresponding stated O(h^-1) second-moment bound. These deliberately
coarse estimates quantify the present construction; they do NOT
give the desired additive constant after multiplication by h.
Chart displacement and source constants can still grow with h^-2.

## OCC8. Receiving traces and the precise remaining gate

The original FAT receiving identity is preserved as an actual
path/source statement. At each physical jump the old incoming age
trace is a_h and the old outgoing age trace is gamma_h, so the
corresponding B traces are 1+psi(a_h) and 1+psi(gamma_h). Reweighting
that SAME finite source measure by a postphase-measurable finite
weight does not invalidate those pointwise trace identities.

However nu=B mu is a time-dependent positive measure, not a new
conservative path law whose age clock and stopped-future kernel have
been constructed. Its completed cemeteries are auxiliary signed
transfers. Therefore one cannot assert that the old USP source-Palm
normalization, old rank displacement, or old positive source-cohort
current has become the source trace of this completed weighted law.
Even where fixed-h weighted pair traces can be passed by their paid
supremum moments, they contain BOTH B endpoint traces; they are not
an unexplained one-endpoint reweighting of the original source.

OCC12 and OCC16 supply a legal compact-entropy chain and an exact
symmetric active pair-work formula in the new chart. The remaining
step is to identify a genuine source-driven positive subcurrent and
its pair/source trace in THIS chart, or to derive the required signed
estimate directly from OCC16 and the original receiving measure.
Normality alone does not pay an arbitrary source-history restriction,
and no old TEC pair anchor has been transferred by assertion.

In particular the bound

    h E R_non >= integral log(1+g_h^src)d beta_src - C

has not been proved here. The completed interfaces are finite source
stretching, Lipschitz compact entropy potentials, horizontal base
absolute continuity, the normal-current product rule, and the exact
active versus total cemetery-work distinction. The unrestricted
Holder target remains unresolved.

## Supporting versions

- FSC `entropy_finite_source_cemetery_chart.md`,
  `e05bec448a782fb86581c9003fc9c993991c57ca` and trace audit
  `989b7fed299378a33729b2e26c748f2b5ff9109e`.
- TCM `entropy_two_cemetery_moment_completion.md`,
  `5ff4e90651890ae0ea1c67454246c9ccd6e9ad3d` and trace audit
  `1b608d6cbf07f403b71e8c075f6ce0ca948ecb0f`.
- FPE `../2026-11-02-window/current_full_phase_reverse_entropy_balance.md`,
  `2e4c173f72fdad9b71a21afb867c032fc7fa156b`.
- FAT `entropy_full_row_age_trace_and_coin_assembly.md`,
  `e1c476a9eeac57fc19e5a1d3fb5bf6602db074e2`, read at its complete
  current version, especially FAT1--3's actual age and
  common receiving trace. No expansion of its law scope is made.
- TEC `../2026-11-02-window/rank_threshold_entropy_curve_identity.md`,
  for the exact old-chart comparison and its surviving cohort gate.
- MI `../../moment_interaction.md`,
  `eac872ed9584705971170a3f79db6be08550a871`, for the already proved
  finite-source positive pressure estimate and its actual scope.
