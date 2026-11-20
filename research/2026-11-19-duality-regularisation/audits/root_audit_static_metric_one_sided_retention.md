# Root audit of the static full-metric one-sided retention theorem

Date: 19 November 2026. Auditor: `/root`.

Frozen source: `../notes/mollification_static_metric_one_sided_retention.md`,
blob `a58053936244ec28ab656f8e226518220c6d3d8b`, complete B1--B19,
including the whole-reserve Bihari refinement B16a.

Verdict: **NO_GAP_FOUND in the stated auxiliary theorem and conditional
gate.** The comparison B19 is still an unproved parameter requirement.
This audit does not prove the unrestricted target or declare that the
displayed sufficient gate is impossible.

## Reconstruction

1. In forecast coordinates Y=X+(T-t)V, the centre has no deterministic
   Y drift and a velocity mark changes (Y,V) by J_c w=(cw,w). A fixed
   matrix H therefore introduces no metric derivative. At a true contact
   the time derivative is exactly the original material derivative.
   Jointly translating contact and centre keeps their penalty unchanged,
   so the full original receiving gap comparison is legitimate.

2. The widened-row scalar estimate retains simultaneously
   `(lambda/4) int |delta^2 U|` and `lambda int G_w`, with the half-centred
   generator normalization included. Applying the linear concave cap
   retains its full remainder, at least `(lambda/2)G_phi`. Thus
   `int|delta^2 F| <= phi' int|delta^2 U|+2G_phi` proves B6 while the
   receiving reserve B7 remains. The two displayed lower bounds are not
   obtained by double-spending the same portion. At plateau points the
   original receiving reserve vanishes and the negative outgoing cap
   increments pay the curvature reserve directly.

3. The selector radial estimate uses only K_* and the floor Sc. Its
   full proposal and multiplicative-source integrals are proportional
   to `int_0^T (T-t)^(-sigma/2)dt`, finite precisely for sigma<2.
   Hence there are almost surely finitely many independent proposals
   on the entire horizon. The last proposal precedes T almost surely;
   the time-T definition of the row has no compensator effect. The
   deterministic baseline remains between ell and u and preserves the
   full kinetic relation and stable small marks.

4. The upper-reference likelihood is bounded by exp(A_prop) on the
   entire path sigma field through T. The independent no-proposal event
   has mass exp(-A_prop). Its additive baseline is the convolution of a
   constant-ell kinetic law with the same independent additive remainder
   for both entrances. Positive convolution preserves the reference
   common component. Therefore B12 and the terminal density comparison
   follow without an endpoint-occupation inference.

5. For H=Q diag(I,(1+T^2)I), two contacts of penalty at most h satisfy
   `|Delta v|<=2 sqrt(h/[Q(1+T^2)])` and
   `|Delta x|<=2 sqrt(h/Q)+2T sqrt(h/[Q(1+T^2)])`.
   The stated all-time original-coordinate bound follows. Its kinetic
   gauge bound and B13 are sufficient. The native sum/difference
   calculation is exactly the fixed-height one in C, including the
   guard Lipschitz term and classical-first error. It proves both
   low-colour uniqueness and the literal original receiving margin.
   No equality of terminal contacts and terminal centres is required:
   the envelope low sets themselves are disjoint.

6. Preterminal source passage uses the audited fixed-q companion. The
   source coefficient in B9 is integrable through T, so boundedness,
   fixed-classical continuity, true stopped values and Fatou pass B16
   to T. Alternatively B9a gives the same stopped Bihari inequality
   as root N6--N7 with r=sigma/2 and a0=0. Including the full reserve
   in n before applying concavity is essential and is done correctly.
   Both entries of B16a bound endpoint plus reserve, so their minimum
   also does. Actual nonzero approximate births must be retained until
   the prescribed limit, as the cited source interfaces require.

7. At a first height exit F>=h because M>h. Before that exit, every
   counted opposite-colour jump has receiving work at least gamma;
   compensation with q<=u gives B18. Continuous or accumulating small
   jump changes cannot bypass low-colour separation at a fixed
   continuous classical stage. The globally valid guard removes the
   former region-source failure term, rather than silently deleting it.
   The common terminal measure must charge one of the two complements
   at least its own mass. Thus the strict inequality B19 is indeed a
   sufficient contradiction criterion.

## Scope

The simplification is substantive: the finite-height comparison requires
separated envelope low sets, not an exact terminal contact trace. Fixed
precision removes metric reaction and permits the linear cap beta=1.
The native precision/receiving-margin and source/overlap comparison is
still present. The available small-time lower bound on reference common
mass has higher order than the leading ST height debit, so taking a
smaller T alone is not a proof. No stronger asymptotic claim is inferred
from this sufficient-bound calculation.
