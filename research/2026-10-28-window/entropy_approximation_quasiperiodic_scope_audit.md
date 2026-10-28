# Independent audit of the Borel quasiperiodic scope obstruction

Date: 2026-10-28. Auditor: `/root/entropy_approximation`.
Source: `borel_quasiperiodic_reference_scope_obstruction.md`, frozen
Git blob `46b1e136aa583a3c7962315e965bbdd7a0fbfa31`.
Verdict: **NO_GAP_FOUND** in the stated coding diagnostic.

The entire source was read. The map F(q)=(q mod 1,sqrt(2)q mod 1) is
continuous and injective: equality forces both q-q' and sqrt(2)(q-q')
to be integers. Its compact restrictions are homeomorphisms onto compact
arcs; their countable union C is Borel and the inverse is Borel. Each
compact arc is Lipschitz and has two-dimensional Haar measure zero,
so C is Haar-null. Density of the orbit is true but not needed for the
coding argument itself.

Composition of any jointly Borel radial coefficient with this inverse,
followed by a constant extension off C, gives a jointly Borel bounded
torus field with exactly the required orbit values, bounds and angular
evenness. Thus one fixed irrational frequency vector already encodes
every Borel radial coefficient. Its Haar equivalence class is nevertheless
constant. A Haar-L2 norm or posterior variance of that equivalence class
cannot control evaluation on C. The source correctly distinguishes this
from genuine circle periodicity, whose exact Lebesgue disintegration is
what LPE uses. There is no missing exceptional-set issue in the exact
Borel formulation.

The limitation concerns the representative, not merely the arithmetic.
A specified continuous torus field would be determined by its values on
the dense orbit and cannot be altered there alone. Quantitative regularity
can give a legitimate inherited Hilbert factorization. For example, for
an m-dimensional torus field with a uniform H^s norm M, s>m/2, Fourier
coefficients a_n satisfy sum_n(1+|n|^2)^s|a_n|^2<=M^2. Taking Hilbert
coordinates a_n(1+|n|^2)^(s/2) and
exp(i n.omega q)(1+|n|^2)^(-s/2) gives a bounded factor budget
M^2 sum_n(1+|n|^2)^(-s), independent of frequency arithmetic. Sobolev
embedding supplies the specified continuous representative. This is an
application of the inherited Hilbert mechanism, not a new theorem for
arbitrary continuous fields or arbitrary Borel representatives.

For a finite Fourier approximation with N modes and only a uniform
L2 bound on the field, the elementary factor cost grows like N. The
source makes no unsupported claim that this complexity stays bounded
when arbitrary Borel radial rows are approximated. The separate radial
channel criterion/lower-bound probe records the quantitative independent-
label obstruction to such a uniform-complexity inference.

No source repair was requested. This diagnostic does not disprove the
classical Holder target; it rules out using arbitrary Borel torus notation
as an additional structural hypothesis.
