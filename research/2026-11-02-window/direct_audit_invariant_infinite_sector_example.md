# Independent audit of the invariant infinite-sector example

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Frozen source: `current_invariant_infinite_sector_example.md`, blob
`f45bd91101f826f2b5f1c43dab8a1ee10c118616`.
Verdict: **NO_GAP_FOUND** in IWE1--IWE6. It is a strict separation of
additional structural hypotheses, not a Holder counterexample.

The angular construction is nonzero because q cot(q/2) is nonconstant
on an interval of q values seen by S^(d-1) when d>=2. Orthogonal
projection gives integral a(1-cos q)=0 and the strictly positive
C_a=integral a q sin q. Both angular functions are even, so a is even
and the original increment-even row and its stable bounds are exact.

For the incoming adjoint row the phase is z-q. Its angular defect is
sin z times integral a(cos q-1), minus cos z times integral a sin q.
Both vanish, at EACH radius. Thus every radial hard cutoff preserves
Lebesgue measure, and the full distributional invariant identity
passes using the L1 paired-second-difference estimate. Arbitrary
Borel dependence of b(t,x) causes no change, since a velocity jump
keeps its physical t,x fixed.

For the square mismatch, the cross angular term is odd. The remaining
sin^2 z and cos^2 z coefficients are both positive, because the smooth
nonzero a cannot be supported on the null equator q=0. Their minimum
therefore gives the uniform lower bound for every z, including zero.
The annular sector quotient and its power r^(-sigma) follow with the
stated stable denominator. For an arbitrary bounded positive weight,
Lebesgue differentiation makes its squared increment average tend to
zero, while that angular mismatch stays positive. The exact two-term
split and |A+B|^2>=(1/2)|A|^2-|B|^2 then prove divergence for every
such candidate weight at almost every velocity. This also applies
sectionwise to dynamic weights. It does not contradict IWS's bounded
form conclusion, which is a different assertion.

For the first moment, angular reflection kills every component except
the first. The surviving sign is negative and its coefficient is
exactly epsilon b C_a. The radial power is r^(-sigma), as in IWE13.
The substitution u=|v_1|/r gives the logarithm at sigma=1 and the
factor |v_1|^(1-sigma) at 1<sigma<2. Integration by parts gives the
positive constant in IWE15; pairing each positive sine half-period
with the following negative half-period proves its strict sign.
The omitted lower-u interval contributes O(R^(1-sigma)), so the
claimed essential unboundedness near v_1=0 follows. It is not only a
failure at the null hyperplane.

The comparison with the official Imbert--Silvestre Section 4 premise
is accurate: that source imposes the stated receiver-antisymmetric
first-moment bound when sigma>=1. IWE tests that sufficient hypothesis,
without asserting that it is necessary for all regularity arguments.
The all-order IWS dyadic proof instead uses original row evenness and
the full invariant product identity.
