# Independent audit of finite affine spacetime pasting

Date: 2026-10-28. Auditor: `/root/final_minty_audit`.
Target: `late_affine_hyperplane_pasting_exact_holder.md` (HPP).
Verdict: the finite-hyperplane proper-class theorem passes, relative to
the explicitly inherited ASC/ROR/LSP interfaces. The local raw-law
argument pays the new spatial localization. The unrestricted target
remains unresolved.

## 1. Fixed finite arrangements leave a genuine fixed island

After every kinetic normalization, the spacetime change of coordinates
is invertible affine. A nontrivial affine hyperplane remains one, and a
cell's coefficient remains `kappa(a t+b.x,v,w)` after absorbing an
additive constant into kappa. There are still at most N cuts.

Normalize each hyperplane normal to unit length. Compactness of the
normal sphere and the extended real offset line supplies a simultaneous
subsequence for all finitely many cuts. A cut with divergent offset
eventually misses a fixed compact observation cylinder. The finite
limiting cuts form a Lebesgue-null set and cannot cover its interior.
Choose a point off that set, then a closed ball with positive distance
from every limiting cut and from the observation boundary. The normal
and offset convergence imply the approximating cuts all miss this
ball eventually. A smaller product cylinder is consequently contained
in one approximating cell for every late index.

The radius need not have an explicit lower bound in N: every
contradictory failure sequence has a fixed positive radius after this
compactness extraction. This suffices to disprove failure of a
structural estimate for fixed N. No conclusion uniform as N tends to
infinity follows. The selected island stays at finite normalized
position; it is not an artificial extension region receding to infinity.

## 2. The original-classical raw representatives are retained

One must choose each represented per-cell Borel kernel as the global
raw representative BEFORE running the finite-interlacing construction.
The original equation agrees with it almost everywhere on the original
equation region. TBI's phase density pays this discrepancy and the
spacetime-null cut boundaries in the original classical residual
identities. Arbitrarily altering positive-measure subsets to repair
exceptions would destroy the class and is not part of HPP.

The small-increment additive baseline and the one fixed marked-J
subtraction preserve the per-cell formula. The expanding original
equation domains eventually contain the fixed island and every bounded
velocity ball selected later. Thus the ASC/ROR/LSP diagonal yields the
same actual tagged path limit Q. There is no class or Markov assumption
on Q, and no substitution of a freely selected weak law.

This representative choice also makes the later same-driver statement
literal. At each retained base, the single-cell surrogate and the
piecewise raw construction have identical kernels. They use the same
additive stable baseline and finite marked proposals, so inductively
their paths agree until leaving the retained region. This uses the
specified explicit finite-interlacing construction, not pathwise
uniqueness for an arbitrary infinite-activity Borel martingale problem.

## 3. Spatial confinement creates no additional Fourier weight

For a finite limit c of the normalized ASC slope, choose
`v_*=(1-c)e1` and a small ball of velocities. Prescribe a small interval
of admissible killing radii and fix the physical duration h using the
UPPER endpoint of that interval:

    h (|v_*|+R_max) < spatial margin.

Every surviving velocity-confined path then stays inside the same
spacetime cylinder, irrespective of its jumps. A generic radius can
subsequently be selected from the interval as in ASC3. Although c may
be very large, it is a finite subsequential limit, so the resulting h
is strictly positive and uniform along the late subsequence. This is
sufficient for the compactness contradiction.

Restart at a fixed interior time in a common phase box, using actual
full tagged support and zero-mass box boundaries. The raw surrogate's
velocity-killed law is exactly the original raw prefix law there.
Choose forward clock planes with positive minimum elapsed clock length
and arrival before the physical buffer ends. The existing VCF estimate
therefore applies without multiplying its Fourier integrand by an
uncontrolled spatial-exit event. Spatial confinement is deterministic
under velocity survival.

For divergent c, the bounded velocity ball and the same displacement
bound give a fixed physical interval. The normalized clock
`z=t+X1/c_n` differs from physical time by a quantity tending uniformly
to zero on the retained compact set. Buffered observation times keep
all raw arrivals in the cylinder. The uniform ASC6/VCF argument thus
applies unchanged. The zero-spatial-covector case uses XIH/NDF directly
on such a short interval.

## 4. The specific limit and the support contradiction are paid

For finite c, ASC3's generic radius removes survival-boundary atoms;
the positive clock speed and the absence of jumps at almost every
arrival plane give convergence to the specific killed Q arrival law.
For divergent c, the corresponding generic radius and deterministic
arrival comparison give the specific confined fixed-time Q marginal.
No arbitrary subsequential density or alternate continuation is used.

LSP's spatial tag transfers under the same positive bounded clock-speed
change of variables in the finite case, and holds directly at almost
every deterministic physical time in the divergent case. The two
tagged retained limits are therefore mutually singular. Actual stable
tube paths remain in the chosen velocity ball; deterministic confinement
keeps them in the island. ASC's nondegenerate arrival map, or its
fixed-time velocity-to-position map, supplies one common open support
for both tags. Their continuous densities cannot be mutually singular
while each has full support there. This is exactly the required
contradiction, with all new localization restrictions accounted for.

## 5. Bounded-degree polynomial spacetime interfaces

The same audited interface proves the following corollary when appended
to HPP: replace the at most N hyperplanes by zero sets of nonzero real
polynomials in `(t,x)` of total degree at most D, with N,D fixed. On
each connected component of their complement retain the same arbitrary
ASC kernel representation.

The kinetic spacetime changes are invertible affine, so nonzeroness
and the degree bound persist. Normalize every transformed polynomial's
finite coefficient vector to norm one, padding missing cuts by the
constant polynomial one. Pass to a coefficientwise-convergent subsequence.
Each limiting polynomial is nonzero and convergence is uniform on
compact sets. The product of the finitely many limits is a nonzero
polynomial, so it cannot vanish on an open cylinder. Choose a point
where every limit is nonzero and a compact ball on which each has a
strict positive absolute lower bound. Uniform convergence supplies the
same cut-free ball for every sufficiently late arrangement.

A connected ball missing all zero sets lies in one connected component
of their complement; no bound on the total number of components is
needed. Nonzero polynomial zero sets are Lebesgue-null (for example by
induction and Fubini on the last variable), so the raw representative
and TBI argument above also applies. This establishes structural
constants depending on `d,s,lambda,Lambda,N,D`, with no coefficient,
curvature, separation, or angle bounds. It gives no estimate uniform
in unbounded algebraic complexity.

The argument in this audit concerns spacetime interfaces. A proposed
extension to interfaces depending on velocity needs an explicitly
modified localization lemma, because its velocity island may not
contain the special velocity `(1-c)e1`. It must not be read silently
into HPP's statement.
