# Independent audit of the unselected logarithmic power-current obstruction

Date: 23 November 2026 UTC. Auditor: `/root/established_results`.
Identifier: **AUR37**.
Source reviewed in full: URC37,
`root_unselected_power_current_logarithmic_obstruction.md`, exact blob
`01bc46e766b3db1a7ba4e49e7868bb415ce4cf8c`.
Verdict: **NO_GAP_FOUND in the stated static arbitrary-row scope**.

## Checks reconstructed independently

1. With precision matrix `[[1,rho],[rho,1]]`, the sufficient scalar
   coordinate is `Y=y_x+rho y_v`. Its variance under the phase Gaussian
   is exactly one and its means at the three source atoms are `-1,0,1`.
   A physical velocity mark changes its mean by `rho w`. This verifies
   the same-prior posterior formula U3 without discarding a conditional
   phase coordinate or changing the Gaussian law.

2. The two outer masses total one half. Their common color posterior
   is bounded below by a positive constant, whereas the central color
   posterior is comparable to `exp(-|Y|)`. The identities in U5 are
   exact: multiply the inverse posterior by the appropriate mixture
   density; reflection symmetry separates the two outer contributions.
   In particular the source-weighted central sending colored value is
   `p u^c[1+O(p)]`, with the factor one half included.

3. The central true feature is in `[0,u]`, has the stated positive
   height curvature, and its kth power contains exactly
   `exp(-rho chi(w))`. This factor cancels the growth of the actual
   colored Euler backprojection. The receiving terms are uniformly
   `O(p exp(-p rho w))`; a frozen-height tail would not have this
   property and was not substituted. Smooth disjoint spatial bumps
   extend the three sheet profiles to complementary smooth cap fields.

4. The paired passive-base coefficient after the actual source masses
   and rows is `-(b+1)u^c(1-exp(-p rho w))+O(p)`. The central tangent
   and its literal positive curvature allowance give
   `2c(1+delta)u^c(1-exp(-p rho w/c))+O(p)`. Thus U13 retains the
   full base, live colored receivers, material tangent, and full-J
   allowance with the correct factors. The errors are uniform for
   `w>=1`. Bounded logarithmic posterior derivatives and the smooth
   central cutoff give `O(p w^2)` on `0<=w<=1`.

5. With `nu(dw)=dw/(pi |w|^2)`, the paired integral has exactly
   `dw/(pi w^2)` on positive marks. Direct integration by parts gives
   U14. Hence the full-mark leading coefficient is
   `-rho u^c(b-1-2delta)/pi`, multiplying `p log(1/p)`, and every
   omitted part is `O(p)`. Gaussian dominated convergence gives
   `N -> 2u^c`. The proposed uniform arbitrary-row Cp lower clock
   therefore fails whenever `b>1+2delta`.

## Scope and non-conclusions

This is a rigorous static diagnostic with a declared row. It is not
an actual source-feasible selected history, a native field obstruction,
or a counterexample to the PDE target. In particular, adverse outer
marks have zero height curvature and negative full raw value, so the
SPS37 actual optimizer cannot select their positive excess. No copy
term is asserted to have been paid. A weaker `p log(1/p)` clock may
still close after the order-one observer scaling; this audit verifies
only the exact failure of the stronger arbitrary-row Cp assertion.

The auditor authored PHR37 and SPS37, which are disclosed dependencies.
The three-atom asymptotic construction and its full stable integration
were independently reconstructed here from URC37.
