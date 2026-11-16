# Independent audit of linear contrast order for terminal concentration

Date: 2026-11-16 UTC. Reviewer: /root/challenge_geometry.

CANDIDATE_VERSION:
LCS26 v1,
notes/root_linear_contrast_order_is_sharp_for_terminal_concentration.md,
Git blob 653144846753962f653b8d7a6182d669864de19a.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate-worker written mathematical reconstruction. The parent author
supplied the frozen candidate and a short description of the proposed
angular-log mechanism. This was not a blinded or fresh-context review.
The reviewer read the full LCS candidate, full RPF and LPF candidates,
the full FMP statement/construction/characteristic proof and its existing
audit, and TPD's complete linear-contrast barrier and kinetic projection
sections. No numerical sign test or formal proof assistant was used.

SCOPE_CHECKED_AND_NOT_CHECKED:
The checked conclusion is optimal ORDER, as the ellipticity ratio tends
to zero, of the best uniform terminal small-ball exponent for the stated
actual general-timewise Fourier-measure class. It uses one fixed smooth
compact spatial source and one fixed smooth Student receiver, and a fixed
ellipticity interval for every family at a chosen ratio. It does not
supply a failure of every exponent at one fixed ratio, a classical
solution counterexample, or native near-bit fidelity. The existing FMP
probability theorem is used at its audited scope; this audit does not
reopen its primary general tightness/restart theorems from the external
book, nor the unrelated fixed-envelope Fourier-column corollary.

VERDICT: NO_GAP_FOUND.

ISSUES:
No material mathematical issue found. The notation J_c in LCS11 is
read as RPF's componentwise odd nearest-integer rounding of
c w/|w|^2, as specified by the explicit RPF dependency. No change to
the candidate is required for that inherited notation.

## 1. Differentiation in the Mellin exponent is legitimate

Write H_c(w)=|e+c w/|w|^2|. For fixed c>0, near w=0 one has
H_c(w) comparable to c/|w|. The stable radial factor after using
1-cos(w_1)<=C|w|^2 is therefore
r^(1-sigma+b), with at most a squared logarithm for two derivatives
in b. It is locally integrable uniformly when b stays in a compact
subset of (sigma-2,2).

The only finite zero is w=-ce. Inversion has a nonsingular derivative
there, so H_c(w) is comparable to |w+ce|/c. Its power times either
of the first two logarithmic factors is locally integrable for b<2.
At infinity H_c is bounded away from zero and close to one; the
stable tail is finite. These three regions give one dominating
integrable function for two b derivatives on a neighborhood of zero.

Consequently R_b(c) is C^2 there, R_0(c)=1 by the normalized stable
symbol, and A(c) is exactly the negative logarithmic integral in
LCS3. The fixed-c Taylor remainder is O(b^2).

## 2. Most fragile step: paired small-c limit and its sign

After w=cz,
\[
 c^{\sigma-2}A(c)
 =-c_\sigma\int
   \frac{1-\cos(cz_1)}{c^2}
        \log|e+z/|z|^2|\,|z|^{-2-\sigma}\,dz .
\]
The cosine factor is even in z. Pairing z and -z replaces the log
by half its sum. At infinity that sum is O(|z|^-2): in complex
notation the product inside the sum is
\(1-e^{2i\theta}/r^2\).
Multiplication by the dominating \(z_1^2/2\) therefore leaves an
integrable stable radial tail r^(-1-sigma).

At zero the paired log is O(1+|log r|), so its majorant has radial
order r^(1-sigma)(1+|log r|), integrable for sigma<2.
The singularities at z=±e are logarithmic and locally integrable.
This checks dominated convergence for the paired integral and
explains precisely why the unpaired limiting expression is given
that symmetric interpretation.

The resulting coefficient is
\[
 -\frac{c_\sigma}{2}
     \int_0^\infty r^{1-\sigma}B(1/r)\,dr.
\]
For a<1,
\[
 \log|1+ae^{i\theta}|
   =\sum_{n\geq1}(-1)^{n+1}a^n\cos(n\theta)/n.
\]
Only n=2 survives against cos^2(theta), and
\(\int\cos^2\theta\cos2\theta\,d\theta=\pi/2\).
Thus B(a)=-pi a^2/4. For a>1, factor out a to get
B(a)=pi log a-pi/(4a^2). At a=1, the logarithmic singularity
has a uniform integrable bound obtained from
|1+ae^{i theta}|>=c|theta-pi| for a near one; the limit is valid.

Splitting the radial integral at one gives
\[
 \frac12\int_0^\infty r^{1-\sigma}B(1/r)dr
  =\frac{\pi}{2(2-\sigma)^2}
       -\frac{\pi}{8(4-\sigma)}
       -\frac{\pi}{8\sigma}.
\]
Putting these fractions over a common denominator yields
\[
 -\frac{\pi(\sigma^2-4\sigma+2)}
          {\sigma(4-\sigma)(2-\sigma)^2}.
\]
At sigma=1/4 the ratio without -pi is
\[
 (17/16)/(735/256)=272/735.
\]
The extra negative sign in A(c) therefore gives exactly
\[
 A(c)=\frac{272\pi c_\sigma}{735}c^{7/4}+o(c^{7/4})>0.
\]
The paired-limit factor one half and the angular normalization are
both retained. No numerical asymptotic is used for this sign.

## 3. One fixed c parametrizes every sufficiently small ratio

After choosing one sufficiently small c, A(c)>0 is fixed.
The map
\[
 \rho_b=\frac{R_b(c)-1}{R_b(c)+1}
\]
is C^1 near zero, with derivative A(c)/2>0 there. Continuity of
that derivative gives strict monotonicity on a small positive
interval and a local inverse onto every rho in (0,rho_0).
In particular b<=C rho_b with a fixed C after shrinking the interval.

The choice b_-=b/2 and b_+=2b<sigma is legitimate for all sufficiently
small b. Log-convexity of R gives
R_(b/2)<=R_b^(1/2)<R_b and R_(2b)>=R_b^2>R_b.
Thus the same epsilon_b=1/R_b has the two required strict comparison
signs. This does not assume monotonicity of R at arbitrary b or reuse
an epsilon chosen for another exponent.

For each rho, b and epsilon_b are fixed BEFORE the row index N
varies. Their lower endpoint remains positive, and the same interval
[1-epsilon_b,1+epsilon_b] contains every q_N. Constants in the
comparison chain may depend on b; that is permitted by the assertion.

## 4. RPF/FMP supply the exact actual endpoint columns

I checked the RPF frequency-chain construction at the exponents used
here. Its proofs need only two fixed positive powers below d with
the displayed strict Mellin signs; b_+<sigma is more than sufficient.

Odd nearest-integer rounding makes the cosine physical row even.
The mark-by-mark Fourier representation is a symmetric two-atom
subprobability measure, with multiplier -1. The full stable tail,
including marks with rounded label zero, is retained. Thus it lies
in FMP's actual full-activity general-timewise class.

The frequency chain has stable holding rate |n|^sigma and killing
probability 1-epsilon_b at each nonzero-state transition. Even with
unbounded holding rates, the number of transitions before absorption
or killing has a geometric tail. Zero is correctly absorbing.
The actual Fourier coefficients therefore equal its positive hitting
probabilities.

For the rounded Mellin asymptotic, the O(1/N) rounding error is
uniform in direction. Near either cancellation point, the inversion
coordinate gives the bounds C|u|^-b outside a C/N core and C N^b
inside it. The integral on radius delta is at most C delta^(d-b),
including N delta<1. The zero and infinite mark regions have the
stated integrable bounds. Hence the asymptotic is uniform over
directions and supplies both discrete power barriers.

The upper and lower barrier comparison directions are correct
because the row norms of T_0 and T_1 are at most epsilon_b<1.
The finite frequency ball uses F<=1 and strictly positive G.
The deterministic-time extraction
G<=Phi_T+e^-T F then gives T_N=O_b(log N).
The integer M_N is between one and C_b(log(eN))^4.

For Y_t=M_N[X_t+(1-t)V_t], transport cancels exactly and its physical
jump becomes M_N(1-t)w. The projected row is the same periodic row,
with operational clock M_N^sigma int_0^t(1-s)^sigma ds.
FMP's actual-law construction and uniqueness justify this
identification; it is not merely a formal characteristic solution.
At t=1 the clock exceeds T_N, producing the lower columns in LCS12.

The FMP original kernel is pointwise continuous in phase for each
time and mark, despite its unbounded Fourier labels. Its stated
compactness, all-initial-law uniqueness and exact output-frequency
Duhamel equation have precisely the hypotheses needed here.
No fixed outgoing-label restriction is silently imposed.

## 5. The fixed smooth source and real-frequency positivity are essential

The autocorrelation f_X=phi*phi_tilde is nonnegative, smooth,
compactly supported, and has integral one. Its transform is
|phihat|^2>=0 at every real frequency. Since the uniform-box factor
has zero transform at every nonzero integer vector, f_X periodizes
to Haar after every positive integer dilation.

Consequently M_N(X_0+V_0) modulo 2pi is Haar even conditional on
the initial velocity. The fixed independent Student receiver has
the declared p moment and nonnegative real transform, by its
positive Gaussian mixture. Neither initial marginal depends on
rho or N.

With multiplier -1, FMP's exact equation is Phi=G+epsilon_b K Phi,
where K is positive on the FULL real frequency-time space.
The free term is nonnegative for this source. Its convergent
Neumann series therefore proves all-real-frequency positivity,
not merely positivity at integer lattice frequencies.

The actual even-row upper bound is at most two, uniformly in b,N.
The stable maximal estimate and the fixed source moments yield a
uniform p moment of X_1. Thus the characteristic function is
uniformly p-Hölder in its real frequency argument. The balls of
radius a'_b N^(-b_+/p) retain half the lattice lower bound and are
disjoint for all large N. The constant a'_b may depend on b,
which is fixed for this family.

## 6. Gaussian probe, logarithmic losses, and exact exponent

The Gaussian inversion identity in LCS15 holds against an arbitrary
probability law by Fubini, with no endpoint density assumption.
Its integrand is nonnegative everywhere by the previous section.

There are cN^d selected lattice centers. Each frequency ball has
volume comparable to N^(-d b_+/p), its characteristic value is at
least c_b N^(-b_+), and the Gaussian factor is uniformly positive
there when r_N=(M_N N)^(-1). Multiplication by r_N^d therefore gives
\[
 B_N=c_b M_N^{-d}N^{-b_+(1+d/p)}.
\]
For d=2, p=1/8 and b_+=2b the exponent is exactly
\(2b(1+16)=34b\).

Outside radius R_N=r_N sqrt(2log(2/B_N)), the Gaussian is at most
B_N/2. Hence its expectation at least B_N forces actual mass at least
B_N/2 inside that ball. The upper polylogarithmic bound on M_N gives
L_N<=C_b sqrt(log(eN)) and R_N→0.

For gamma>34b,
\[
 \frac{B_N/2}{R_N^\gamma}
   =c_b N^{\gamma-34b}M_N^{\gamma-d}L_N^{-\gamma}\longrightarrow\infty.
\]
If gamma-d is negative, its cost is at worst a fixed power of log N;
if positive, M_N>=1 is already favorable. Thus no finite constant
C_rho uniform over this row family can save the proposed larger
exponent.

Finally 34b<=C_0 rho_b with C_0 fixed on the small b interval.
This establishes precisely the asserted O(rho) upper obstruction.
TPD's independently recorded actual-law barrier gives the matching
c(d,sigma)rho achievable order, including kinetic spatial endpoints.
This audit reconstructs TPD's linear-contrast barrier interface;
its sharper near-constant statement is unnecessary here.

## Exact sources read

- LCS26 v1: 653144846753962f653b8d7a6182d669864de19a.
- RPF26 v1:
  notes/fourier_rounded_mellin_modes_and_smooth_product_column_obstruction.md,
  dcc6037fe0d6a71ba4f88943ce7ebf8d87286e87; full source and
  root audit 54f58a03b546fed152e222804ae126569c18d1b0 read.
- LPF26 v1:
  notes/root_local_positive_fourier_product_column_obstruction.md,
  89f1761beb8b6e91c92177338718cc3c76fe5108; source, real-frequency
  positivity and moment arguments independently reconstructed here.
  Its distinct local-L2 conclusion is not needed for LCS.
- FMP v1:
  research/2026-11-16-continuation/notes/fourier_measure_full_activity_martingale_problem.md,
  f61c863c3375a4b1fafcf8c65dceda872340ddc6; full source and
  root audit 0b02deaf61f031ad5797c7af79dff6864a9435e5 read.
- TPD26 v1:
  notes/root_explicit_actual_terminal_power_and_near_constant_dimension.md,
  6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630, Sections 1--4 read
  and its linear barrier/kinetic projection use checked.

No assertion about the original classical Hölder target is added.
The distinction between a contrast-dependent exponent ceiling and
a fixed-tuple all-exponent refutation remains essential.
