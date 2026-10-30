# An equivalent born population with one common colored source operator

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: exact actual-law reduction; author reconstructed; audit requested.
It uses the strictly positive Gaussian-receiver observation recorded in
GRS11 and separates a common operator for the two BORN colors from the
unproved identification with the original unweighted operator.

## EBS1. Fixed actual law and fresh independent marking

Let (I,X,V) be an existing conservative actual kinetic law on [0,T],
with X'=V, initial immutable binary I of positive masses, and the full
even predictable stable jump bounds b<=k_t(w)<=B. Suppose its exact
spatial bit has already been proved:

    I=chi(t,X_t) for dt times P-almost every point,   (EBS1.1)

with chi Borel. This is the LSP/OLU-type conclusion, not a new premise
inferred from weak convergence of classifiers.

Fix a strictly positive Gaussian probability density gamma on velocity
space, set h(v)=(1+|v|^2)^(-(d+sigma)/2), and choose q>0 small enough
that

    J_v(dv')=q h(v)gamma(v')dv'

is dominated by the actual lower stable jump kernel for every v.
Indeed |v'-v|<=C sqrt(1+|v|^2)sqrt(1+|v'|^2), and the Gaussian
times the resulting polynomial is bounded.

On THIS fixed law, attach fresh independent uniform marks to its actual
jumps and retain each with probability J divided by its actual jump
density. This does not change the path law. Let N count the retained
points, W_t=2^(-N_t), and define tagged phase marginals

    rho_i(t)=E[1_(I=i)delta_(Z_t)],
    beta_i(t)=E[(1-W_t)1_(I=i)delta_(Z_t)],
    nu_i(dt,dx)=E[W_t h(V_t)1_(I=i)delta_(X_t)(dx)]dt. (EBS1.2)

All selected rates are at most q, so N_t is finite almost surely.
The fresh marking here avoids inferring measure equivalence merely
from weak convergence of a prelimit marked family.

## EBS2. Equivalence at every positive time

Every actual nonzero jump has a strictly positive marking probability
p_s. There is at least one such jump before each deterministic t>0
almost surely: for an annulus cutoff epsilon, the lower stable rate
of jumps larger than epsilon diverges as epsilon decreases to zero,
and the no-jump probability is at most the exponential of minus that
deterministic lower rate times t. This also holds after conditioning
on either initial tag. In fact the full activity is infinite.

Conditional on the unmarked path and its predictable control, the new
uniform marks are independent. Thus

    E[1-W_t | unmarked path/control]
          =1-product_(0<s<=t)(1-p_s/2)>0.            (EBS2.1)

The product is well defined: E sum_(s<=t)p_s<=qt, so the sum is
finite almost surely. Positivity needs only one of its strictly
positive terms. Consequently

    beta_i(t) and rho_i(t) are mutually absolutely continuous
                    for every t>0.                 (EBS2.2)

The same holds for their phase occupations. Since W_t h(V_t)>0
pathwise, nu_i and the original tagged spatial occupation also have
the same null sets. If

    beta=beta_0+beta_1,
    m(dt,dx)=int beta(t,dx,dv)dt,
    nu=nu_0+nu_1,

then

    nu is equivalent to m.                         (EBS2.3)

No bounded Radon--Nikodym ratio is asserted in either direction.

## EBS3. The born population has its own even stable conditional row

Define the sigma-finite collision-weighted measure

    C(dt,dz,dw)
      =E[(1-W_t)k_t(w)delta_(Z_t)(dz)]dt nu_sigma(dw),
    nu_sigma(dw)=|w|^(-d-sigma)dw.

It lies between b beta(dt,dz)nu_sigma(dw) and
B beta(dt,dz)nu_sigma(dw). Its Radon--Nikodym derivative gives a
jointly measurable phase row k_beta(t,z,w) in [b,B]. The original
increment evenness makes C invariant under w -> -w. Symmetrizing
its density if needed gives an even representative k_beta without
altering C.

The weighted product formula, including the selected receiving jump,
therefore gives the exact weak equation

    (partial_t+v.grad_x-L_(k_beta)^*)beta
                         =(q/2)nu(dt,dx)gamma(v)dv,
    beta(0)=0.                                      (EBS3.1)

This is a positive finite-source population. Its equation is justified
on the original actual law; no new martingale problem for an arbitrary
Borel k_beta needs to be solved.

Crucially, (EBS1.1) and positivity of the weights imply

    beta_i=1_(chi(t,x)=i) beta,
    nu_i=1_(chi(t,x)=i)nu.                           (EBS3.2)

The collision-weighted measure of color i is therefore the SAME
restriction of C. Thus BOTH born colors use the SAME row k_beta:

    (partial_t+v.grad_x-L_(k_beta)^*)beta_i
          =(q/2)1_(chi(t,x)=i)nu(dt,dx)gamma(v)dv,
    beta_i(0)=0.                                    (EBS3.3)

The time-a.e. readability suffices for this calculation because every
collision compensator uses the same dt original occupation. Source
readability follows at once from the definition of nu_i; selected
jumps leave x unchanged.

This common-row conclusion is deliberately narrower than identifying
k_beta with the conditional row of rho or of rho^W. Those two rows
may differ after relaxation. Here one disintegrates the positive born
population itself, and the exact base-measurable color then removes
any additional color conditioning. No limit of a signed product is
being identified.

## EBS4. Exact singular-base formulation for a source-trace argument

Apply PSH's bounded weighted normal-current construction to (EBS3.1).
Its proof extends directly to this finite positive source: each
velocity test f_j(v)=exp(-|v|^2)(1,v)_j has a uniformly bounded jump
generator, and its source integral against gamma is finite. The row
divergences contain the finite birth source, the terminal measure,
and the bounded collision term. The initial born measure is zero.

Therefore on the singular part m_s relative to dt dx, the conditional
velocity law of beta is supported in an affine hyperplane. In d=1,

    beta_s(dt,dx,dv)=m_s(dt,dx)delta_(b(t,x))(dv).     (EBS4.1)

By (EBS2.3), nu_s is equivalent to m_s. The singular-base part of
the positive source in (EBS3.1) is

    (q/2)nu_s(dt,dx)gamma(v)dv,                     (EBS4.2)

which gives all receiving velocity directions at those same base
points. This is a precise stronger source/occupation setting:
zero born initial data, one common even stable colored operator,
source base equivalent to the born occupation, and a full positive
receiving density.

It is not yet a contradiction. The source in (EBS4.2) is generally
NOT absolutely continuous with respect to the PHASE measure in
(EBS4.1). Its newborn directions are trace data. Normalized recent-
age currents still have the 1/age variation and compression bounds
in GRS9; source-base equivalence gives no uniform density ratio.
Promoting (EBS4.2) to occupation tangent directions requires a new
actual-law source trace or a direct exclusion argument using the
stable dynamics. Rank deficiency alone has not supplied it.

## EBS5. Relation to the sharp joint field and existing results

The Gaussian receiver also retains the sharp joint spacetime modulus
needed for GJL. At the same receiving velocity and
ell=|dt|+|dx|<=1, STE gives

    rho((t,x,v),(s,y,v))
          <=C(1+|v|)^(1/(1+sigma))ell^(1/(1+sigma)).

For alpha in a fixed small interval,

    C^alpha integral (1+|v|)^(alpha/(1+sigma))gamma(v)dv
                       <=1+C'alpha.

This follows by differentiating that finite Gaussian moment in alpha
on a compact exponent interval. Thus averaging the clipped sharp
field against gamma costs only 1+O(alpha), as for a bounded receiver.
The optional receiver-deficit and source-variation sums in GRS are
unchanged. A finite-alpha construction can therefore use this receiver
from the start, with its actual marked-limit interface checked explicitly.

The statement EBS1--4 instead starts after the exact actual law and
spatial tag have already been obtained and marks that law afresh. It
does not automatically import a quantitative finite-alpha Dini constant
for the new weighting. Such a constant requires its own domination or
compatible prelimit construction, as in GJL. Qualitative equivalence,
the common born-color operator, and the finite positive-source equation
do not require that extra quantitative assertion.

## EBS6. The self-source coefficient is finite but has an initial singularity

By (EBS2.3) one may define

    a(t,x)=(q/2) dnu/dm(t,x),

which is finite and strictly positive m-almost everywhere. The source
in (EBS3.1) is exactly a(t,x)m(dt,dx)gamma(v)dv. There is no bounded
coefficient or density premise hidden in this notation.

The initial singularity is unavoidable even at the level of total
mass. Put B(t)=beta(t)(all). Testing the source equation with one,
or using the count directly, gives

    B(t)=(q/2)int_0^t E[W_s h(V_s)]ds.

Right continuity at zero and bounded continuity of h imply

    B(t)/t -> (q/2)E h(V_0)>0.

At Lebesgue times approaching zero, the numerator B'(t) has the
same positive limit. Hence the mass-weighted average of a is

    [int a(t,x)m_t(dx)]/B(t)=B'(t)/B(t) ~1/t.        (EBS6.1)

The statement uses a disintegration of m=dt m_t and nu; null time
sets are irrelevant. If a had an upper envelope A(t) integrable
from zero, then B'<=A B and B(0)=0 would force B=0 by Gronwall,
contrary to this computation. Thus zero born initial data is fully
compatible with the positive self-source form: its effective rate
has a nonintegrable initial singularity. Equivalence alone does not
provide the envelope needed for a zero-data uniqueness shortcut.

Sources: GRS, `scalar_geometric_receiver_positive_source.md`, frozen
`9ee7b331758372578ba86a324288350bd8b23164`, especially GRS4,9,11;
PSH, `../../projected_singular_velocity_hyperplane_20261027a.md`,
`cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`; STE's exact gauge and
GJL's joint-field reduction. The Gaussian phase-equivalence idea was
independently checked with /root/scalar_defect before this formulation.
