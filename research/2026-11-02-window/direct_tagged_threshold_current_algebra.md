# The exact tag-asymmetry terms in a source-cohort threshold current

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: exact positive-observation algebra and a precise candidate-current
obligation. No positive normal tagged current is claimed. The actual
history tag and its true source/death are retained throughout.

## TTC1. One old chart and a bounded actual history tag

At a fixed positive physical Gaussian observation, use the PPA old
posterior, with scalar velocity V, density rho, mean u, variance s2,
chart denominator D, and inverse derivatives

    Dz=[[alpha,beta],[-beta,delta]],    J=1/D.

Let A be a bounded nonnegative ACTUAL history tag, 0<=A<=A_*.
For a fixed recent age h, the whole/recent flags give such a tag with
A_* depending on h. Assume its actual finite-variation/jump dynamics
provide the cumulative source balance below. Include that actual
birth/death in its source; do
not replace A by an independent label or by a prescribed function of V.
Write posterior expectations as

    a=E A, b_eta=E eta(V), b_Aeta=E[A eta(V)],
    j_f=rho Cov(f,V).

For each tagged or untagged cumulative primitive C_f, its exact smooth
balance has the form

    partial_t C_f=G_f-j_f,  partial_m C_f=b_f,
    g_f=partial_m G_f.

The tag contributes its genuine generator/source to G_f. The current
obtained by subtracting that source from the rotated potential gradient
is

    K_f=rotgrad c_f-G_f rotgrad t
       =(delta b_f-beta j_f, beta b_f+alpha j_f),
    div_y K_f=J g_f.                               (TTC1)

These are identities at positive observation. No limiting Sobolev
regularity for a tagged potential has been assumed.

## TTC2. Positive tag-average pressure and its exact secant

Let an independent copy of the SAME posterior have labels (V',A').
The PPA full symmetric pressure measure is

    dlambda=(rho/(2D))(v-v')^2 dposterior dposterior'.

Its tag-average version is the positive measure

    dlambda^A=((A+A')/2) dlambda,   0<=lambda^A<=A_* lambda.

For a smooth velocity entropy eta and its symmetric secant s_eta,
expanding the two copies gives exactly

    integral s_eta dlambda^A
        =[j_(A eta)-b_eta j_A+a j_eta]/(2D).        (TTC2)

The factor TWO is essential: lambda is the full symmetric pair measure,
and the tag is its arithmetic average. For eta(v)=v this reads

    sigma_A:=mass(lambda^A)
        =[j_(A v)-u j_A+a rho s2]/(2D).            (TTC3)

The term -b_eta j_A cannot be discarded. It is the tag-asymmetry
correction. Although A is bounded, it need not be Lipschitz in V under
the posterior, and no such property follows from the finite variation
of A along its own physical path.

## TTC3. A compensated smooth field and its full divergence

A field with the same symmetric secant and the correct normalization
for constant tags is

    Ktilde_eta=(1/2)[K_(A eta)-b_eta K_A
                              +a K_eta+a b_eta K_1].          (TTC4)

Indeed its posterior mean coefficient and covariance coefficient are
respectively

    btilde=(b_(A eta)+a b_eta)/2,
    jtilde=(j_(A eta)-b_eta j_A+a j_eta)/2.

If A is the constant A0, then Ktilde_eta=A0 K_eta. The final term in
TTC4 is required for this check; omitting it halves the ordinary part.
Since K_1 is divergence free, direct differentiation gives

 div Ktilde_eta
   =(J/2)[g_(A eta)-b_eta g_A+a g_eta]
      +(1/2){grad a dot (K_eta+b_eta K_1)
                     -grad b_eta dot (K_A-a K_1)}. (TTC5)

This is the full formula. In particular the second line is not a
source term known to be a finite measure in the zero-observation limit.
Using K_A-a K_1=-j_A rotgrad t and the old chart identities, it can
also be written at positive observation as

 div Ktilde_eta / J
   =(1/2)[g_(A eta)-b_eta g_A+a g_eta]
         +b_eta partial_t a
         +(1/2)[j_eta partial_m a-j_A partial_m b_eta]. (TTC6)

Here partial_t means differentiation at fixed mass rank. For eta=1,
Ktilde_1=a K_1, and its divergence is J partial_t a. The actual tag
balance gives partial_t a=g_A-partial_m j_A, so the missing term is
precisely the spatial/rank relative tag flux. A pathwise BV birth/death
law for A does not by itself bound this posterior-flux derivative.

The threshold derivative of TTC5 has the same issue. Integrating a
between-endpoint threshold interval cancels its inverse velocity gap,
but it does not cancel the outside-both-endpoints j_A term.

## TTC4. Why a direct substitution in TNC can also change its geometry

Suppose a limiting positive pair measure lambda^A has been obtained,
with the same velocity endpoint anchor as lambda and total density
sigma_A<=A_* sigma. Let a be the ordinary posterior tag mean. One might
try to define a tagged TNC field merely by

    Fhat_c=(a J 1_(u<c)+B_c^A,
                       a J u 1_(u<c)-M_c^A),       (TTC7)

where B^A,M^A use the TNC pair formulas and lambda^A. This field is
locally L1 after threshold integration, by domination and TNC6. That
fact alone does not give its divergence or preserve the original cone.

On the ordinary q=0 pressure region the inverse-chart relations are

    alpha=J, beta=uJ, delta=J+sigma,
    beta u+delta=1, J(1+u^2)=1-sigma.

The one-endpoint VELOCITY anchor gives, for either ordering of a pair,

    B_c^A=u M_c^A+sigma_A 1_(u<c).

Substitution in TTC7 therefore gives the exact defects

    grad m dot Fhat_c
       =-M_c^A+beta(a sigma-sigma_A)1_(u<c),

    grad t dot Fhat_c
       =J[a(1-sigma)+sigma_A]1_(u<c).              (TTC8)

The physical position component is u times the second expression.
Thus even the ordinary physical time weight is changed unless

    sigma_A=a sigma                                (TTC9)

on this pressure region. A velocity endpoint anchor alone does not
imply TTC9: it does not identify the pressure-sampled history tag with
the ordinary posterior tag mean. The source vertical component would
still be the ACTUAL a-weighted hinge generator under a common physical
row, not the altered weight in TTC8.

The insufficiency is already visible in a static posterior calibration.
Take nu_e=(1-e)delta_0+e delta_1, rho_e=1/e, and A=1 at velocity 1,
zero at velocity 0. Then q_e=e, u_e=e, pi_e=1-e, D_e tends to 2,
and sigma_e tends to 1/2. Every nonzero pressure pair has one endpoint
0 in the limit, yet a_e=e tends to zero while the tag-average pressure
has sigma_A,e=sigma_e/2 tending to 1/4. This is only a posterior
algebra calibration, not a realized actual kinetic source or a target
counterexample. It shows that TTC9 cannot be inferred from bounded
tags and the velocity anchor alone.

TTC8 is an algebraic test of the naive candidate TTC7. It is not an
assertion that TTC7 is the limit of TTC4; that identification itself
would require additional tagged compactness and trace information.
A correct construction may retain a nonzero correction instead of
forcing TTC9, which has not been asserted as a general tagged law.

## TTC5. The concrete remaining construction

A genuine source-cohort threshold current must do more than attach a
bounded positive tag to the old pressure measure. One possible route
is to prove that the explicit commutator in TTC5 has a finite boundary
limit and identify that limit with the true source/death, while identifying
the corresponding tag-pressure correction. Another is to construct a
positive current in an enlarged age/history space before projecting,
with a proved finite boundary and correct physical source projection.

AES's weighted stochastic chain rule and its history-label extension
can pay positive weighted meeting measures. They do not, by themselves,
remove the j_A term in TTC5 or establish TTC9. Keeping these terms is
necessary before using a normal-current decomposition to couple the
actual recent source to TEC's lower--lower pressure leakage.

## TTC6. A favorable physical cone survives the rank-coordinate defect

The defect in TTC8 does not destroy every useful sign. Put

    P_c=J[a(1-sigma)+sigma_A]1_(u<c).

Since 0<=sigma<=1 and a,sigma_A>=0, one has P_c>=0. On the
ordinary pressure-free region sigma=0, this is a J 1_(u<c). On the
ordinary pressure region TTC8 gives

    DG Fhat_c=P_c(1,u).                            (TTC10)

This also extends across the two collapsed inverse-matrix possibilities
in MEC3. If Dz=diag(0,1), then DG=0 and J=0. If Dz=diag(1,0), then
sigma=0, so lambda^A=0 and Fhat=0. Thus TTC10, with its ordinary term
set to zero on J=0, is a valid algebraic physical projection of TTC7
under the already stated limiting pair/anchor hypotheses.

For the incoming tagged hinge generator, use the common physical row
and keep its nonnegative flux aS, where S is TNC's actual untagged
hinge flux. Separate genuine changes of the tag into their actual
source/death terms. For the candidate three-dimensional field

    That=(Fhat_c,-aS),

the physical map Psi(y,c)=(t(y),X(y)-c t(y),c), on a buffered strip
with t<=0, gives the components

    (P_c, (u-c)P_c+t aS, -aS).                     (TTC11)

Every component has a fixed sign: respectively nonnegative,
nonpositive, nonpositive. This uses only P_c=0 unless u<c, and the
true nonnegative incoming hinge source. It does not require
sigma_A=a sigma. The physical map is locally Lipschitz on compact
threshold ranges, by the physical Minty construction.

This is a useful possible physical cone, but not a normal-current
construction. TTC5--6 still leave the tagged divergence unpaid.
Moreover Psi need not have a Lipschitz inverse or preserve the size
of chart currents: collapsed pressure can be invisible under DG.
Consequently an estimate on the physical pushforward does not alone
bound the original tagged chart current or its boundary. A proved
normal physical current with this cone would be an additional step;
its comparison with the actual incoming tagged physical current must
also retain the explicit density correction

    P_c-aJ1_(u<c)=J(sigma_A-a sigma)1_(u<c).        (TTC12)

The favorable sign in TTC11 is retained for pursuing that step, rather
than being lost by imposing the unproved equality TTC9.
