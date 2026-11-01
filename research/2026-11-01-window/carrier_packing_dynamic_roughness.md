# Transverse jumps force rapid actual variation of a conditional hyperplane

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete auxiliary proof, awaiting independent reconstruction.
This is a necessary dynamical roughness condition on a hypothetical
hyperplane carrier. It is not an unrestricted regularity theorem and
does not establish the RDG current bound.

## CPK1. Exact setting and predictable jump traces

Let an already constructed conservative kinetic law on `[0,T]` have
`X'=V`, continuous X, cadlag V, no continuous velocity martingale, zero
symmetric-truncation drift, and predictable jump compensator

    k_t(w)|w|^(-d-sigma) dw dt,
    lambda <= k_t(w) <= Lambda,  k_t(w)=k_t(-w),  0<sigma<2.

The row can depend on the complete retained past. Only the upper bound
is needed away from a fixed small-increment ball. All statements below
are under this original law, without a change of law or a replacement
of its future dynamics.

Let E be a Borel spacetime set contained in `[eta,T-eta] x R^d`, eta>0,
and let n:E->R^d and c:E->R be Borel, with |n|=1. Assume the actual
occupation constraint

    E integral_0^T 1_E(t,X_t)
             1_{n(t,X_t).V_t != c(t,X_t)} dt = 0.       (CPK1)

For B>=1 put

    M_B = E integral_0^T 1_E(t,X_t)1_{|V_t|<=B} dt.

Suppose M_B>0. PSH supplies precisely such hyperplanes on any singular
projected component after selecting its carrier. CPK uses the resulting
occupation premise, rather than reapplying the external matrix theorem.

The occupation premise also holds with V_(t-) because a cadlag path has
only countably many jumps. For every fixed increment annulus bounded
away from zero, the compensator formula consequently gives

    E # {t: z_t in E, Delta V_t in that annulus,
                    n(z_t).V_(t-) != c(z_t)} = 0.       (CPK2)

Here z_t=(t,X_t) is continuous and adapted, so the displayed pre-jump
test is predictable. Cover nonzero increments by countably many annuli.
On one probability-one event, EVERY actual jump with base in E has
incoming velocity on its specified hyperplane. This assertion is only
about the actual countable jump set. It does not promote (CPK1) to an
all-time trace assertion.

## CPK2. Transverse events at disjoint scales

Fix r_0>0 small enough that 2r_0 is in the lower-ellipticity ball and
r_0<=1/4. Put r_j=4^(-j)r_0 for j>=1. A j-trigger is an actual jump t
such that

    z_t in E, |V_(t-)|<=B,
    r_j < |Delta V_t| <= 2r_j,
    |n(z_t).Delta V_t| >= r_j/2.                       (CPK3)

The shell counts N_j are finite almost surely, and disjoint shells
assign each trigger a unique index. Let T_* be the countable union of
all trigger times. Rotational invariance of the stable reference and
the lower/upper row bounds give fixed constants 0<a_0<=a_1<infinity,
depending only on d,sigma,lambda,Lambda, such that

    a_0 r_j^(-sigma) M_B <= E N_j
                        <= a_1 r_j^(-sigma) M_B.      (CPK4)

Indeed the rescaled annular cone `{1<|w|<=2, |e.w|>=1/2}` has a finite,
strictly positive stable measure independent of the unit e.

At every trigger tau, (CPK2) and (CPK3) imply

    |n(z_tau).V_tau-c(z_tau)| >= r_j/2,
    |V_tau| <= B+1.                                    (CPK5)

## CPK3. Original-law short-time noise bound

At any trigger stopping time tau and any r small enough, the actual
stable upper bound and evenness imply

    P( sup_(0<=u<=h)|V_(tau+u)-V_tau| > r/8
                                      | F_tau )
                         <= C_0 h r^(-sigma).         (CPK6)

Use only h with tau+h<=T. To reconstruct (CPK6), exclude all future
marks larger than r/32, at conditional cost at most C h r^(-sigma).
The remaining compensated martingale has conditional quadratic
variation at most C h r^(2-sigma); its L2 maximal inequality pays the
same bound. The compensator of every symmetric annulus is zero, so
there is no annular drift. This works for every actual postjump history;
no Markov property, independent future row, or phase density is used.

Fix any a>0 small enough that C_0 a<=1/4 and put

    h_j = a r_j^sigma <= eta.                          (CPK7)

After discarding finitely many shells the last inequality holds. Define
G_(tau,j) as the event that the supremum in (CPK6), with h=h_j and
r=r_j, is at most r_j/8. Its failure probability conditional on F_tau
is at most C_0 a. Left limits inside the same interval satisfy the
same bound on G_(tau,j).

## CPK4. A modulus-free actual roughness event

For two points z,z' of E define

    d_B(z,z') = min_(epsilon in {-1,1})
             [(B+1)|n(z)-epsilon n(z')|
                                      + |c(z)-epsilon c(z')|].

This is the quotient distance under simultaneous sign reversal of the
normal and center. It measures the affine planes themselves; arbitrary
orientation flips cannot create the roughness event.

For a j-trigger tau let D_(tau,j) be the event that there exists ANOTHER
actual trigger u in T_* intersect (tau,tau+h_j] with

    d_B(z_tau,z_u) > r_j/8.                            (CPK8)

This event is measurable: it is defined through the countable actual
jump measure and Borel functions. Its future dependence is deliberate.
There is no assertion that its indicator is predictable or independent
of the row. All probabilities of D below are actual postjump Palm
averages, not probabilities for a newly chosen continuation.

On G_(tau,j) intersect D_(tau,j)^c there is NO later trigger in
(tau,tau+h_j]. To see this, suppose u is one. Its incoming hyperplane
residual is zero by (CPK2), whereas

    |n(z_u).V_(u-)-c(z_u)|
      >= |n(z_tau).V_tau-c(z_tau)|
             - |V_(u-)-V_tau| - d_B(z_tau,z_u)
      >= r_j/2-r_j/8-r_j/8 = r_j/4 >0.                (CPK9)

For (CPK9), choose the sign of (n(z_u),c(z_u)) attaining the
minimum in d_B; its zero incoming residual remains zero. This is a
contradiction. The factor B+1 bounds V_tau in the normal change term. Neither c nor n needs a continuous extension off E.

Consequently all intervals `(tau,tau+h_j]` for which
G_(tau,j) intersect D_(tau,j)^c occurs are pairwise disjoint, even when
their source shells differ. A later interval's left endpoint would
otherwise be a forbidden later trigger inside an earlier interval.
Endpoint coincidences can be retained with half-open intervals; they
do not affect the length bound. Pathwise,

    sum_j sum_(tau a j-trigger)
       h_j 1_{G_(tau,j) intersect D_(tau,j)^c} <= T.    (CPK10)

The key repair over a purely occupation-based packing argument is
(CPK2). Zero E occupation on an interval alone would not forbid an
exceptional instantaneous trigger in that interval.

## CPK5. Quantitative Palm roughness at every small scale

Define the normalized original j-trigger Palm average by

    Pi_j(F) = E sum_(tau a j-trigger) F(path,tau) / E N_j,

and put d_j=Pi_j(D_(tau,j)). The denominator is finite and positive by
(CPK4). Enumerating the finite j-trigger stopping times and using the
tower property in (CPK6) gives

    Pi_j(G_(tau,j)^c) <= C_0 a.                        (CPK11)

No predictable projection of D is needed. From the union bound,

    Pi_j(G_(tau,j) intersect D_(tau,j)^c)
                       >= [1-C_0 a-d_j]_+.

Take expectations in (CPK10), use Tonelli and then (CPK4),(CPK7):

    a a_0 M_B sum_j [1-C_0 a-d_j]_+ <= T.             (CPK12)

In particular the summands tend to zero. Therefore

    liminf_(j->infinity) d_j >= 1-C_0 a.              (CPK13)

Thus a positive hyperplane occupation carrier forces the following
specific behavior: after a typical transverse actual jump of scale
r_j, with probability asymptotically at least 1-C_0 a, some further
actual trigger occurs within time a r_j^sigma at a base point where
the conditional plane has changed by more than r_j/8 in d_B. Choosing
a smaller fixed a makes this lower probability as close to one as
desired. All fields and all measures remain those of the same actual
law. The only discarded shells are a finite initial portion.

The result is stronger than a Cesaro lower bound: the displayed liminf
holds over every shell in the fixed geometric sequence. More generally
(CPK10) remains valid for arbitrary deterministic h_j and gives a
weighted necessary condition before setting h_j=a r_j^sigma.

## CPK6. Deterministic-modulus corollary and comparison with prior work

Suppose, additionally, E is compact and the restricted spacetime
modulus obeys

    d_B(z,z') <= Omega(|z-z'|).

On G_(tau,j), |V|<=B+2, hence
`|z_u-z_tau| <= (B+3)h_j`. If

    Omega((B+3)h_j) <= r_j/8,
    C_0 h_j r_j^(-sigma) <= 1/2,                     (CPK14)

then G_(tau,j) forces D_(tau,j)^c. Repeating packing gives

    M_B sum_j h_j r_j^(-sigma) <= 2T/a_0.             (CPK15)

Accordingly divergence of that series excludes positive occupation on
such a carrier. With h_j=a r_j^sigma and a spacetime Holder modulus of
exponent beta, the criterion covers beta>=1/sigma after adjusting a
at equality. This deterministic corollary is generally WEAKER than
the inherited SHP/RFT spatial critical threshold 1/(1+sigma), which
does not require time continuity and uses the sharper kinetic
displacement hR. CPK15 is a calibration, not a replacement or a claimed
improvement of those proper-class theorems.

The new useful statement is the modulus-free necessary condition
(CPK12)--(CPK13), for Borel fields sampled at actual jumps. It exposes
the exact missing estimate: obtain, from the full ancient/source
structure, an upper bound d_j<=1-epsilon along infinitely many shells
for some epsilon>C_0 a. That would contradict (CPK12). Mere Lusin
continuity, Div M being a finite measure, or upper stable activity does
not provide such a bound here.

## CPK7. Scope and source checks

The exact target is retained in ../../launch_message.txt and the root
checkpoint. No new assumption in CPK is inserted into that target.
This result is conditional on a hypothetical positive hyperplane
occupation carrier and states a necessary actual-law roughness property.
It neither produces that carrier nor rules out arbitrary Borel fields.

Read supporting files:

- ../2026-10-30-second-window/age_transverse_source_linear_escape.md:
  TSE2's original-law maximal estimate and TSE3's transverse escape.
  CPK replaces its occupation-only conclusion by a compensated
  pre-jump trace and a countable-trigger packing argument.
- ../../projected_singular_velocity_hyperplane_20261027a.md:
  PSH1's affine conditional-velocity premise; no new use of its external
  structure theorem is made in the proof of CPK.
- ../2026-10-30-window/cutoff_recursive_osgood_hyperplane_tubes.md:
  RFT1 and RFT6--7, for the stronger existing deterministic spatial
  modulus criterion and its unresolved measurable-normal premise.

Written proof reconstructed by the author. Independent audit remains
pending; no formal-verification claim is made.
