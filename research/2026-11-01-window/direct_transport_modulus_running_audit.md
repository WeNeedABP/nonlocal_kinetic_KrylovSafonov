# Audit of the fixed-modulus controlled running-source separation

Date: 2026-11-02. Auditor: `/root/direct_route`.
Exact source: `direct_transport_modulus_running_obstruction.md`,
blob `970f954272e4abd5140d1a6118a815df44330a2f`.
Verdict: PASS, including the predictable-field-with-memory scope.

Concavity and omega(0)=0 imply subadditivity, so the repair field on
one half-line has modulus K omega. Across zero its two magnitudes
are each bounded by K omega of the full separation. Clipping preserves
the resulting 2K omega modulus. The field is continuous and monotone
in the spatial error, retaining BRS's pathwise ODE well-posedness.

The fixed velocity mesh r/4 gives rounding error at most r/8. On a
quiet cell the total center error is at most r/4, so the cap r/2 on
the repair leaves clipping inactive. For small ell the spatial repair
itself is uncapped on |Y|<=ell/2. Monotonicity of omega proves TMR4,
and ell/omega(eta ell) tends to zero for each fixed eta. This requires
no finite integral down to zero and works for the stated Osgood example.

For distinct fixed slopes, at most |c-c'|Delta/ell+2 periodic windows
of image length 8eta ell meet the image interval. Dividing by |c-c'|
gives exactly TMR5. Equal slopes have separation ell/2 and cannot be
bad at the chosen eta. The union over the finite slope set and cells
therefore has measure bounded by TMR6, independently of the number
of possible spatial intercepts.

After center truncation, those intercepts are nevertheless finite,
which permits compact smooth separation. Outside the slightly enlarged
bad-time set, two closed radius-eta ell tube families are disjoint;
their compactness gives positive full spacetime distance. The smooth
separator is therefore legitimate. The five terms in TMR7 account
for every lost portion of occupation.

The parameter order M, eta, Delta, ell leaves the spatial modulus,
its constant K, and the control amplitude r fixed. In particular a
fixed non-Lipschitz concave modulus does not repair the relaxed
occupation-overlap argument. For omega(h)=h the computed repair time
is independent of ell, so only this construction stops there; the
source correctly claims no converse theorem. Its random fields retain
the frozen cell history. Neither a deterministic memoryless drift nor
an actual kinetic stable-row counterexample is asserted.
