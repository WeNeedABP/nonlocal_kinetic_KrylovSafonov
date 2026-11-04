# Independent audit of repeated coupling through genuine stopped prefixes

Date: 2026-11-04. Reviewer: /root/core_response.
CANDIDATE_VERSION: regularization_repeated_stopped_prefix_coupling.md,
Git blob 1be435e9c74916b3378e985133aae4434c2d5835.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction from the
frozen candidate and the retained-law construction in LCC; comparison with
this reviewer's independent short-block construction in
core_logtime_completion_and_stopping_coupling.md. No formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED: RSP1--7, especially the literal stopping
rule, joint time/phase mass, and alternating conditional kernels.
The old AHB/TSC budget is used only within its own stated scope.
No optional smooth-decoder theorem or unrestricted Holder theorem is
certified.
VERDICT: NO_GAP_FOUND in the auxiliary result as stated.

## 1. Exact candidate and dependencies

The local bytes of the candidate have the displayed Git blob hash.
The actual old/completed laws, causal deterministic-baseline extension,
stable moment bounds, and standard Borel retained path representation
are the LCC inputs. The independent LCC reconstruction in
regularization_audit_log_time_completion.md was also inspected.

The potentially delicate filtration distinction is retained throughout:
the baseline/proposal drivers have future increments independent of
the retained causal past. They are not declared independent of the
entire old future. The coupling below preserves a joint STAGE
supermartingale property; it does not preserve a common continuous-time
two-path martingale filtration.

## 2. Continuous maximal completion error

With b=1/sigma and a=1+1/sigma, the completion differences obey

    dD_eta=-b D_eta dq+dN_q,
    dD_xi=(D_eta-aD_xi)dq,

with jumps of N bounded by r and trace-bracket density bounded by
C r^(2-sigma). On each unit interval,

    D_eta(j+u)=e^(-bu)D_eta(j)
                 +e^(-bu)int_j^(j+u)e^(b(s-j))dN_s.

The integral in this display is an actual martingale in u, with a
fixed-factor bracket and jump bound. Its exponential maximum inequality
is therefore legitimate. Together with the fixed-time OU estimates
and a union bound over N+1 intervals, this gives the asserted
r^(1-sigma/2)sqrt(log(N+2))+r log(N+2) expectation. The position
difference is the exponentially weighted time integral of D_eta.
No selected-time conditional mean cancellation is inserted.

## 3. The candidate is a true stopping rule

The first selected atom is the first one AFTER j+1/4. It is not chosen
from a retrospective list. If it has not occurred by j+1/2, the candidate
is the deterministic cap j+3/4. Otherwise the candidate is the minimum
of the next selected atom, S_1+h, and that cap. Each operation preserves
the stopping-time property in the single path's causal augmented
filtration.

For q in [j+3/8,j+7/16] and u in [q-h,q-h/2], with h<1/32, one has

    j+1/4<u<j+1/2,       0<q-u<=h,       q<j+3/4.

On the selected two-atom event the candidate is therefore exactly q.
The endpoint component genuinely retains the random physical time.

## 4. The joint density and its exponent

A compact incoming phase and the uniform upper-stable estimate give a
fixed larger compact K' with prefix escape probability at most 1/8.
The selected-channel rate is C_A h^sigma, so the probability of an
earlier selected atom in its fixed first-jump window can also be made
at most 1/8. The union bound gives the stated prefix probability 3/4;
independence of these two prefix events is unnecessary.

The first selected atom has its deterministic predictable intensity.
Thus this favorable incoming prefix can be integrated against du times
the selected mark density. After that atom, future remaining-baseline
increments, future selected increments, and coarse potential increments
are independent conditional on the causal prefix. The no-potential
factor is exp(-M_r(q-u)), uniformly positive because M_r h is bounded.
The remaining selected no-extra-atom factor is also uniformly positive.

The good remaining-baseline event has probability at least one half:
its velocity threshold is epsilon/h, so the stable maximal failure
bound is C epsilon^(-sigma)h^(1+sigma). Its spatial increment is at
most h times a fixed-factor velocity supremum. These remainder bounds
are independent of both selected marks.

For g=q-u, write B(g)=exp(-bg)-exp(-ag) and C(g)=exp(-bg).
The selected mark map is

    (w_1,w_2) -> (B(g)w_1, C(g)w_1+w_2)

up to the known incoming/remainder shift. Its determinant is B(g)^d,
comparable to h^d. A target spatial ball of fixed volume around a
sufficiently large A0 e_1 and velocity ball of volume proportional to
h^(-d) around zero has inverse first mark of size A0/h and inverse
second mark of comparable opposite size. A fixed wide symmetric
annulus contains both, uniformly over the allowed prefix, gap, and
remainder margins.

Each mark density contributes h^(d+sigma), the u integration contributes
h, the inverse Jacobian contributes h^(-d), and the target volume
contributes h^(-d). The q interval has fixed positive length. The mass is

    c h^(2d+2sigma) h h^(-d) h^(-d)=c h^(1+2sigma).

The support velocity may be of size 1/h. The proof and final statement
correctly do not promote deterministic-grid compactness to compactness
at the successful selected time.

## 5. Alternating kernels: the main law-preservation check

At grid j, let H_i denote branch i's complete retained history. Let
P_i(H_i,dP_i^stop) be its true conditional stopped-prefix law through
rho_{i,j}. The coupled prefix kernel has EXACTLY this marginal given
the joint grid past: first couple the outcome using the common
(time,phase) submeasure, then disintegrate each prefix over its own
outcome. The common-component coin may be retained at the candidate
stage.

At that candidate stage let C_i(P_i^stop,dP_i^future) be the original
branch's regular conditional future law to grid j+1. The construction
chooses this kernel using only branch i's own prefix, even after the
other prefix and success coin have been revealed. Therefore, conditional
on the entire joint candidate sigma-field, the future marginal of
branch i is exactly C_i.

For any retained integrable old supermartingale Y_i, its own optional
sampling inequality gives

    E[Y_i(rho_i,j) | joint grid past] <=Y_i(j),

and then its own conditional future inequality gives

    E[Y_i(j+1) | joint candidate past] <=Y_i(rho_i,j).

These are the two inequalities needed to make the sampled values a
supermartingale in the joint alternating stage filtration. The fact
that rho_0,j and rho_1,j can differ on failure causes no problem:
the stage clock is discrete and each branch's own time sequence is
nondecreasing. On success the two physical times agree by construction.

The branch's full marginal path law is unchanged because its stopped
prefix marginal is exact and its original conditional future is then
appended. The argument would fail if an entire block had first been
sampled and its future merely exposed after the candidate: the common
coin/other prefix could then carry extra future information. RSP
explicitly resamples through the own conditional future kernel instead,
which is the required repair.

## 6. Repeated trials and stopping index

Let S_j be no previous success and G_j the event that both incoming
completed phases lie in K. Conditional success probability is eta on
G_j. Unconditional marginal moment bounds give P(G_j^c)<=epsilon,
even under the constructed coupling. Hence

    P(S_(j+1))
       <=P(S_j)-eta P(S_j and G_j)
       <=(1-eta)P(S_j)+eta epsilon.

This does not require compactness conditional on failure. Its iteration
is the displayed geometric bound. With epsilon=1/4 and
N=ceil(log(4)/eta), success probability is at least one half.

The first success candidate, capped by the final grid, is a bounded
stopping index for the stage filtration. The old optional inequalities
therefore apply provided their original integrability hypotheses hold.
On success completed phases agree, and the original gap is bounded
pathwise by the two completion errors. The continuous maximal estimate
pays any such selection.

## 7. Comparison with short deterministic blocks and the remaining gate

The exponent sigma+2sigma^2 is an improvement over LCC's unit-grid
deterministic endpoint exponent 2sigma+2sigma^2. It agrees with the
TOTAL log-time exponent of the independent short-block proof in
core_logtime_completion_and_stopping_coupling.md:

    block duration h~r^sigma,
    per-block mass ~r^(2sigma+2sigma^2),
    number of blocks ~r^(-2sigma-2sigma^2),
    total log time ~r^(-sigma-2sigma^2).

RSP obtains the same physical horizon with unit-spaced trials and
genuine within-block candidate stops. Its alternating-prefix proof
also explains how to retain old supermartingales at those candidates.

The decoder inequality follows from binary loss at the equal completed
endpoint, plus the common test's Lipschitz error on each completion
difference. Its two losses are at the actual branch stopping times.
A deterministic-time trace does not imply this optional trace.
The raw alpha modulus still incurs the large physical dilation,
and successful velocities need not remain bounded. Neither issue
has been silently discarded. The result is a valid auxiliary coupling
gate, not a closing estimate for the unrestricted target.
