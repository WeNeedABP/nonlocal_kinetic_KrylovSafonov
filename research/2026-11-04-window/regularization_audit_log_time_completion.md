# Independent reconstruction of log-time completion and repeated grid coupling

Date: 2026-11-04. Reviewer: `/root/kinetic_regularization`.
CANDIDATE_VERSION: `root_log_time_completion_coupling.md`, Git blob
`dddfdbce6a74941797bc3a91ced9b9736ed1ddc9`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent mathematical reconstruction
from the frozen source, SOC1--4 and the displayed definitions; no formal
verification.
SCOPE_CHECKED_AND_NOT_CHECKED: LCC1--6, especially the actual-law Poisson
extension and the preservation of grid supermartingales. The inherited
ancient-horizon source theorem is used only with its stated scope; no new
fixed-terminal trace theorem or target Hölder conclusion is certified.
VERDICT: NO_GAP_FOUND in the stated auxiliary coupling and decoder gate.

## 1. Scaling and completion reconstructed

Write b=1/sigma and a=1+1/sigma. The map t=e^q-1 has dt=e^q dq.
A physical velocity mark w_phys=e^(bq)w transforms its stable intensity by

    e^q |e^(bq)w|^(-d-sigma) e^(dbq)dw dq
        =|w|^(-d-sigma)dw dq.

Thus the growing physical cutoff r(1+t)^b becomes the fixed normalized
cutoff r. The completed multiplier is Lambda below r and the old multiplier
above it. No source row or old trajectory is replaced.

The normalized free equations are eta'=-b eta and xi'=eta-a xi.
Solving this triangular system gives the two noise kernels

    exp(-b u),       exp(-b u)-exp(-a u).

The second expression has no omitted denominator because a-b=1.
Both have finite squared integrals on [0,infinity), and the jump bound is r.
Consequently every fixed-time component of the completion error has bracket
at most C r^(2-sigma). The compensated-jump exponential estimate produces
a Bernstein tail with variance scale r^(2-sigma) and jump scale r. Applying
it separately at each integer grid point is legitimate; the error itself
need not be a martingale in its terminal-time argument.

For a maximum of at most C_d(N+1) scalar components, integrate the union
tail at threshold

    C[r^(1-sigma/2) sqrt(log(N+2))+r log(N+2)].

This proves LCC2. In particular the error tends to zero for any fixed
polynomial number of trials at each fixed sigma<2. There is no hidden
conditional-mean cancellation at a selected stopping grid.

## 2. The most fragile step: literal drivers on the retained law

On each finite mark annulus the original jump counting measure has
predictable intensity k_t(w)nu(dw)dt. Enlarge causally with independent
auxiliary uniforms at its atoms and independent Poisson driving measures.

* For |w|>r, assign an old atom to the baseline with probability lambda/k_t(w).
  The complementary accepted channel then has intensity (k_t-lambda)nu.
* Add rejected coarse potential atoms with intensity (Lambda-k_t)nu.
  Accepted plus rejected potential atoms have deterministic intensity
  (Lambda-lambda)nu.
* For |w|<=r, old plus independently added completion atoms have deterministic
  intensity Lambda nu.

Distinct channels have no simultaneous atoms. Their vector marked counting
measure therefore has a deterministic compensator, including the channel
coordinate. The exponential-compensator identity for deterministic
nonnegative test functions gives the joint conditional Laplace functional
of independent Poisson random measures. It also gives increments independent
of the entire retained causal past. Passing through finite annuli constructs
the infinite-activity small channel; all compensations are paired and even.

It would be false to declare these drivers independent of the entire FUTURE
old path: accepted labels read the old feedback. The source does not make
that declaration. The needed property is independence of future baseline and
potential increments conditional on the current full past. On a future
interval containing no potential atom, there is no remaining feedback
increment at all. The completed phase on that interval is consequently the
literal additive OU baseline from its actual incoming phase. This verifies
the quiet-interval mechanism without replacing the old law by a marginal
mimic.

As usual for segment disintegration, retain a standard Borel path
representation. The canonical old phase, completion, and any countable
family of grid readouts to be used can all be included. An arbitrary
nonstandard ambient sigma-field need not itself be a coordinate of the
coupling. A conditional minorization valid given the larger old history
remains valid after projecting to these retained coordinates.

## 3. The one-step mass and its geometry

For an incoming compact K, the normalized upper-stable moment estimate
places the completed phase just before the last h portion of the unit step
inside a larger fixed K' with probability at least 3/4. Choose
h=c/(1+M_r), with c small enough for this K' and the remainder margins.
The probability of no potential atom during h is exp(-M_r h), uniformly
positive.

A selected annular jump of remaining age u contributes

    (B(u)w,C(u)w),  B(u)=exp(-b u)-exp(-a u), C(u)=exp(-b u).

For separated ages of size h, the determinant of the two-mark map is

    [C(u1)C(u2)|exp(-u2)-exp(-u1)|]^d,

which is comparable to h^d. The selected mark densities are bounded below
by c h^(d+sigma), and their two time-band lengths have product c h^2.
A target rectangle of fixed spatial volume and velocity volume c h^(-d)
therefore receives mass

    c h^(2d+2sigma) h^2 h^(-d) h^(-d)
       =c h^(2+2sigma).

The remainder event can be chosen with probability at least 1/2 by the
upper-stable maximal inequality. The inverse marks remain in the fixed
wide annulus after all incoming and remainder errors are included, as in
SOC4; the O(h) OU perturbation changes only structural margins.

This gives the claimed common submeasure for every incoming history,
including different tagwise rows. Its support is NOT a fixed compact:
the common velocity rectangle has size and center of order h^(-1).
The theorem does not assert otherwise. A later stopped trace argument
must keep that fact in mind.

## 4. Whole segments, the grid filtration, and repeated trials

For each current retained history let P_i be the actual conditional law of
the entire next old-plus-completion segment. Its endpoint marginal dominates
the same eta_r when the incoming completed phase is in K. First couple
the endpoints by their common eta_r part; then disintegrate P_i over its
own endpoint and sample its own segment conditionally.

This preserves each conditional segment marginal given the JOINT grid
past, not merely its unconditional endpoint distribution. Hence any
retained old grid supermartingale remains a supermartingale in the joint
grid filtration. No claim about continuous-time martingales in the
two-path enlarged filtration is needed or established.

Let S_j be failure through step j. The conditional success probability is
eta on the both-compact event. The unconditional marginal moment bound
gives P(either phase outside K)<=epsilon at every grid point. Therefore

    P(S_(j+1))
      <=P(S_j)-eta P(S_j and both in K)
      <=(1-eta)P(S_j)+eta epsilon.

This correctly avoids assuming compactness conditional on survival.
Iteration gives (1-eta)^N+epsilon. Taking N=ceil(log(4)/eta),
epsilon=1/4, yields success probability at least 1/2.

On success the COMPLETED endpoints agree exactly. The two original
normalized endpoints differ by the two actual completion errors.
Their expected distance at the selected grid is bounded by the sum of
the two unconditional maxima from LCC2. This use of a maximum is what
makes the arbitrary stopping-grid selection harmless.

## 5. Decoder algebra and limits of the audit

For common deterministic L-Lipschitz readouts F_j taking values in [0,1],
on success the triangle inequality gives

    1 <= |F_tau(Z^0_tau)|+|1-F_tau(Z^1_tau)|
                      +L|Z^0_tau-Z^1_tau|.

Multiplication by the success indicator, expectation, and the maximal
completion bound prove LCC5. The formula assumes actual fidelity of these
readouts at this stopping grid. Deterministic-time fidelity alone would
not justify it.

The raw sharp field has only the exponent-alpha modulus after physical
dilation. At log-time j, the dilation contributes exp(alpha j/sigma).
A polynomially small completion gap in r supplies only a logarithm of
order log(1/r), whereas a polynomial trial count N has much larger size.
Thus the existing raw-modulus and full-horizon source costs do not close
the gate. This is a genuine remaining mathematical obligation, not a
technicality omitted by the coupling proof.

SOURCE_AND_HYPOTHESIS_CHECKS: actual predictable even stable rows; zero
symmetric-truncation drift; finite beta initial moment; retained original
paths; deterministic normalized core; full conditional segment laws;
same common grid; and a genuinely common deterministic decoder all used
as stated. No lower density for the unsmoothed original law, equality of
the tagwise feedback rows, or transfer of a generic stopping law from
one-time marginal equality was inserted.
