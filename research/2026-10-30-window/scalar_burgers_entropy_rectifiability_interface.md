# The Burgers entropy rectifiability theorem does not yet apply to the singular kinetic current

Date: 2026-10-30. Author: `/root/scalar_defect`.
Status: primary-source check and exact interface calculation. No new
regularity theorem for the actual kinetic law is asserted.

## BER1. Checked external theorem

Elio Marconi, *The rectifiability of the entropy defect measure for
Burgers equation*, arXiv:2004.09932, Definition 1.1 and Theorem 1,
was checked in the primary preprint:

<https://arxiv.org/pdf/2004.09932>.

For a bounded weak Burgers solution, continuous in time with values in
L1, assume each smooth convex entropy has a finite measure-valued
production. The theorem places all entropy-production measures on a
countable union of Lipschitz spacetime graphs. The entropy flux paired
with eta satisfies q'=v eta'. Its equation is the ordinary Lebesgue
weak equation `partial_t u+partial_x(u^2/2)=0`. The paper does not state
the same result for a singular reference mass in a pressureless system.

The published primary version is Journal of Functional Analysis 283
(2022), 109568, DOI <https://doi.org/10.1016/j.jfa.2022.109568>.

## BER2. Why rectifiability would be decisive for the actual occupation

For the actual one-dimensional stable kinetic laws, PTC gives that X_t
is nonatomic at each positive deterministic time. Hence their projected
occupation mu satisfies

    mu{(t,x):x=gamma(t)}
       =integral P(X_t=gamma(t))dt=0

for every deterministic Borel graph gamma, and therefore for a countable
union of Lipschitz graphs. Any finite source measure both absolutely
continuous with respect to mu and carried by such graphs must vanish.
This elementary observation would make a suitable entropy-rectifiability
theorem genuinely useful here; it is stronger than merely observing
that the source is absolutely continuous in physical time.

## BER3. The actual weighted identities are different

On a region where the complete projected occupation is monokinetic,
write its phase measure as `mu(dt,dx)delta_(b(t,x))(dv)`. For every
compact smooth velocity test f the actual kinetic forward equation
formally, and distributionally whenever this monokinetic representation
holds for the WHOLE relevant law, reads

    div_(t,x)[f(b)(1,b)mu]=(L_k f)(b)mu.             (BER3.1)

Compact velocity tests keep the generator bounded. Affine or quadratic
tests require their separate moment/localization payment. The identity
for f=1 is the mass continuity equation; the first-moment equation is
the pressureless momentum equation in the integrable martingale regime.

These are weighted current identities, not the Burgers entropy equations
with respect to dt dx. Even if mu happened to have a smooth positive
density, dividing the momentum equation by that density and using the
mass equation would use a product/chain rule. At the presently singular
measure level that operation has no justification. Also the flux in
BER3.1 is b f(b) times mu, whereas the Burgers entropy flux q obeys
q'=b f'(b); they are not interchangeable.

PSH only gives monokineticity on the singular component of a general
occupation. Restricting the full normal currents to that measurable
component need not preserve their divergence equation. Thus even the
right side of BER3.1 cannot be assigned to the restricted component
without an additional localization theorem.

## BER4. The new source does not remove either mismatch automatically

GRS produces a fresh source with base nu equivalent to the spatial
occupation and receiving density r(v). Its recent-age current formula
is exact, but normalized currents only have domination C mu/eps and
divergence variation C/eps. Neither that source equivalence nor the
O(alpha) sharp-field source gives a Lebesgue Burgers field, the required
entropy chain rule, or a concentration theorem for the weighted current
productions. The explicit unpaid trace is recorded in GRS9.

Accordingly Marconi's theorem cannot presently be used to conclude that
the stable jump production vanishes. A viable continuation would prove
one of two substantive statements: a valid reduction of the relevant
weighted pressureless currents to a finite-entropy scalar Burgers law,
or a corresponding rectifiability theorem directly for the actual
weighted monokinetic current with its full stable source. Neither is
claimed in this source check.
