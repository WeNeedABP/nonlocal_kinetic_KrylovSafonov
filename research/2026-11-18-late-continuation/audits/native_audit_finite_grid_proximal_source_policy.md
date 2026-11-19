# Independent audit of FGP31: finite-grid genuine source policy

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Source: `../notes/alternative_finite_grid_proximal_source_policy.md`,
FGP31 version 2, exact blob
`dbfa2a39fdfbb987562901f7715cd005983aa33a`.

Verdict: **NO_GAP_FOUND for the finite-grid actual-law construction.**
The note asserts neither an instantaneous limiting q_U law nor a
two-color overlap theorem.

The CPB margin row is continuous at every nonzero mark and lies in
the enlarged fixed ellipticity interval. Its scalar comparison with
the original row gives the exact lambda A_h/4 gain and the stated
rounding loss. The all-birth continuous-generator realization used
in CPB Section 3 and FPR Sections 5--6 is correctly identified; no
fixed inner cutoff or density estimate is substituted for it.

The rational positive-error near-minimizer selection is Borel:
U is continuous, each enumerated candidate is continuous, and the
first index satisfying its non-strict error inequality is measurable.
Density and continuity ensure an admissible index exists. Its free
offsets remain fixed throughout the segment. Thus the actual original
phase and lifted center have the same complete velocity marks and
the center satisfies X'=C exactly.

At a grid time the center is unchanged. Finite all-birth pasting
constructs a genuine history-dependent kinetic center law even
though the auxiliary phase is reselected. It is correctly not
identified with the instantaneous q_U law.

The segment candidate H is the smooth original h plus a constant
penalty. Its drift therefore has exactly the original margin-row
source, with no derivative of the envelope or penalty scale. The
reset identity `Delta H=eta_k-D_k`, D_k>=0, has the correct signs.
Summing the finitely many stopped formulas gives FGP9 including
the initial eta_0 and the literal nonnegative final receiving H.
Version 2 explicitly sums only resets actually performed, processes
an already triggered exit before a coincident grid reset, and
includes a new-image exit after its performed reset. This resolves
the otherwise ambiguous endpoint convention without changing the
budget.

For the absolute transport estimate,
`(Th)_+<=A+(Lambda/2)A_h` and the concatenated height identity yield
`-E int Th<=E U_0+sum eta+(q_+/2)E int A_h`.
The negative reset drops have the favorable sign in this last
inequality. Combining it with `|Th|=2(Th)_+-Th` gives the exact
coefficient in FGP10. All this work is on the newly constructed
actual auxiliary segments.

Finally every segment and every true receiver has the same frozen
nonnegative penalty. It is at most H, giving all geometry in FGP11
even when the auxiliary phase is no longer a current minimizer.
The honest original-source exit and the outside-image reset retain
their actual h+Q values. No source is assigned to a noncontact point
added by a completed image, and no continuum-grid passage is hidden
in the finite construction.
