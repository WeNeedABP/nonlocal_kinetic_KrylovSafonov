# Independent audit of the shell-resonance singularity theorem

Date: 2026-10-28. Reviewer: /root/counter_new.
Verdict: NO_GAP_FOUND in the stated theorem and actual focal corollary.
Reviewed source: row_shell_resonance_pure_phase_singularity.md, Git blob
8f244906d70a0c2a365decf155a6e44f2c2261c4.
The reviewer read the complete source, HLP1--3 and the actual-lift
construction, HLS1--3 and its smooth-started actual path limit, and the
previously checked focal identities. The inherited actual-existence
construction is a dependency; HPS does not manufacture a process merely
from its forward equation.

The resonant constant is exactly e Q(1)/2, strictly positive for strict
contrast. Removing that one zero-frequency term leaves frequencies of
absolute value at least (1-1/M)n_j. Their coefficient l1 norm is uniform
because disjoint shells give sum_i Q_(n_i)(n_j)<=c_sigma n_j^sigma.
Thus the Riemann--Lebesgue estimate holds uniformly across the entire
remaining infinite frequency family. Small D_M, independence, and an
invariant law are correctly absent from the argument.

Direct expansion verifies HPS3.1, including the factor 1/2 in both
terms. The cross term is bounded by |w|min(1,k|w|), whose stable
integral is O(1), O(log k), or O(k^(sigma-1)) according as sigma is
below, equal to, or above one. Every bound is o(k^sigma). The smooth
time derivative and finite signed forcing contribute O(k^(-sigma)).
Consequently the tested forward equation gives b_j mu converging to
zero against every smooth compactly supported spacetime test.

The decisive measure-theoretic step is valid: uniform boundedness of
b_j extends convergence to fixed bounded Borel tests by density in
L1(mu). Taking a fixed test that annihilates mu_s is therefore licensed.
On mu_ac, the nonconstant frequencies vanish by Riemann--Lebesgue,
leaving the positive constant times its mass. This avoids the false
general principle that weak limits of singular measures are singular.
The same proof treats finite sources and sinks locally in time.

For the kinetic example, the focal transformation gives exactly
k_kin(t,x,v,w)=k(x+(T-t)v,(T-t)w), with unchanged stable bounds and
increment evenness. On each compact preterminal interval its operational
time change is a C1 diffeomorphism. A null nonkinetic spacetime carrier
lifts to a null full-phase carrier by Fubini and the unit x derivative
of x+(T-t)v. This proves pure phase occupation singularity, while the
independent V_0 density still gives ordinary bounded spatial density
away from T. These are distinct projections and do not conflict.

The finite receiver density bound is also exact after disintegration
over (t,x): it is at most ||J||_infinity times the spatial density.
HPS's finite-source version shows why such a receiver does not force
an AC future full-phase component for this coefficient. No conclusion
about spatial L1/L2 rigidity, immutable spatial tags, or the classical
Holder target is obtained or claimed.
