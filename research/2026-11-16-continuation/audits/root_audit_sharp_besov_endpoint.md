# Audit of the unrestricted-row Besov endpoint

Date: 2026-11-16 UTC. Reviewer: `/root`.

**NO_GAP_FOUND in the auxiliary operator statements.** This review binds
BEP26 v1, `../notes/challenge_sharp_besov_endpoint_for_unrestricted_rows.md`,
Git blob **050010e96980052bb9c59daaab484ac4146d421f**. I read the entire
note and checked it against FGD26 v1
**d9d83d42bd8ceabb0627051ae81ba5196a79b11f**, whose complete construction
was reviewed in **cb746af4882a0fbbf1413b87c4dcaff745c3fbb7**.

The positive estimate follows from the actual absolute second-increment
integral. A reproducing Schwartz kernel gives the second-derivative
bound for each dyadic block; splitting marks at the inverse frequency
then gives exactly `2^(ell sigma)`. Minkowski proves the fine-index-one
bound, including p=1 and infinity. The real-line and higher-dimensional
versions use the same kernel calculation and do not insert a periodic
function into a finite-p Euclidean norm.

The specified cutoff has `psi(1)=1` and vanishes at every other dyadic
power. Choosing FGD's base to be `2^m` therefore gives the exact displayed
block norms. The sequence `1/j` belongs to every `ell^r`, r>1, and not
to `ell^1`; FGD's single fixed coefficient gives the claimed failure for
each finite p. The reference resolvent counterexample uses the already
proved finite-p lacunary bound and an exact smooth resolvent identity.
No p=infinity negative resolvent statement is silently inferred.

I checked the additional Euclidean localization rather than relying on
periodic norm equivalence. Integration by parts on a modulated compact
cutoff gives the low-output-frequency decay; the high-output-frequency
bound follows from the rescaled kernel's antiderivative. With M>sigma,
the dyadic off-diagonal sequence is summable. The fixed physical mark
separation from the cutoff's transition region bounds the operator
error on a full period. Finally the fractional product identity has a
uniform Lp remainder: one power of the mark suffices when sigma<1;
for sigma>=1 the uniform local Lp bound for the sine derivative series
supplies the second power. Large marks use the compact cutoff and the
uniform bound on f_N. Thus the Euclidean negative statements have their
own complete integrability argument.

The resulting conclusion is precise: `B^sigma_(p,1)` controls arbitrary
bounded rows, but finite-p reference data do not supply that endpoint.
Replacing the failed Sobolev absorption by this Besov norm alone cannot
close the proposed perturbative proof. Nothing here implies failure of
the exact classical Hölder estimate.
