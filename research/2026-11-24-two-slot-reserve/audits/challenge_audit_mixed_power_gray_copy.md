# Audit of the mixed-power gray-copy allocation

Date: 24 November 2026 UTC. Auditor: /root/challenge.
Source: ../notes/transfer_mixed_power_gray_copy_allocation.md.
Exact source blob: c81875ad9f5aa39f47132edf7008d057cbe0c8f0.
Identifier: audit of **MGC38**, version 1.

CANDIDATE_VERSION: c81875ad9f5aa39f47132edf7008d057cbe0c8f0
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate collaborating-agent
written reconstruction. The auditor did not author MGC38.
SCOPE_CHECKED_AND_NOT_CHECKED: mixed objective, source homogeneity,
endpoint identities, gray mass bound, literal copy coefficient,
constant gray-floor allocation, history error and parameter powers.
The existence passage is checked as a finite-sum adaptation of the
explicit inherited QSL/SLO/RFL interface, not an independent re-proof
of every earlier law-construction theorem.
VERDICT: **NO_GAP_FOUND** in the stated conditional interface and
gray-copy payment. The remaining mixed current is not proved.
This is a written mathematical review, not formal verification.

## 1. Dependencies and original law restrictions

I read MGC38 in full, GEL38's native gray energy/material derivation,
the full QSE37 and QSL37 source texts, and MSB38. MSB38 is separately
reconstructed in challenge_audit_mass_sensitive_reverse_holder.md.
The original two native source constraints and their strict reference
remain unchanged. No additional lower source inequality for gray
is inserted. All history estimates are evaluated on the same actual
law constructed for this new objective.

The three source programs use different r_j but the common identity
r_j m_j=2. Their Euler equations and material prices therefore
remain s_j+(B_j/k)s_j^(m_j-1)=b_j and pi_j=2c k(b_j-s_j).
The bounded raw test is the sum of the three exact Euler tests.
The square partition gives the bound c(3+k); it does not establish
any sign of the rough-row completion.

At fixed positive epsilon and positive ages, the gray feature has a
strict global floor. Its source/weak-prior continuity is at least as
well controlled as the corresponding nonzero QSL slot. The other
two slots retain QSL's zero-slot continuation. Finite summation
preserves the bounded-test construction hypotheses. This adaptation
does not identify the new optimizer with the old equal-power law.

## 2. Exact endpoint and mass identities

Two-homogeneity gives

    Zmix=[Z2+Zg]/(1+epsilon),

with the original two-slot gap Z2 and the gray gap Zg evaluated
on the SAME prior. Jensen and the zero-source test give
0<=Zg<=k(G+epsilon M). At the gray optimum the same zero-source
test gives I_g<=k(G+epsilon M)/(1+epsilon), while s_g<=1 gives
I_g<=M. These are genuine current-prior value bounds, not
differentiated substitute currents.

The fine error O(k(G+epsilon M)) is retained. A coarse positive
original-color gap is retained after dividing by 1+epsilon.

## 3. Most fragile allocation: the gray copy and floor are counted once

The declared physical covariance has derivative

    Gamma'=-eta A_scale tau^(2/sigma-1)L_t L_t^T.

Its derivative in the gray Moreau value is exactly

    Copy_g=-(c eta A_scale/2)tau^(2/sigma-1)V_g.

Here eta comes from Gamma', while V_g uses the actual gray
power r_g=eta. Source minimization contributes no second copy.

The physical decomposition has q S_g plus q times both genuine
nonnegative receiving terms. Allocating only a_g S_g, with a
constant a_g<=the physical lower bound, leaves
(q-a_g)S_g and ALL gray receiving remainders and quadratic squares
unspent. The sourcewise S_g is not declared nonnegative; after
constant-row integration it equals the nonnegative analytic
Bcal_eta. This exact distinction is preserved in MGC.

MSB gives its positive coefficient
c a_g c_* eta^beta kappa^(sigma-2). Substituting the actual
kappa gives

    c a_g c_* K_sigma^(beta-1) eta
            A_scale^(1-beta) tau^(2/sigma-1).

It dominates the copy exactly when
A_scale^beta<=2a_g c_* K_sigma^(beta-1).
This is a fixed structural choice, independent of p,k,H and stage.

The mass-sensitive adverse term is

    C eta^(1+beta)kappa^sigma Phi_M(I_g)
             = C eta Phi_M(I_g)/tau

after absorbing the fixed covariance constants. Thus C10 pays
the entire gray copy once, with precisely the stated remainder.
It spends neither a native-energy budget nor a second receiving
reserve. Signed remaining currents stay explicit.

## 4. History integration and powers

For G<=CM/H and epsilon<=1/H, H/k large gives

    Phi_M(I_g)<=C(kM/H)log(eH/k).

Integrating eta Phi_M(I_g)/tau over the declared logarithmic band
C H log(CH)+C log k produces

    C M p k^2 log(eH/k)log(eH).

The extra C log k term is bounded by the same displayed expression
for H/k sufficiently large. There is no hidden stage-dependent
power or extra H factor.

With k=p^(-a), H=p^(-b), the gray-copy error vanishes for a<1/2.
GEL's material/energy payment is O(p^(b-a)log(e/p)); its extra
endpoint error is O(p^(b-a)) when epsilon<=1/H. Those vanish for
b>a. The stated interval a<b<1-beta+a beta is nonempty.
These arithmetic statements are correct and conditional on the
original genuine band/endpoints and the still-missing current
comparison; they do not prove that comparison.

## 5. Explicit limitation relevant to current challenges

A counterexample to an unrestricted enhanced static reserve does
not invalidate this natural-power gray-copy allocation. Conversely,
MGC does not prove that the remaining original-color Fisher is
controlled by the retained gray receiving terms and rough rows.

In particular, additional static parameter obstructions may rule
out proving the remaining comparison uniformly over all data
satisfying only a gray mass bound. Such obstructions affect the
missing premise, not the audited inequalities C1--C14 themselves.
Any use of the separately allocated gray floor must continue to
subtract it from what is available for that remaining comparison.

ISSUES: no material gap found in the frozen source. Actual
history-restricted closure and the full original PDE theorem
remain outside the established scope.

