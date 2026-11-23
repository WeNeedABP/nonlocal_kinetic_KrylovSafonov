# Independent audit of GEF35-contact

Date: 22 November 2026. Auditor: `/root/original_communication`.
Source: `contact_gamma_endpoint_factorization_and_outer_source_split.md`,
exact blob **fe3e6ef4b9cc455ca317792332aa28701f72ed7c**.
Conclusion: **NO_GAP_FOUND in the stated compact factorization, global
factor obstruction, and outer-source split. No balanced Gamma law or
target closure is audited or inferred.**

## Reconstruction

The Gamma multiplier is bounded by C(1+|xi|^sigma)^(-k). Thus the
displayed condition sigma*k>d+m pays every derivative through m by
absolute Fourier inversion. For m=floor(d/2)+1 one indeed has both
m>d/2 and m<d+sigma, including d=1 and d=2 at arbitrarily small sigma.
Consequently the cutoff times |w|^(d+sigma) times the endpoint density
has uniformly bounded H^m norm. The real Fourier evaluation construction
is a literal Hilbert factorization; its zero extension outside the
fundamental box is necessary and is present in the inspected version.
The normalized h change of variables leaves the row bounds unchanged.

For the obstruction, I reconstructed the exact excess density
R^(-d-sigma)f_i(w/R), its rate R^(-sigma)||f_i||_1, and the independent
compound-Poisson expansion. The one-excess term scales to
p_(t/R^sigma)^eta*f_i. Its Gamma average tends to (E S)f_i=f_i; domination
uses t||f_i||_infinity. The modified zero-excess term has error at most
C R^(-sigma)t^2 after tail normalization. The sum of all terms with at
least two excess jumps is bounded by
C R^(-sigma)t^2 exp(Ct/R^sigma), whose Gamma expectation vanishes for
large R. These are pointwise density estimates at the sampled distant
marks, rather than total-variation estimates used as pointwise ones.

After dividing by nu(omega_j), the sampled matrix is exactly a common
column vector plus epsilon times the Walsh matrix and a uniformly small
finite-matrix error. Its nuclear norm is bounded below by
(epsilon/2)N^(3/2)-CN. Every Hilbert factorization with norm product R_H
has nuclear norm at most N R_H. This yields G15. The a.e. factor version
can be sampled in common full-measure neighborhoods of finitely many
marks. Smooth finite excesses and the stable floor give the required
continuity there; the high-shape regime already proved in Section 2
also suffices independently.

For the native outer split, the upper endpoint bound and E S=h give
q_outer<=C and rate at most C/(h R^sigma). I checked the adjoint sign
directly:

    <L^*(Xn)-X L^*n,phi>
      =int n q_outer [X(source)-X(receiver)]phi(receiver)nu.

The source terms cancel, leaving exactly the stated receiving
commutator. Its TV norm is therefore paid by the ORIGINAL full
receiving J1_X. Multiplication by X is legitimate because the outer
operator has finite rate. The uncolored L^*n still has only the rate
bound C||n||/(h R^sigma); the native commutator does not pay it.

## Scope retained

The compact Hilbert bound depends on R and k, and the global obstruction
is a family statement, not a statement that a native selected row must
realize Walsh complexity. Taking physical-scale outer cutoff sends the
normalized R to infinity. No uniform factor bound survives that step.
The source retains every outer receiver and does not implement or claim
the still-separate Gamma-duration balanced-law construction. No repair
to the mathematical assertions was requested.
