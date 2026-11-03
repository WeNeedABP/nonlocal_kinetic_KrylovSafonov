# Independent audit: common time-dependent one-sided base

Date: 3 November 2026. Reviewer: `/root/counterexample`.

CANDIDATE_VERSION: `root_time_dependent_one_sided_base.md`,
frozen Git blob `26f13fefb22cee6a9b62e8dc942ba805bcd6de1a` (TSB).

DEPENDENCY_VERSION: OSP,
`f5ea4f2955ae9186970bf4deb3f6071b56526c0d`, independently reconstructed
in `counter_audit_one_sided_parabolic_holder.md`.

VERDICT: **NO_GAP_FOUND** for the common-time-base extension and
the stated radial measure verification.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: complete frozen source inspection
and independent reconstruction of the deterministic dominating
measure, exact marginal proposal rates, time-uniform cost/exit/source
estimates, polynomial moment time bound, and radial weak scaling.
Written mathematical audit, not formal verification.

## Deterministic domination and the literal finite clocks

Monotonicity gives `(z/2)nu_t(z)<=N_t(z/2)`, while weak scaling gives
`N_t(z/2)<=2^a1 N_t(z)`. Combining this with the appropriate bound
on N_t(z) above or below z=1 proves the displayed deterministic
bar_nu, including the transition range 1<z<2. Its mass above every
positive cutoff is finite; its first moment near zero and total
mass at infinity are finite because a1<1 and a0>0.

The common proposal acceptance ratio is bounded by one using
`nu_(t-s)(z+delta)<=nu_(t-s)(z)<=bar_nu(z)`. Its two marginal
subtractions are exactly the OSP subtractions with the same current
physical-time density. Both residuals are nonnegative and bounded
by their fixed dominating proposals. Thus the finite recursive
construction is valid for arbitrary jointly Borel time dependence.
No continuity of the base, convergence of bases, or existence of
an infinite-activity state-dependent law is used.

## Cost, stopping, and time modulus

OSP's integration-by-parts cost estimate and common-channel mass
apply at every current time with the same constants. The reset gain
and both unfavorable integrals are compared to the SAME
N_(t-s)(delta), so the explicit beta still yields a strict negative
drift. The normalization lower bound n0 makes that drift uniformly
negative on the bounded pre-stop gap interval. The normalization
upper bound n1 controls the ambient cutoff and the omitted small
marks by bar_nu. Thus the expected stopping time, true exit payment,
and epsilon-then-eta limits carry over without changing their logic.

The dominating proposal sum now has a deterministic density with
small-tail order a1 and large-tail order a0. Splitting large marks
from the sum of smaller positive marks gives the same probability
bound up to fixed constants, and its beta moment is
O(h^(beta/a1)) because beta<a0. This validates the scalar time
modulus; it is not a claim about a changing kinetic coordinate.

## Exact radial family

For v_r(z)=(r^(2q)+z)^(1/q)-r^2, write
`z=F_h(v_r(z))`, where h=r^2 and F_h(v)=(h+v)^q-h^q. The exact
logarithmic derivative satisfies 1<=vF_h'(v)/F_h(v)<=q. Inversion
therefore gives

    b^(1/q)<=v_r(bz)/v_r(z)<=b

for all r>=0,z>0,b>=1. This supplies the detailed justification
for the concise concavity statement in TSB4. Raising to power
-sigma/2 gives the exact stated weak orders. The two positive
factors in the density are decreasing in z, and N_r(1) has positive
finite bounds on the compact r interval, including its literal
r=0 value. The family therefore satisfies every TSB hypothesis.

The identity Y_(r(t))(x,0)=|x|^2 is exact even for merely measurable
r(t); there is no derivative of r to estimate at those sources.
The scalar trace still needs the classical regularity required by
OSP, which the application must verify or explicitly assume. The
source/exterior passage also remains an application obligation.

The warning at the end is essential and correct: a scalar time
modulus at fixed y does not control the time variation of
G(t,Y_(r(t))(x,v)) when v is nonzero. Same-time phase regularity
transfers immediately, but a full temporal estimate must use the
actual kinetic equation, for example the inherited STF2 temporal
bridge. No r' bound is present in the audited scalar theorem.
