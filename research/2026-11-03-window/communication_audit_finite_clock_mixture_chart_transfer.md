# Independent audit of the finite-clock owned-chart transfer

Date: 2026-11-03. Auditor: /root/communication.
Verdict: **NO_GAP_FOUND in the stated scalar, regular-clock,
uncolored whole-current scope.**

Audited in full:
pairing_finite_clock_mixture_chart_transfer.md,
cbfe557ea3e55d2d4292d04f6a526e060bfdd828.
BCM 207d3b3f9874271190e66aa64703f9c5b06465f9 was independently
audited in 2b80fcdf2e66f077a22c04601a244a3fe0c28f52.
The full MC source
ca74c551d2bc91ec3c3e46a48b05ecfc784914e8
and OIW source
bdd85471c4300dd2c8ba67adf9dfc1a0182111c6
were reread for their exact current, observation and pushback premises.

## AMC1. The injective-pushback lemma is valid for normal 1-currents

Let T have compact support and finite current and boundary mass,
and let G be Lipschitz and injective on the relevant compact.
The inverse on its compact image is continuous. Smooth functions
can uniformly approximate each inverse coordinate there.

For fixed smooth phi on the target and those approximations psi_n,
G_#T=0 gives
\[
            T((\phi\circ G)\,d(\psi_n\circ G))=0.
\]
Set f=phi composed with G, which is a FIXED Lipschitz function.
The normal-current product formula rewrites this as
\[
 \partial T(f(\psi_n\circ G))
                    -T((\psi_n\circ G)\,df)=0.
\]
Uniform convergence passes both terms, since the masses of boundary
and current are finite and df is fixed. It yields
T((phi composed with G) dy_j)=0. The pulled-back smooth target
functions are uniformly dense in continuous functions on the
original compact, by injectivity and continuity of the inverse.
Every vector component measure of T therefore vanishes.

The potentially unbounded derivatives of psi_n are never passed
directly. No rectifiability, differentiability of the inverse or
uniform inverse Lipschitz constant has entered. The argument applies
to the difference of two compact normal currents. This checks the
main new mechanism in MCT2.

## AMC2. The regular clock and cumulative-balance premises are paid

BCM's positive populations have unit phase mass, and their complete
phase source has variation rate at most two. The full even upper row
uniformly bounds the generators of arctan and compact C2 velocity
tests. Thus one common deterministic multiple of dt dominates the
source CDFs on the buffer.

The actual bounded spatial-primitive product identities also justify
MC's cumulative-balance premise: testing a phase law against
the bounded primitive of a compact spatial test gives the exact
CDF balance. The transport term is local and is paid by BCM's
weighted LVM estimate; no first velocity moment at infinity or
unproved vanishing flux at infinity is substituted. Thus the common
linear clock is legal before any physical cutoff is imposed.

Any exterior clock extension is only used to construct the global
inverse and can be chosen commonly. The retained compact lies inside
the positive-time buffer where the clock is the stated regular one.

## AMC3. Atomlessness removes completed fibers on this buffer

PTC makes each ordinary positive-time X marginal atomless.
Cadlag paths with no deterministic jump time converge in probability
at every deterministic time from either side. This gives joint
continuity of the ordinary spatial and bounded-velocity CDFs.

For each fixed eta, the age weight has an integrable supremum and
no deterministic jump time, while its spatial marginal is absolutely
continuous with respect to the ordinary marginal. The same dominated
argument gives joint continuity of its CDFs. The statement does not
require a uniform age-weight supremum as eta tends to zero.

Local uniform convergence of the forward observed maps and uniform
convergence of the Lipschitz inverses give G_eta(S_eta(z))=z.
If G_eta(y)=z in the interior buffer, the observed inverse identities
also give y=S_eta(z). Thus no extra completed fiber lies over such
a physical point. This is stronger than a merely almost-everywhere
inverse assertion and is the injectivity required in the next step.

BCM's O(eta) total variation and the common clock give O(eta)
forward-map difference. The inverse Lipschitz bound then gives
O(eta) inverse-map difference. The compact entropy potential estimate
correctly uses the Lipschitz property in CHART coordinates, after
writing C_f,0(G_eta(y))=c_f,0(S_0(G_eta(y))). It assumes no physical
Lipschitz modulus for C_f,0.

## AMC4. Physical current convergence includes full tails

The original-threshold RHF gauge is fixed and linear in the marked
original phase/row law. Hence the physical current is exactly
(1-eta) T_0 + eta T_q. The time and vertical differences have
O(eta) mass by unit phase masses and the positive RHF vertical bound.

The cohort eta q is a positive subpopulation of the mixture.
BCM's uniform local q-th velocity bound, with q>1, and its
space-time mass eta times the interval length give the stated
O(eta^(1-1/q)) local first-flux bound by Hölder. This pays the
horizontal difference without a global first velocity moment.
Threshold integration costs only the fixed strip length.

The complete boundaries are uniformly finite. Their difference
is not claimed small in variation; it contains the full A-D_eta
source and all fixed physical and threshold cutoff faces.

## AMC5. Normal compactness and injective pushback identify the whole lift

MC provides uniformly bounded normal lifts on a common compact.
The actual support is the graph of the continuous forward chart
on the retained physical compact. Uniform forward convergence
therefore confines every limiting support to the genuine ordinary
forward-chart graph.

Uniform convergence and uniform Lipschitz bounds of the inverse
maps permit passage in pushforwards by the normal-current
straight-homotopy argument. For a fixed limiting Lipschitz map,
the same conclusion follows by smooth uniform Lipschitz
approximation and the uniform current/boundary bounds. The
physical total-variation convergence then identifies the limiting
pushback with T_0.

Both the limit lift and the ordinary owned lift have that pushback
and lie where (G_0,Id_threshold) is injective. AMC1 applied to their
difference identifies them. No forward Lipschitz transition is
assumed. The uniqueness also makes the local fixed-eta owned lift
independent of the lawful observation subsequence in this regular
buffer scope.

## AMC6. Work and both source signs pass with their stated strengths

Compact entropy potentials converge uniformly with uniform
Lipschitz constants. Their products with the currents and with
the finite boundaries converge, so the complete work measures
converge with uniform variation bounds.

For a FIXED merely continuous original U, its pulled-back
composites converge uniformly on the retained compact. The same
product argument gives DISTRIBUTIONAL convergence of
div(U T)-U div T. It does not, without further regularity, give
a uniform work-measure variation bound. MCT states this distinction
correctly and does not assert profile-family-uniform continuity.

For the source CDFs, integrating a compact threshold test in r
turns 1_(v<r) into a bounded continuous primitive of the TRUE
phase velocity. Uniform chart convergence and BCM's physical
weak death-to-POSTarrival limit therefore pass both separate
source signs to the same chart measure. The primitive may stay
nonzero for very negative v; BCM's uniform beta velocity moments
pay the final velocity cutoff. Both sources and their entropy
multipliers are retained.

Thus the cancellation is indeed in the actual owned chart,
not merely a comparison of physical weak measures.

## AMC7. The limitations are mathematically material

The ordinary-ordinary pressure term survives the coherent pair
expansion with coefficient tending to one. The new transfer does
not assign a favorable sign to its work or remove observed pressure
on critical chart sets.

The proof uses a scalar physical base, a regular source clock,
atomless buffered marginals, and the uncolored whole normal current.
Actual fidelity deaths with time atoms or completed noninjective
fibers, arbitrary born-tag lifts, and binary-colored current
normality require their own arguments. No immutable-color EWR
current is identified with RHF work.

The exact target and the original PGC signed defect remain open
in the stated generality; this audit finds no missing face or
hidden gauge identification in MCT's actual claim.

