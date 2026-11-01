# Independent audit of actual pair traces and their time concentration

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.
Sources:

- `carrier_packing_actual_pair_crossing_trace.md` (PCT), current blob
  `7dcc486c1e70c58f82f36a3bdf2daae3c52e6c39`, including new PCT4a.
- `direct_pair_crossing_time_frostman.md` (PTF), blob
  `1e3b5282850cf65851d96ae2fa94847ead2c6984`.

Verdict: **PASS.** PCT proves a finite actual-law trace for p>2, with
the stated improvement p>1+sigma when sigma<1. PTF proves its displayed
uniform time-Frostman estimate with theta=min(beta,p-2) for p>2 and
0<beta<1. Its corrected use of endpoint-censored holding intervals is
essential and valid. No arbitrary-source domination is inferred from
those two estimates alone.

The inherited PTC theorem was read in full earlier in this audit
sequence. Its spatial concentration estimate is treated here as a
separate supplied theorem; the selected-jump input underlying PTC is
not independently reproved in this report.

## 1. The bounded transform and global crossing count

A smooth bounded strictly increasing psi_B equal to the identity on
[-B,B] exists, with bounded first and second derivatives. Symmetrizing
the small physical marks bounds its generator by its second derivative
times integral_(|w|<=1)|w|^2 nu(dw); large marks are controlled by
boundedness. The transformed squared jump increments have a uniformly
bounded compensator rate by the analogous Lipschitz/supremum split.

Thus the transformed pair Y=psi_B(V)-psi_B(V') has a bounded drift
rate and a square-integrable martingale part whose predictable bracket
rate is bounded. Independence lets both martingales remain martingales
in the product filtration; their summed bracket has the same kind of
bound. No moment of the original unbounded velocities is used.

The usual predictable holding indicator on (purchase,sale] excludes
the purchase jump and includes the sale jump. Every completed crossing
from Y<=0 to Y>=c earns at least c. The sole unfinished trade loses
at most a fixed bound on Y. The bounded drift variation and mean-zero
martingale gain therefore give the global estimate C/c. Overshoots
do not invalidate it.

On each sample path, D=X-X' is Lipschitz because cadlag velocity paths
are bounded on a compact time interval. Between two positive transverse
crossings of the same spatial level, D must decrease somewhere; the
integral of W on a suitable intervening interval is negative. Thus W,
and hence its sign-preserving transform Y, is negative at an intervening
time. Each additional positive crossing with W>c consequently requires
an upcrossing of Y to c. This proves PCT4 for every finite ordered
crossing collection and then its supremum.

The one-dimensional area formula contributes W^(p-1) on a positive
level fiber, because the original time integrand contains W^p and
the area Jacobian is W. The dyadic speed decomposition is therefore
correct. The sum of its repeated-crossing bounds is sum c_n^(p-2),
which converges exactly in the stated p>2 range. Exceptional times
where the ordinary derivative of D does not exist do not contribute
to that area formula. Nothing in this step compensates a future
crossing event.

## 2. The local quadratic upcrossing estimate

For a deterministic interval I of length h, stop the successive
holding intervals at its right endpoint and after any fixed number
of cycles. Include the last unfinished interval. For a completed
crossing, c^2 is at most twice the squared martingale increment plus
twice the squared drift increment. The sum over completed intervals
is bounded by the nonnegative sum over all censored intervals.

Isometry is applied to this latter family of genuine stopping-time
increments. Their holding intervals are disjoint, so their expected
total squared martingale increment is at most C h. Their drift square
sum is at most the square of total drift variation, hence C h^2.
Pass to the limit in the number of completed crossings to get

    E U_c(Y;I)<=C(h+h^2)/c^2.

Applying isometry only after multiplication by the future event that
an interval completes would have been unjustified. The audited PTF
text explicitly avoids this issue. Combining this estimate for h<=1
with the global C/c bound gives the stated minimum.

## 3. The first-crossing localization is valid for arbitrary initial laws

On the event that neither velocity moves by more than B from its value
at the left endpoint a, the existence of a crossing with both velocities
bounded by B forces their initial values to be bounded by 2B and their
values throughout the interval by 3B. Hence D can move by at most 6Bh.
Such a crossing of level y requires |D_a-y|<=6Bh.

The complement has probability at most C_B h by the actual stable
maximal bound, which is uniform in the starting velocity. Independence
of the two copies and conditioning on X'_a reduce the concentration
function of D_a to the one-copy PTC concentration function of X_a.
The positive time buffer makes its constant uniform. This proves the
first-crossing estimate C(h^beta+h), uniformly in the spatial level.

The crossing event is only used in a probability inclusion. It is
neither asserted to be predictable nor used in a compensator identity.

## 4. The dyadic sum and weak-limit passage

For c_n=B2^(-n), the repeated-crossing sum is bounded by

    C sum_n min(c_n^(p-2),h c_n^(p-3)).

Splitting at c_n comparable to h gives h^(p-2) when 2<p<3,
h log(e/h) when p=3, and h when p>3. The first crossing contributes
C(h^beta+h). Since the chosen beta is strictly below one, even the
p=3 logarithm is bounded by C_beta h^beta. The exact exponent
theta=min(beta,p-2) in PTF1 therefore holds; it need not be reduced
by an arbitrary epsilon.

All estimates are independent of the spatial level and delta.
Integrating the area-formula density over its interval of levels
therefore gives the asserted uniform interval bound. Large h is
covered by PCT's total-mass estimate.

For weak limits, Portmanteau gives the needed upper estimate first
on open time intervals. Closed intervals are then enlarged slightly.
A slightly wider positive-time buffer handles the lower endpoint,
and relative open neighborhoods handle the terminal endpoint. The
uniform interval estimate excludes endpoint atoms as well. It implies
annihilation of Hausdorff-theta-null sets and finite q-energy for q<theta
by the displayed cover and dyadic arguments. None of these conclusions
alone implies a time density.

## 5. Audit of the new sigma<1 improvement and a PTF addendum

The current PCT source additionally contains PCT4a. For sigma<1,
integrability of small |w| and zero symmetric drift make the actual
velocity pure-jump finite variation. Smooth Lipschitz composition
preserves the absence of a continuous variation part. For
sigma<q<=1, boundedness and Lipschitz continuity of psi_B give

    E sum_(t in I)|Delta Y_t|^q<=C|I|.

Choose disjoint rise intervals from an intervening Y<=0 to every
positive level crossing after the first. On each such interval,
the crossing speed u_i is bounded by total jump variation. Raising
to q<=1 bounds u_i^q by the sum of the q powers of its jumps. Disjointness
then pays all repeated crossings by the global jump-q sum on I.
Choosing q in (sigma,min(1,p-1)] is possible precisely in the claimed
p>1+sigma range and proves PCT8. This argument is pathwise before
expectation; its rise intervals need not be stopping intervals.

Combining that same repeated-crossing bound with PTF's first-crossing
estimate gives the following additional conclusion:

    if 0<sigma<1 and p>1+sigma, then
    delta^(-1) E integral_I 1_(z<D<z+delta)
       1_(|V|,|V'|<=B)(W_+)^p dt <=C |I|^beta.       (PTFA1)

The first term costs h^beta+h and all repeats cost h. This improves
both the permitted p range and, when applicable, the exponent from
min(beta,p-2) to beta. It is an addendum derived here from the current
PCT4a; the audited PTF statement itself remains the p>2 theorem above.

Weighted-source consequences under additional spatial-density hypotheses
are recorded separately in `direct_pair_crossing_source_domination.md`.
They use direct prelimit pair integrals and do not upgrade the general
PCT/PTF hypotheses to a source-density claim.

## 6. Independent audit of the later critical-power sharpening

The subsequent source `carrier_packing_pair_trace_critical_power.md`,
blob `cdbcd4881298f109696a9eb5c22033c47f103713`, was read in full.
Verdict: **PASS.** It improves the general range to p>=2 and the time
exponent to beta for all 0<sigma<2.

The product Y F_(z,delta)(D) uses the transform equal to the identity
on [-2B,2B]. The ramp is continuous finite variation, so there is no
quadratic-covariation term. Its dt derivative is the asserted spatial
tube indicator times W/delta; ramp corners are harmless by the
absolute-continuity chain rule. The martingale integrand is bounded
and predictable, and YW>=0 globally. Thus the conditional product
bound is valid even without original velocity moments.

At every bounded-patch right-moving visit, right continuity gives an
outgoing segment on which the velocities remain in the identity region
of the transform and W stays positive. Changing variable from time to
D shows that the normalized ramp integral over that segment tends to
the visit speed. Disjoint outgoing segments for any finite collection
give a pathwise lower bound; conditional Fatou then pays their entire
nonnegative speed sum. This includes visits at velocity jumps and
does not require an independent assertion that such visits are absent.

For a fixed positive speed threshold, the first closed-state visit is
a stopping time and is attained when finite, by right continuity and
closedness. Conditioning there pays all its subsequent visits, including
that first one. The earlier first-crossing probability proof applies
equally to a right-moving visit. Decreasing the threshold to zero is
monotone. Coarea then proves the quadratic tube estimate and its
higher-power versions. The stated sigma<1 lower-p extension continues
to follow from the separately checked jump-variation argument.

A level measurable at a restart is also allowed: freeze it after that
restart. The resulting ramp integrand is predictable on the stochastic
interval, and bounded simple-parameter approximation, followed by the
uniform bounded-integrand estimates, gives the same conditional product
identity. This verifies the random-level use in the updated
`direct_pair_crossing_conditional_restart.md`.
