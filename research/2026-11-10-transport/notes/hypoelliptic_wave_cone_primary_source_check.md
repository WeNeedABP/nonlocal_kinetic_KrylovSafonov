# Primary-source check: hypoelliptic wave cones

Date: 2026-11-10 UTC. Author: /root.
Status: source-interface check and open extension, not an application theorem.

Source: G. De Philippis, A. Gervani, A. Massaccesi and D. Vittone,
*A-free measures and the Rank-one Theorem in Carnot Groups*,
arXiv:2609.25895v1, submitted 22 September 2026.

- Author-maintained record: https://cvgmt.sns.it/paper/8003/
- Paper: https://arxiv.org/pdf/2609.25895
- Inspected: Theorem 1.2, Remark 1.4, Sections 2.1, 3.1--3.2,
  and Definition 4.2 / Lemma 4.3. The proof of the main theorem has
  not been independently reconstructed in this note.

Theorem 1.2 restricts the singular polar of a finite-dimensional
vector-valued measure satisfying a left-invariant differential constraint
on a Carnot group. The relevant cone is defined through hypoellipticity
of the principal frozen operator's square. Remark 1.4 also addresses a
measure-valued right side and sufficiently regular variable coefficients.
The harmonic-analysis inputs include positive Rockland operators.

## Exact interface with the present problem

The original nonlocal kinetic equation does not directly meet that theorem.
The jump coefficient is a measurable function of an entire mark variable,
and the forward collision term is nonlocal. The paper's finite-dimensional
differential-operator hypothesis is therefore absent.

There is also a grading issue. The kinetic Lie algebra has velocity fields
V_j, the flight field T, and brackets [V_j,T]=X_j. Its natural dilation assigns
weights 1, sigma and 1+sigma. At local order sigma=2, this is a positive
grading, but its degree-one layer does not generate T. Calling this natural
grading a Carnot stratification would be incorrect. An extension of the
measure theorem to the appropriate graded group would need its own proof.

One could instead assign degree one to both V and T, giving a step-two
stratification, but then the kinetic operator's velocity diffusion and
transport have different homogeneous orders. Its principal part loses T
under that dilation and no longer supplies the desired spatial
hypoellipticity. This change does not solve the interface.

FGT's finite integrated quadratic jump variation permits a distributional
second-order representation of its jump generator by integrating Hessians
along jump segments. That coefficient measure lives at intermediate
receiving velocities. It is not established to be uniformly comparable
to the original occupation measure. Replacing it by a positive matrix
multiple of that occupation would be an unjustified prior change.

## Concrete remaining test

The ordinary spacetime moment matrix

    T = integral (1,v) tensor (1,v) M_t(dv) dt

is a separate possible use of the new moments and integrated drift bounds.
Its row divergences are measures after localization. Standard
divergence-controlled matrix results can constrain its singular polar,
but they do not by themselves make the conditional velocity covariance
nondegenerate. The constant reset source is a candidate additional input
for that nondegeneracy or a source-by-source dimension argument.

No absolute continuity, common spatial occupation, decoder regularity,
or target Hölder estimate follows from the source check performed here.
The next executable action is to prove a precise occupation domination
or covariance statement from the actual reset law, or to formulate and
prove an appropriate nonlocal/graded measure theorem. Neither premise
is imported from the cited paper.
