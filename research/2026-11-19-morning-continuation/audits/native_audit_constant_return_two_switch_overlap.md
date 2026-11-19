# Independent audit: constant return mode and two true switches

Date: 19 November 2026 UTC. Reviewer: `/root/native_law`.

CANDIDATE: CRM32,
`../notes/alternative_constant_return_mode_two_switch_overlap.md`,
frozen Git blob `8d153c08d3f34589471dfd3c9faa5763fc957265`.

ACTUAL REVIEW: read the complete source and reconstructed the genuine
two-receipt density, the one-dimensional inverse-time Jacobian, the
common spacetime measure, and the source-weighted consequence. The
reviewer also previously read/wrote the complete ZDH32 source and
read its independent audit at the exact versions cited by CRM32.

VERDICT: **NO_GAP_FOUND** in the stated switching-law theorem and its
conditional ZDH specialization. This is not an audit that the required
constant return mode can be installed in the native full stable law.

## 1. The randomized coordinate is retained after its actual receipt

For a first switch tau in (0,T/4), the first constant-mode leg gives
X_tau=x_i+b tau. Along the realized selected mode-1 leg the coordinate
Y_s=X_s-b s has almost-everywhere derivative in [a,A]. It is therefore
strictly increasing and bi-Lipschitz. For y in J, the condition

    x_i<y<x_i+a T/2

places its unique hitting/second-receipt time in
tau<s<tau+T/2<3T/4. Its inverse derivative is at least 1/A almost
everywhere. This calculation is valid separately for every tau and
each selected leg; it does not differentiate the flow in its initial
point and does not require smooth dependence on tau.

After the second true switch the mode-0 drift preserves Y exactly,
so the observed X_t is y+b t. The two constant-rate clock density,
including no third switch, is precisely

    q0 q1 exp[-q0 tau-q1(s-tau)-q0(t-s)] d tau ds.

For t<=T it is bounded below by q0 q1 exp[-max(q0,q1)T]. Integrating
the inverse-time Jacobian over tau of length T/4 gives exactly CRM3.
All histories are a restriction of the genuine common switching law.
No post-receipt weak limit or artificial density is substituted.

## 2. Same physical time and common spatial strip

Both initial laws dominate c_T times Lebesgue measure on J+b t for
every t in [3T/4,T]. Integrating dt gives the common component of
mass c_T |J| T/4 in CRM5. The observation-time coordinate is retained.
The strict containment in CRM2 supplies the required positive margins;
it is a substantive hypothesis, not a conclusion for arbitrary starts.

## 3. The weight deletion and honest-source qualification

For nonnegative actual own heights, 1-exp(-theta H)<=theta H gives
the exact deletion estimate CRM7 after integrating the expected source
bound. Removing two positive measures can reduce the mass of a common
component by at most the sum of their removed masses, proving CRM8.
At zero births, a sufficiently small fixed testing theta leaves positive
mass. This does not require rebuilding a previously constructed
drift-preserving law for that testing theta.

The reviewer requested and, with the author's explicit authorization,
added one scope clarification: ZDH's expected normalized-height bound
holds up to the honest source stop. In the specialization, the actual
bounded-weight exit loss must be subtracted and then removed by ZDH's
growing-box moment estimate in the classical limit. No unrestricted
post-exit height bound is assumed. The abstract CRM6 statement and all
two-switch formulas were unchanged by that clarification.

## 4. Exact remaining premise

The lemma requires an EXACT constant return mode. A nearby rough
return drift, small displacement error, or a velocity-only stable
process does not preserve Y after its second receipt and is not covered
by this proof. CRM explicitly keeps the installation/source-cost
problem open. The ZDH contradiction would require this geometry and
its original full receiving ledger on the SAME actual source law.
