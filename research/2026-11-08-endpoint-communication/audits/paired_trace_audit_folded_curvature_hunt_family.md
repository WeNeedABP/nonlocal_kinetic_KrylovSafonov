# Independent audit of the folded-curvature common Hunt family

Date: 2026-11-09 UTC. Auditor: `/root/paired_trace`.
Candidate: notes/folded_curvature_common_hunt_family.md.
Frozen candidate: 61ab2f0e0d4518f56a95b69403bbf3992af91323.
Disposition: **NO_GAP_FOUND in the stated fixed-profile phase-family
theorem.** This is a mathematical reconstruction, not formal verification.

## Sources and independence

I read the complete candidate, FCT
b3f34dfd7a48b0688607428c506c076c3ae43a50, and the exact inherited
FHS source 14bef5e94e3b23037833b936e145fc4dfdbb01c8 together with
its root audit 58f9de8bf760c98a71f27cb92355514c9c5bdf1d. MRP's
all-birth realization and its moment/growth conventions had been read
in full in the immediately preceding work. I independently reconstructed
the added supermartingale constraints and their stopping/pasting
behavior. I did not author the candidate or FHS.

The established discounted selection method and the primary theorem
checks in FHS are inherited. The new object being audited is the
additional folded and curvature-constrained family, not a new abstract
Markov-selection theorem.

## All-birth existence and the absence of a near-bit restriction

FHS explicitly checks that MRP's construction works from every
deterministic finite phase and time birth. The near-bit hypothesis is
used for the later small-error estimate, not the existence or exact-U
martingale realization. The finite-annulus change of law can therefore
be made at every birth.

The discontinuous cusp sign is NOT passed through a weak limit.
At finite annulus n, the exact concave Tanaka formulas make S_+(U),
S_-(U), and H+C_m supermartingales for n>=m. All these path constraints
are continuous in the profile values. The enlarged stable interval is
fixed, and its moment bounds control the raw growth uniformly on
compact sets of births. At a general birth the folded-height budget
is finite but need not be O(alpha), exactly as the candidate states.
This establishes nonemptiness without inventing an initial tag.

## Closed birth graph and compactness

The phase/control action space and absorption convention are FHS's.
The actual terminal phase is frozen at time T; no common cemetery
value is substituted for U(T,z). Uniform stable increment estimates
exclude a limiting jump at a moving deterministic absorption time.

For a fixed annulus E_m, the integrand a_m(t,z) is continuous. On
compact departure sets its full receiving values have a common
integrable envelope because the annulus is finite and U is continuous
with sub-beta growth. Globally a_m has the same allowed polynomial
growth, with a constant depending on m. Consequently the time integral
of a_m passes under Skorokhod convergence after compact localization.
The spare phase moment gives uniform integrability; a countable set
of past-cylinder inequalities then passes each supermartingale
constraint. A monotone class argument supplies the full past.

The a_m clocks cause no new uncontrolled endpoint face: the active
indicator changes on an interval whose length tends to zero, and
the growth/moment envelope pays that interval. The resulting graph
is jointly closed in birth and law, and locally uniformly compact.
The compact-section Borel selection and successive measurable maximum
operations used in FHS are therefore still applicable.

## Stopping and pasting

The continuous field compositions are cadlag and class D. The
integrated annular clocks are continuous and integrable. Their
supermartingale properties survive right-continuous completion by
reverse conditional convergence and L1 right continuity, including
at the initial germ.

At a stopping time rho, the future curvature clock is exactly its
increment after rho. Subtracting the measurable past clock gives the
same H+C_m constraint from the deterministic state value U(Y_rho).
The two S constraints are functions of that same state. Thus none
of the added constraints requires the initial tag or an earlier
source record as part of the future state. Conversely these values
match under pasting and the clocks add, so conditional expectation
preserves the constraints. The jump which caused rho belongs to
the original prefix, as required.

These checks supply the actual hypothesis needed by the discounted
maximization argument. Each stopping-time replacement increases its
objective by the correctly discounted future contribution and keeps
earlier maximized objectives. Equality of the countable Laplace
objectives determines all one-time phase marginals; right continuity
removes the exceptional elapsed-time set. Iterated conditioning
determines the whole cadlag phase law. Control laws need not be unique.

## Hunt status and canonical curvature clocks

The selected velocity compensator has a dt density. It gives zero
mass to every predictable stopping graph for marks bounded away from
zero. A countable sequence of thresholds excludes all nonzero
velocity jumps there. Position and saturated physical time are
continuous, and terminal absorption introduces no jump. The normal
strong Markov phase family is therefore quasi-left-continuous and
has the Hunt status claimed in the inherited convention. No Feller
estimate or weak-limit preservation of Markovianity is used.

For the native ledger, write the canonical decreasing clocks of
S_+(U),S_-(U) as K_+,K_-. Their sum and difference give

    K=(K_++K_-)/2,        B=(K_--K_+)/2,
    |dB|<=dK.

The clock of H+C_m is K-C_m by uniqueness of its predictable
finite-variation decomposition; hence K-C_m is increasing. Monotone
convergence in m yields the full curvature inequality with the exact
coefficient c/2=lambda/4. All compensator jumps are predictable,
while the field has no predictable jumps, so the clocks are continuous.
FCT's L1/L2, clipping and branch arguments now apply directly on this
NEW selected law. Equality with a preselection compensator is neither
needed nor asserted.

Mixing the same selected phase kernel over (Z_0,I) keeps the prescribed
joint initial law. The phase continuation at a given Z_0 is independent
of the separate tag. The supermartingale identities still hold in
the filtration retaining that tag by conditioning on the initial pair.
The near-bit premise is used here, through H_0<=|U_0-I|, to recover
the native small budgets.

## Exact scope retained

The theorem is for one fixed continuous profile and one finite
terminal strip. It supplies no alpha-uniform transition modulus,
overlap rate, universal Borel feedback multiplier, common perfect
Revuz clock, or Markov property of an alpha-limit. Those omissions
are stated explicitly and are material.

Honest source MARKING on the selected law preserves that phase law
and can use its own conditional budgets. Adding or censoring a source
by a later likelihood changes the phase law; common-Hunt status for
that altered law must be proved or selected anew before it is used.
The candidate makes no assertion to the contrary. In particular,
FHC alone does not turn BYR/CSP's separately changed law into this
same selected family.

The new valid result is the all-birth phase selection retaining the
folded full-curvature and raw-BV constraints. The spatial communication
and same-time trace obligations remain open.
