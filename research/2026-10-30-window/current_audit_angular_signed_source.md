# Independent audit of the angular signed-source extension

Date: 2026-10-30. Auditor: `/root/sharp_current`.
Verdict: **NO_GAP_FOUND**.

Frozen source: `scalar_angular_finite_source_exclusion.md`, Git blob
`8863f13f566b963dbf39a60cec455b82fb06ffd8` (AFS).
The complete note was read and its source terms independently checked.
The underlying RAE flux is audited in
`current_audit_renormalized_angular_flux.md`, blob
`bdd659bc6a7b3ad941431c8d823dae4a52dbe956`.

## AAS1. Exact signed integration

The source equation gives J'=S-c_beta yF, with
J=H'+y^2F/p. Both J and H have locally BV representatives exactly as
in RAE. Right-continuous integration from zero produces

    H(y)=H_0+j_0 y-c_beta yI(y)+d_beta M_2(y)
                       +integral_(0,y](y-s)S(ds).

An atom of S at zero belongs to the jump of J and is already included
in its right limit j_0; it is not counted twice. The coefficient
d_beta>=0 and M_2<=yI give the displayed upper bound for H(y)/y
with the additive constant |S|((0,infinity)). Averaging and the
RAE sublinear absolute mean force I(infinity)<infinity.

Finiteness of S allows dominated convergence of
1_(s<=y)(1-s/y) against S on the positive half-line. The zero averaged
limit of H(y)/y therefore fixes
j_0=c_beta I(infinity)-S((0,infinity)). Substitution gives exactly

    H(y)=H_0+c_beta y[I(infinity)-I(y)]+d_beta M_2(y)
                       -integral_(0,infinity)min(y,s)S(ds).

All F terms after H_0 are nonnegative. No sign of S is assumed.

## AAS2. The source moment and contradiction

For sigma<1, the pointwise inequality

    min(y,s)/y^(1-sigma)<=s^sigma

holds separately for s<=y and s>=y. At each fixed s its left side
tends to zero as y tends to infinity. Thus the finite sigma moment
of |S| implies that the absolute source primitive is
o(y^(1-sigma)). This is a genuine little-o estimate, so it bounds
the complete dyadic average by an arbitrarily small multiple of
R^(1-sigma) for all sufficiently large R. It cannot pay RAE's fixed
strictly negative leading coefficient.

For sigma=1, the assumed first moment instead bounds that primitive
uniformly. This contradicts RAE's negative logarithmic mean. Hence
F=0, and the distributional equation then gives S=0, including atoms
on either half-line and at zero.

## AAS3. Scope check

The finite signed source and its sigma moment are indispensable
displayed hypotheses. A stable incoming tail |y|^(-1-sigma) has an
infinite sigma moment and is not mistakenly covered. The result
remains a stationary angular theorem with finite positive F and
beta>=3. No reduction of an arbitrary physical-time/position-dependent
Gaussian birth population to that angular equation has been proved,
and the note correctly leaves that actual-source interface open.
