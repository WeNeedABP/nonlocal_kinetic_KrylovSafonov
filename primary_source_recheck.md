# Two primary-source interfaces rechecked on 2026-10-24

This is a focused source check requested during the active research
window. It changes no frozen proof or target verdict.

## 1. Kinetic Fourier cancellation

Primary text: Loher--Mooney--Mouhot, arXiv:2610.03083v2,
<https://arxiv.org/html/2610.03083v2>.

Checked Theorem 1.1, Section 1.3, Sections 2.3--2.6, and Sections
4.2, 5, 6.1--6.3. Theorem 1.1 concerns local diffusion, with either
position-independent coefficients A(t,v), or autonomous d=1
coefficients a(x,v). The common minorant in Section 2.5 comes from
one velocity-only backward parabolic equation. Section 6.1 exchanges
position and time; independence from the old time is essential there.
Neither supplies a common continuation for general hidden-state
dependence. Section 1.3 explicitly obstructs the stronger uniform
Fourier total-variation decay when position dependence is admitted.

Thus these passages supply no additional full-class input beyond the
mechanism already isolated in the repository's SHF and stationary
arguments. The counterexample concerns a Fourier transform retaining
terminal velocity; it is not an obstruction to projected spacetime
occupation. Its oscillating velocity factor integrates to zero, so
one must not identify that example with a concentrating spatial
marginal. This recheck is of the named interfaces, not a full-paper
correctness audit.

## 2. Nonlocal integral-ABP failure

Primary text: Jiang--Xu, arXiv:2610.16162v1,
<https://arxiv.org/html/2610.16162v1>.

Checked Theorem 1.1, Corollaries 1.2--1.3, Lemma 3.4,
Proposition 3.1 and the iteration in Section 4. For every dimension,
order 0<sigma<2 and strict ellipticity interval, Theorem 1.1 uses one
fixed coefficient, smooth away from zero increment and radial in
the increment. Compact smooth sources bounded by one have supports
shrinking to zero measure, while compact smooth subsolutions remain
uniformly positive on an interior ball. The fixed-operator qualifier
is stronger than merely varying the operator with the source.

The construction uses periodic adjoint concentration at successively
smaller increment lengths. Its mechanism is consistent with the
repository's invariant-law and variable-reference diagnostics.
However it is an integral maximum-estimate counterexample, not a
Holder counterexample: the source L-infinity bound does not shrink,
and a positive interior plateau alone violates no Holder estimate.
Embedding its variable as the kinetic velocity likewise supplies
no spatial oscillation or projected-source counterexample. The
operator's centered-difference convention contributes a factor two
when matched to the target's even first-difference convention.
