# Independent audit of finite-clock block nonconcentration

Date: 2026-11-04. Auditor: /root/core_response.
Candidate: root_finite_clock_block_nonconcentration.md.
Audited frozen blob: 316f22e67ff9972e564def01900697857bfdecff.
Verdict: **NO_GAP_FOUND in the stated finite-activity scope.**

The initial candidate 1499851aa49f7d126256e2068609c8bb621eaf44 was
reconstructed first. The only requested change was to make the
same-time physical Gaussian source frame explicit. The revised
candidate makes that change, and its displayed covariance now has an
unambiguous source-law interpretation.

Inputs read in full: BMK and its supplied hypotheses, including the
positive-copy-age restriction, the arbitrary predictable-row scope,
and its initial-law formulation. The proof below does not import a
density theorem for the unobserved infinite-activity target.

## 1. Actual clocks and conditioning

A predictable total rate at most M_0 epsilon^(-2) admits the stated
conditional Poisson count domination on every deterministic source
block. Equivalently, its exponential counting supermartingale gives
the same bound. Evenness and bounded marks imply int w n_t(dw)=0,
so the assumed finite-activity martingale has literal constant
velocities between its actual jumps.

The lower-rate first-event estimate is also valid under arbitrary
retained histories. Stop at the first event in the specified
subchannel; the compensator equation for its survival indicator gives
the differential inequality with rate lambda_0 epsilon^(-2).
Other categories may jump without changing that inequality.
For the last quarter, conditioning at its own left endpoint and then
taking conditional expectation back to the block start proves the
claimed bound. No conditional independence of accepted marks is used.

The ordered-history domination FBN8--9 is justified by successive
conditional next-event kernels, each dominated by its deterministic
mark measure times ordinary time. Equivalently, iterate the
compensator bound for ordered factorial measures and discard the
final no-further-jump indicator. Survival factors are at most one.
This is an upper domination, not a representation of the accepted
process as an independent marked Poisson process.

## 2. Spatial endpoint Jacobian and its scale

On the good spatial event there are at least d jumps, and the disjoint
cone/mark sets allow distinct selected indices determined from the
mark sequence. For fixed marks and all other times, the derivative
of the endpoint position with respect to the d selected times has
columns -w_j. Its determinant is bounded below by c_0 epsilon^d.
It is a globally injective affine map on those selected variables;
restricting to the ordered simplex only decreases the pushforward
density.

The remaining time variables have volume at most tau^(n-d). The
deterministic mark product has total mass at most M_0^n. Thus the
power in FBN11 is exactly

    epsilon^(-2n) epsilon^(-d) tau^(n-d)
                    =epsilon^(-3d)L^(n-d).

There are only finitely many choices of selected indices when n<=M.
Summing over n and these choices changes only C_(L,M). The support
bound follows from sum_i |tau-s_i||w_i|<=MR epsilon tau.

A time-dependent moving atomic mark law would invalidate the
fixed-mark Jacobian integration; FBN2 explicitly excludes that
unjustified substitution.

## 3. Phase endpoint Jacobian and its scale

For the phase class, the two selected jump times are separated by at
least tau/2. At fixed times, varying the two selected d-dimensional
marks gives the block matrix

    [ (tau-s_i)I   (tau-s_j)I ]
    [       I             I  ].

Its absolute determinant is |s_j-s_i|^d, hence at least (tau/2)^d.
The remaining n-2 mark integrals contribute a factor
C^(n-2)epsilon^(d(n-2)). With the density bound in FBN4, the total
mark/time/Jacobian power is

    epsilon^(-n(d+2)) epsilon^(d(n-2)) tau^(n-d)
                      =L^(n-d)epsilon^(-4d).

The selected-time rule can be handled by a finite partition of the
ordered time simplex, and summing n<=M is harmless. The proof does
not assert a full phase density from one jump. Its two separated
continuous mark vectors supply the full rank.

## 4. The exact BMK observation and comparison

The revised candidate explicitly uses the SAME-TIME physical source
observation

    (X_s,V_s)+G,
    Cov G=2a_* int_0^h0 ((-r)I,I)((-r)I,I)^T dr.

It is the characteristic-coordinate BMK observation followed by the
determinant-one shear back to physical time s. Thus it has BMK's Lp
bound and the same controlled velocity second moment. It is not the
already outgoing physical frame centered at X_s+h_0 V_s.

Shearing this specified observation by tau produces center
(X_s+tau V_s,V_s) and covariance Q_tau in FBN17, with vector
((tau-r)I,I). Under the scalings x/epsilon^3 and v/epsilon, the
covariance is a fixed positive definite matrix for every fixed
L>=1 and C_0>0. Its position variance is exactly

    2a_*h_0[(tau-h_0/2)^2+h_0^2/12].

The positive h_0^3/12 term prevents degeneration even when
tau=h_0/2. A Gaussian lower bound on the fixed compact normalized
support rectangles therefore dominates both capped conditional
endpoint densities, with constants depending on L,M as stated.

Choose C_0 structurally large enough for the maximum mark R epsilon
and its fourth-moment bound. The source-time interval is covered by
BMK with a slightly enlarged finite horizon if necessary. All such
changes depend only on the fixed structural constants. The
candidate does not send its observation age below the BMK floor.

## 5. Spatial marginal interpolation

For the phase shear f_s(y-tau v,v), split the v integral at radius
R'. Holder on the inner ball and the second-moment estimate outside
give

    g<=C R'^(d(p-1)/p) A^(1/p)+R'^(-2) B.

Optimization yields precisely the two powers in FBN18. If
D=(d+2)p-d and q=D/[2+d(p-1)], then after raising to q the powers
of A and B sum to one. Holder in (s,y) uses only the integrated
phase Lp norm and velocity second moment. The shear has Jacobian
one, so these input norms are unchanged. In particular q>1 and
no spatial moment or initial spatial density has been assumed.

## 6. Actual occupation decomposition and quantifiers

For each target time t>=tau, its good event is taken from exactly
one deterministic source block (t-tau,t]. Conditional endpoint
domination then integrates against the actual source history. The
same observed source law from section 4 dominates the resulting
good endpoint measure. Time translation s=t-tau preserves its
integrated Lp or Lq norm.

The bad mass consists of the initial interval of length tau, the
missing-category or missing-quarter event, and the upper count tail.
The union bounds in FBN6--7 are therefore valid. Overlap between
different target blocks does not create a multiplicity factor:
occupation integrates each target time once.

For a tolerance choose L first to reduce the exponential missing
event term, then M to reduce the Poisson tail at that fixed L,
and then epsilon and |E|. Holder controls the good part. This
proves asymptotic uniform nonconcentration for any sequence
epsilon_j->0 and |E_j|->0. It does not prove a fixed-epsilon
density for the entire occupation, since the residual no-jump
mass may remain singular.

## 7. Scope relevant to the exact target

The affine endpoint formulas are exact because there are finitely
many actual jumps in each block. Infinite smaller stable jumps
between selected coarse events destroy that formula unless an
additional argument controls their actual response. A small path
displacement does not preserve domination on arbitrary Borel sets.
The candidate states this limitation explicitly.

FBN is consequently a valid all-dimensional finite-clock theorem.
It distinguishes genuine ordinary jump times from deterministic
grid coding, but it neither supplies the missing infinite-small-core
extension nor resolves the repository's original Holder problem.
