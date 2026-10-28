# An exact spatial color requires a conditional moment matrix with no continuous patch

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: auxiliary corollary, author reconstructed; fresh audit requested.
This is a restriction on the conditional moments of an exact LSP failure law,
not an assumption supplied by the original measurable kernel hypotheses.

Inputs:

- TFS: `tagged_full_support_dense_covariance_degeneracy.md`, source
  `6513ca66f5e822b6db5110284a9902f0a9147fda`.
- CAO: `conditional_covariance_adjoint_overlap.md`, source
  `8239f5ca07a37993f6f6de34bf1954e6c64848a8`.
- WGC: `label_rigidity_continuous_whole_graph.md`, WGC1--4.

## CMC1. Statement

Let an actual conservative predictable stable-comparable kinetic law carry a
nontrivial initial binary label I with `I=chi(t,X_t)` for dt tensor P-almost
every point. Write

    mu(dt,dx)=dt Law(X_t)(dx),
    A(t,x)=E[exp(-|V_t|^2)(1,V_t) tensor (1,V_t)|t,X_t=x].

Then A has no jointly continuous representative on any nonempty open
spacetime patch O contained in (0,T)xR^d. Precisely, there do not exist such
an O and a continuous matrix field A_tilde:O->Sym_(d+1) with
`A_tilde=A` mu-almost everywhere on O.

## CMC2. Dense degeneration forces a continuous representative to be singular

Suppose such O,A_tilde exist. The full-support conclusion TFS5.1 implies
that every nonempty open subset of O has positive mu mass. Since A is
positive semidefinite and bounded mu-a.e., continuity and full support make
A_tilde positive semidefinite and bounded by the same structural upper
constant at EVERY point of O. A negative eigenvalue or excessive upper
eigenvalue would persist in an open neighborhood of positive mu mass.

If A_tilde were positive definite at any point, continuity would give an
open ball B compactly contained in O and kappa>0 such that A>=kappa I
mu-a.e. in B. This contradicts TFS5.2. Hence

    rank A_tilde(t,x)<=d at every (t,x) in O.                 (CMC2.1)

On the other hand A_00>0 mu-a.e., because exp(-|V|^2) is strictly positive
and the conditional velocity law is a probability. Thus A_tilde,00>0 at
some point of O. Shrink to an open ball O_0 where

    A_tilde,00>=a_*>0.                                      (CMC2.2)

## CMC3. A maximum-rank patch has a continuous null direction

Let r be the maximum attained rank of A_tilde on O_0. Since ranks are
integers in {1,...,d}, such r and a point attaining it exist. The r positive
eigenvalues there remain bounded below on a smaller connected open ball
O_1. Maximality of r on O_0 prevents any additional positive eigenvalues.
Therefore the rank is exactly r throughout O_1 and the orthogonal projection
P onto its null space is continuous there. One can see this from the spectral
gap separating zero from the positive eigenvalues, or by local continuous
matrix inversion on the range.

Choose a coordinate vector e_k with P(z_*)e_k!=0 at one point z_* in O_1.
On a still smaller open ball O_2, define the continuous unit null vector

    q(z)=P(z)e_k/|P(z)e_k|=(s(z),xi(z)).                      (CMC3.1)

The velocity part xi never vanishes: if xi=0, then q would be a nonzero
multiple of the time coordinate vector, contradicting (CMC2.2) and
q^T A_tilde q=0. Shrink once more if needed so |xi| has a positive lower
bound. The fields

    n(z)=xi(z)/|xi(z)|,         c(z)=-s(z)/|xi(z)|             (CMC3.2)

are continuous on O_2, with |n|=1.

At mu-almost every z in O_2 the Gram-matrix identity gives

    0=q(z)^T A(z)q(z)
      =E[exp(-|V|^2)|s(z)+xi(z).V|^2 |t,X_t=x].             (CMC3.3)

Consequently the WHOLE occupation in O_2 obeys `n(t,X_t).V_t=c(t,X_t)`.
This is not a restriction to the singular part of mu; it holds for the
complete population at every base point outside a mu-null set in O_2.

## CMC4. Transverse stable jumps contradict the continuous whole graph

The fields in (CMC3.2) satisfy the spatial continuity and Borel time
hypotheses of WGC. Its Palm/Lusin trace argument forces every jump inside
O_2 to be tangent to the same pre/postjump hyperplane. The stable lower
density assigns positive annular rate to transverse marks, so WGC gives

    mu(O_2)=0.

This contradicts TFS5.1. Therefore the assumed continuous representative
cannot exist, proving CMC1.

The statement is stronger than requiring the failure law to contain one
irregular separating interface: its conditional weighted moment matrix must
fail to admit a continuous representative on EVERY open patch. No regularity
of that matrix is currently derived from the target's original assumptions.
In particular this corollary does not replace the unresolved conditional
covariance or mixed-current estimate.
