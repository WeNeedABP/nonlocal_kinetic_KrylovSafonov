# High terminal information persists locally, but source domination matters

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: auxiliary consequence of audited JFG/CIS and the finite selected
Gaussian clock; independent audit requested. This gives one fixed
absolutely continuous source-time law with raw/noisy information
separation. Its density is UNBOUNDED, so it is outside the fixed
bounded-occupation-source premise of TGI.

## ISP1. One fixed scale has a lower-semicontinuous information profile

Keep the ONE actual JFG field and law, extended after its special
terminal T by ordinary additive stable kinetic evolution. Fix r>0,
a>0 and h=a r^sigma, with the source and endpoint inside the law's
time interval. Select the global Gaussian channel J_r as in CIS.
For each deterministic source time s condition on the exact two-mark
event in CIS1, with its two time bands shifted to (s,s+h].

Use the actual Gaussian orthogonal coordinates A_s,B_s and visible
phase label

    L_s=(s,X_s,V_s,theta_1(s),theta_2(s),A_s).

The hidden B_s is standard Gaussian and independent of L_s for
EVERY s. Define, in the extended nonnegative sense,

    I_(r,a)(s)=I(B_s;X_(s+h)|L_s).

Then s->I_(r,a)(s) is lower semicontinuous at every deterministic
interior source time. Only lower semicontinuity is claimed; the
graph may be smeared immediately after T.

### Weak continuity of the conditional experiment

For this fixed r the selected clock is a finite-rate Poisson process
on a compact time interval. At a fixed deterministic s0 it has no
jump at any of the finitely many moving-window boundaries. Thus,
almost surely, the event indicator for sources s tends to its
indicator at s0 as s tends to s0. On paths where the event occurs
at s0, the selected two jump indices are unchanged for all
s sufficiently close to s0; their normalized marks are unchanged,
and their remaining-time fractions and orthogonal coordinates vary
continuously with s.

The actual X is continuous. The actual V is cadlag and has no
jump at any fixed deterministic s0: compensation on a countable
annular cover excludes such jumps. Therefore X_s and V_s converge
almost surely to their s0 values as s tends to s0 from either side.
The endpoint X_(s+h) also converges. The two-mark event probability

    p(a)=exp(-kappa a)(kappa a/8)^2

is positive and independent of s and of its source history. Bounded
convergence after multiplication by the event indicator and division
by p(a) therefore proves weak continuity of the joint conditional law

    P_s=Law(B_s,L_s,X_(s+h)).

No estimate uniform in r or a is asserted by this argument.

### Lower semicontinuity of information

Since B_s is independent of L_s,

    I_(r,a)(s)=I(B_s;(L_s,X_(s+h))).

Its first marginal is the same standard Gaussian for every s.
Thus both the joint P_s and the product of its marginals vary weakly
continuously. Relative entropy is lower semicontinuous under such
joint weak convergence. One direct justification is its variational
formula as the supremum, over bounded continuous f, of

    integral f dP-log integral exp(f)dQ.

The formula follows from the measurable entropy variational formula
by truncation and simultaneous Lusin approximation under the two
finite measures. Each displayed functional is weakly continuous,
so its supremum is lower semicontinuous.

Equivalently, for any fixed finite Gaussian quantizer one can
approximate its endpoint decoder by continuity-set decision regions
and preserve its finite classification accuracy on a neighborhood.
This formulation avoids any assertion about differential entropies
or upper continuity of raw information.

## ISP2. Positive-length source intervals with large information

CIS supplies scales (r_j,a_j), h_j=a_j r_j^sigma tending to zero and
source centers s_j=T-h_j such that

    I_(r_j,a_j)(s_j)->infinity.

Take a subsequence, relabel it, and arrange

    I_j(s_j)>2 j^3.

The centers are distinct and increase to T. Lower semicontinuity gives
an open interval J_j around s_j on which I_j(s)>j^3. Trim these
intervals to make them pairwise disjoint, keep them below T, and keep
all endpoints s+h_j inside the extended law interval. This is possible
because each center is distinct and each permitted neighborhood has
strictly positive length.

There is NO quantitative lower bound on |J_j|. The finite Poisson
conditioning probability and the field's late spatial oscillations
may make these intervals extremely short. Thus positivity of their
length alone gives no lower bound for a fixed bounded-density
occupation-source average at scale j.

## ISP3. One fixed, unbounded but integrable source-time density

Let alpha_j=c j^(-2), where c normalizes the series to sum one.
Trim J_j further, if necessary, so |J_j|<=alpha_j/j, and define

    w(s)=sum_(j>=1) alpha_j |J_j|^(-1) 1_(J_j)(s).

The intervals are disjoint, so w is a finite Borel function at almost
every s, integrates to one, and is essentially unbounded. This ONE
source-time law is fixed before evaluating the subsequent sequence
of experiments.

At scale j, sample S independently of the physical path with density w.
Condition on the same two selected jumps in the window (S,S+h_j].
Its conditional probability is the same p(a_j) for every S and source
history. Hence conditioning preserves the source marginal w(s)ds.
Retain S in the visible label, together with the actual incoming
phase state, the selected times, and the Gaussian spatial-sum label.

The chain rule/disintegration of conditional relative entropy gives
the exact extended-value identity

    I(B_j;X_(S+h_j)|L_j)
        =integral w(s) I_j(s)ds
        >=alpha_j j^3=c j ->infinity.                (ISP1)

The equality is justified by the presence of S in the visible label.
It is not an information comparison after dropping source time.

The actual remainder bounds and Cauchy-observation estimate in CIS
are uniform in s. With an independent standard Cauchy C, set

    Y_j^delta=X_(S+h_j)+delta h_j r_j C.

Then

    I(B_j;Y_j^delta|L_j)<=C_sigma a_j delta^(-sigma). (ISP2)

Taking delta_j=a_j^(1/(2sigma)) makes ISP2 tend to zero while
ISP1 diverges. The full incoming source history may also be retained:
B_j is independent of that enlarged label, so the raw lower bound
cannot decrease, and the conditional remainder proof gives the same
noisy upper bound.

Thus a FIXED absolutely continuous source-time law, by itself, does
not repair the pointwise information-instability diagnostic.

## ISP4. Precise boundary relative to the research target

The source measure here is

    w(s) ds Law(X_s,V_s),

whose density w relative to ordinary occupation is unbounded.
TGI's fixed normalized carrier source has a bounded density of
the form 1_S/M_S relative to ordinary occupation. ISP does not
construct such a source, nor a persistent receiving graph/carrier.
It therefore neither realizes nor refutes the original
occupation-weighted TGI gate.

Even for a fixed uniform source density near T, the contribution
certified here is only proportional to |J_j| j^3; the proof provides
no positive lower bound for that product. An upper bound on a more
general source density does not supply the missing interval mass.
Establishing a width-weighted estimate,
or excluding concentration of information at such arbitrarily narrow
time neighborhoods, is the exact extra obligation left by this
construction. Mere absolute continuity of a fixed source law is
insufficient.

