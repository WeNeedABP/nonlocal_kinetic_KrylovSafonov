# Independent audit of the random-origin spatial trace for a successful window

Date: 2026-11-03. Auditor: `/root/defect`.
Candidate: `comm_randomized_window_spatial_trace.md`, frozen
`b5c971d84e1c9225f334602591d5ca08befdb412` (RWT).
The original body was audited at `69188e27710c518b64e3977ef30348a2906e146d`;
the added RWT17--18 outgoing-position overlap statement was then read and
independently checked at this current version.
Exact inherited OLU source read in full:
`../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`, frozen
`dff516979027fa63cb85d0d789f7e5fd17514f06`.
FSW version: `715c3031a1debbc5c35b9dd35e296d39ec309258`, with its
independent receipt `2c954a0492fb217ccb5fd96bded7a65f4d811943`.

Verdict: **NO_GAP_FOUND** in RWT1--7 at the stated normalized original-law
scope. This is a substantive same-population spatial-trace improvement,
not an overlap theorem. The anticipatory incoming population is correctly
retained. The later CGT companion gives a direct ordinary-time outgoing
trace; it is not an input to the verdict here.

## 1. OLU applies to the actual population and the claimed scale range

OLU uses the original unclipped true martingale, clipped wrong-color
mean, squared overshoot estimate, global sharp spatial modulus, uniform
beta moment and both retained initial tags. RWT explicitly retains the
MRP family with these inputs, not merely an arbitrary small-bracket
process. Its use is therefore within OLU's scope.

OLU's recording cap concerns only which marked receiver terms are
counted. The physical process continues unchanged after the cap. Its
ordinary-time spatial Gaussian risk has the quantitative bound
`C[ellog(s)/s]^theta` throughout `s>=s0, alpha s<=1+sigma`.
The source's fixed-s discussion explains why that bound survives the
limit; it does not restrict the displayed finite-alpha inequality to
one fixed s. The cap and velocity cutoff choices have uniform constants
in the stated range. OLU's factor 1/T_* is harmless on the fixed horizon.

There is no death or survival normalization to convert in RWT1. The
original stable constants and actual future paths are the OLU ones.
The proof does not borrow a spatial density or a generic projected-law
Krylov estimate; RLO would obstruct the latter shortcut.

## 2. Independent random origin and original optional sampling

The macroscopic origin S is independent of the entire physical path
and potential clock, and the physical row does not read it. Initial
revelation therefore preserves the original martingales. Conditional on
S=s, every block boundary is deterministic relative to s, and FSW's
potential-clock argument applies without change. First success at a
block END is an actual stopping time; its start remains anticipatory.

The success event in each future block depends only on the prescribed
potential clock. Its probability is p_delta independently of the full
incoming history. Thus the N-block success probability is p_* and is
independent of the initially retained tag. This justifies the unchanged
tag proportions, as well as original optional sampling at the capped
endpoint. No optional sampling is used at the selected start.

## 3. The exact selected-measure domination is N/(b-a)

For a nonnegative test, remove the current-success and all previous-
failure indicators before integrating S. Each candidate endpoint
`S+(j+1)h` is then a uniform time average on an interval of length
`L=b-a`, independent of the whole unchanged path. That interval stays
inside the original horizon because `Nh<=T_*-b`.

Summing its N contributions gives, separately for each retained tag,

    mu_i^succ <= (N/L) dt P(I=i,Z_t in dz).

This remains an inequality of time-tagged measures, not only a bound
on a scalar probability. It pays any nonnegative endpoint observable,
including actual jump energy, and avoids actual dt-null version sets.
There is no conditional independence of the physical endpoint from the
success event; none is needed after dropping that event.

## 4. Same-population spatial risk and the ideal comparison

The perspective `H(u,v)=uv/(u+v)` is increasing in each argument and
homogeneous of degree one. Applying a common observation preserves
the two measure inequalities. Consequently the selected population's
OWN Bayes variance risk is at most N/L times OLU's risk. This is the
correct direction of monotonicity. Independent noisy velocity can be
added as an extra observation without increasing the risk.

FSW's conditional small-martingale argument works for each fixed
origin and candidate block, then averages over S. It yields the
mean-square residual at scales `(hR,R)` with factor p_* on successful
subprobability mass. Gaussian translation total variation therefore
has the claimed bound `C delta^(1-sigma/2)p_*`, retaining the same
immutable tag and selected endpoint time. The bounded Lipschitz
perspective then transfers the actual selected risk to the ideal
observed endpoint, up to the displayed total-variation error.

Thus the spatial trace and ideal-channel approximation really refer
to one successful population. The earlier mismatch between ordinary
time and one fixed microscopic endpoint has been paid by the random
macroscopic origin.

## 5. Incoming projection: correct kernel order, no optional identity

At the selected start A, retain every failed-window displacement in
the actual incoming phase. The ideal endpoint is its outgoing center
`X_A+hV_A` plus two bounded shifts of total size at most C hR.
After spatial Gaussian observation, each possible shift satisfies

    g_ell(y-b) >= c g_(ell/sqrt(2))(y),   |b|<=C ell.

Indeed the ratio is
`2^(-d/2) exp(|y+b|^2/(2ell^2)-|b|^2/ell^2)`, bounded below by
a fixed positive constant. Averaging over the successful marks and
times preserves this lower bound. It even holds without using their
independence, though their stated conditional law is valid by FSW.

Hence the ideal tagged output densities dominate a fixed multiple of
the narrower-Gaussian incoming outgoing-position densities. Increasing
homogeneity of H gives `Risk_ideal>=c Risk_incoming`, which is exactly
the direction needed for RWT13. Observed time causes no mismatch:
T=A+h deterministically on success. This remains a risk estimate for
the selected anticipatory incoming measure; RWT does not falsely
identify it with the ordinary law at S.

## 6. Simultaneous parameters and the exact remaining problem

With L_alpha=log(1/alpha), the chosen delta gives
`p_delta=exp[-O(sqrt(L_alpha))]` up to a fixed factor, while
`N=exp[O(sqrt(L_alpha))] log L_alpha=alpha^(-o(1))`.
The microscopic time `h=exp[-sigma alpha^(-a0)]` therefore satisfies
Nh->0, so the buffered search fits. Its failure probability is at most
`exp(-Np_delta)<=1/log(e^e/alpha)`.

The observation logarithm is `s=(1+sigma)alpha^(-a0)`, within OLU's
range. The trace term is `N r(s)=alpha^(a0 theta-o(1))->0`, and the
Gaussian-comparison error `delta^(1-sigma/2)` also vanishes for every
fixed sigma<2. FSW's residual constant does not secretly depend on an
inverse success probability. All source, horizon and moment constants
remain fixed before alpha varies.

RWT therefore pays the actual and ideal spatial-copy risks on successful
mass tending to one. It does not give a structural common component of
the two selected incoming colors, nor a justified macroscopic iteration
of the microscopic component. Those are correctly listed as remaining
communication obligations. No target closure follows from this audit.

## 7. Added exact outgoing-position overlap quantity

At the current candidate version, push each successful incoming tagged
measure to `(A,Y=X_A+hV_A)` and disintegrate against their common total
time measure vartheta. The sum of the two conditional spatial masses is
one vartheta-almost everywhere; vartheta itself retains the successful
subprobability mass. No tag normalization or time weight is lost.

If y and the observed output y' lie in the same side-ell cube Q, their
distance is at most `sqrt(d)ell`. Every ideal two-mark spatial shift has
size at most C ell. Its independently Gaussian-observed kernel therefore
has a lower bound `c ell^(-d)` on that pair, uniformly over the mark/time
variables, regardless of their conditional mixture. Thus both tagged
output densities, at fixed A, are at least
`c ell^(-d) eta_i^A(Q)` for y' in Q. Since H is increasing and homogeneous,
and `H(u,v)>=min(u,v)/2`, integrating over the disjoint output cubes gives

    Risk_ideal >= c integral sum_Q
                      min{eta_0^A(Q),eta_1^A(Q)} vartheta(dA).

Exact time T=A+h is a one-to-one relabeling of A, so the inequality uses
the same observed-time risk as RWT12. This proves RWT17--18 in their
claimed direction. No velocity agreement is required for this spatial
channel. A structural POSITIVE lower bound on the displayed cell overlap
remains open; RWT correctly proves only that this quantity tends to zero
under its sharp-family assumptions.
