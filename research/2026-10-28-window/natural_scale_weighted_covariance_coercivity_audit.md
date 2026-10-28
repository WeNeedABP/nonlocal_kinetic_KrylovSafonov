# Independent audit of natural-scale observed covariance coercivity

Date: 2026-10-28. Auditor: `/root/reset_trace`.
Source: `natural_scale_weighted_covariance_coercivity.md`, NVC1--7,
Git blob `b64896b6faf6a2e5044ddf9d4c87f6c232829aae`.
Conclusion: **NO_GAP_FOUND** for the stated actual-law lower covariance and
weighted-current bounds. The averaged-coercivity communication implication is refuted by SOC, as
now explicitly recorded in NVC7; conditional stable production remains separate.

## 1. Exact scale and moment payment

The assumptions are one spatial dimension, 1<sigma<2, a fixed upper jump cutoff
R, and 1<p<sigma. The physical window is delta=epsilon^sigma and spatial
observation scale r=delta epsilon. At its left endpoint s, the velocity
increment martingale starts at zero even when V_s has no moment. Stable
truncation and conditional Doob give P(Z>a|F_s)<=min(1,Cdelta a^(-sigma));
integrating the tail gives E Z^p<=Cepsilon^p. For each q>=2 the bounded jump
cutoff gives E Z^q<=C_(q,R)delta when delta<=1.

The latter estimate can also be checked without a specialized jump-moment
inequality. Conditional exponential tests for the increment martingale give
E[cosh(a(V_t-V_s))-1|F_s]<=exp(C_(a,R)delta)-1. Every |z|^q, q>=2, is bounded
by a q-dependent multiple of cosh(az)-1. Conditional Doob then gives the
claimed maximal q-moment. Localization and the nonnegative exponential
supermartingale estimate justify these tests.

I reconstructed both translation ratios in NVC3. Since |D|<=delta Z, the
conditional expectation of their product is bounded by

    C[1+E Z^(2m)+epsilon^(-p)E Z^p
                          +epsilon^(-p)E Z^(p+2m)] <= C.

The final term is O(epsilon^(sigma-p)); this is where p<sigma is used. Thus
the ACTUAL denominator is bounded above by C times the expected ballistic
parent weight. Neither independence of residual motion nor a derivative with
respect to a selected mark has been assumed.

## 2. Selected-channel lower bound, including the posterior weights

The fixed channel at marks 2epsilon<|w|<3epsilon is inside the retained jump
range. Its expected count on delta is a positive constant. After marking it,
suppress only its complementary jumps above zeta epsilon. The suppression
likelihood has conditional mean one and is bounded by exp(Czeta^(-sigma)),
independently of epsilon. The removed compensator is even, so no truncation
drift is introduced. Selected and suppressed jumps are disjoint; the selected
channel retains its deterministic compensator under this change of law.

OJS therefore applies to the small residual martingale under the changed law.
Even after the entire selected skeleton is revealed, its bracket is at most
Cdelta(zeta epsilon)^(2-sigma)=Czeta^(2-sigma)epsilon^2. Choose zeta once to
make the conditional maximal-noise failure probability at threshold epsilon/4
at most one half. This conditional estimate can be multiplied by the positive
probability of exactly one prescribed-sign selected jump in the first half
of the window. The sign is chosen from F_s using V_s-b; b is any fixed real.
No unconditional rare-event/noise subtraction occurs.

On the resulting event, |V_t-b|>=|V_s-b|+7epsilon/4 and all velocity and position
errors from the ballistic parent are bounded by 13epsilon/4 and 13r/4. The
algebraic velocity weight and polynomial spatial kernel are then bounded
below by constant multiples of their parent values. Transferring a nonnegative
quantity back through the bounded likelihood gives exactly NVC4.5. Its constant
is uniform in b,y and the known initial state.

Finally b=b_r(t,y) is a deterministic posterior mean for the fixed observation
point, so it is an admissible choice in that inequality. Dropping the parent
square and comparing the mass using NVC3.3 gives

    rho_r C_r >=c epsilon^2 Q_r >=c' epsilon^2 rho_r.

This checks the delicate denominator/Gram issue: the same parent weight appears
in the lower quadratic and upper mass inequalities. No change of velocity
weight between numerator and denominator is hidden.

## 3. Full normalized matrix on compact observation regions

Bounded initial phase data and bounded jumps imply uniform exponential moments
of V_t on finite horizons. Uniform phase compact containment gives a fixed
positive-probability box; on that box the observation mass is bounded below
by c r^(p-1) for y in a fixed compact set. The tail numerator for the observed
second velocity moment is at most C r^(-1) exp(-cL). Taking L to be a sufficiently
large multiple of 1+log(1/r) proves the stated O(log^2(1/r)) posterior second
moment bound. This uses only exponential velocity tails and the algebraic
observation kernel; no finite spatial third moment is involved.

The normalized block matrix has determinant C_r and trace one plus that
posterior second moment. Its smallest eigenvalue is at least determinant
 divided by trace. This yields the full lower bound

    c r^[2/(1+sigma)]/[1+log(1/r)]^2.

The exponent is strictly below one precisely in the asserted order range.
No extension to sigma<=1 or spatial dimension d>=2 follows from this proof.

## 4. The relative weighted-current sources

The source calculation is exact. With W=(1+v^2)^(-m),

    W''/W=-2m/(1+v^2)+4m(m+1)v^2/(1+v^2)^2,
    (vW)''/W=-6mv/(1+v^2)+4m(m+1)v^3/(1+v^2)^2.

Both ratios are bounded. On |w|<=R, W(v+theta w)/W(v) is uniformly bounded.
The centered second difference and integral of w^2 times the stable kernel
therefore give |L_KW|+|L_K(vW)|<=C_R W. The spatial fluxes vW and v^2W are
bounded for m>=1, so the two conservative moment equations are legitimate
bounded-test identities after localization, without an additional velocity
moment assumption.

The source vector is consequently bounded relative to the WEIGHTED projected
mass. If the initial label is exactly chi(t,x) on occupation, conditioning
shows that the unsmoothed tagged sources are restrictions of one common bounded
source vector G on their respective carriers. Spatial convolution preserves
the relative source bound. It does not make the two convolved block matrices
have one common coefficient, and NVC explicitly does not claim that.

## 5. Applicability and unresolved conclusion

Conditioning first on a bounded initial phase event with both label masses
positive preserves the martingale characteristics. Suppressing jumps above
R by the finite bounded likelihood preserves that initial law and every exact
label identity, while leaving the required lower bound for retained marks.
Thus the candidate applies to the stipulated one-dimensional superunit-order
LSP failure law after these authorized auxiliary changes.

The power coercivity is a substantive actual-process result. It still decays
with r, and no scale-independent ellipticity or tagged overlap follows from
NVC alone. SOC now refutes communication from this averaged current coercivity alone.
A closing argument must retain the stronger conditional production or other
actual stable dynamics; the updated NVC7 states this limitation correctly.
