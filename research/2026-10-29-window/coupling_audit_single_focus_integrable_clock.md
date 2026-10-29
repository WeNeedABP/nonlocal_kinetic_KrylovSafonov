# Independent audit of the single-focus integrable clock

Date: 2026-10-29. Reviewer: `/root/coupling`.

**Verdict: NO_GAP_FOUND within the literal KES/KPD construction.**
This audit supplies no clock estimate for a general first-receiver
descendant and does not re-audit existence of the nonkinetic antecedent
used by KPD.

## AKP1. Frozen sources read in full

- Candidate `root_single_focus_integrable_clock.md`, KPC1--5,
  Git blob `292d4759884dc2b8dfab00f51784d76e177d6ae7`.
- `../2026-10-28-window/label_rigidity_kes_preterminal_density.md`,
  KPD1--5, Git blob `bac3f28fb2bf60e03106447e04b040a702f38573`.
- `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  PTC1--6, Git blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.

KPD already proves preterminal density and overlap for its specified
lift. The audited increment is integrability of a quantitative density
bound through the single focal endpoint.

## AKP2. Exact lift formula and the concentration factor

In the exact KPD density formula, a nonzero summand requires
r+nP in supp(h)+T supp(g). Since r lies in [0,P), the possible n
belong to a single deterministic finite set. Bounding h and g above
and retaining the support condition for g gives

    p_i(t,x)<=C/(T-t) sum_(n in F)
                 P_i(A_t in x-nP+(T-t)G).

No independence of r and A_t is needed. The independent initial
velocity has already been integrated exactly in KPD, before this
inequality is applied.

KPD4 identifies A_t, together with its velocity V_t^0, as an actual
kinetic stable law with the same ellipticity bounds. PTC5 therefore
applies directly to A_t. Its operational horizon is
t^(sigma+1)/(sigma+1), which is bounded below for t>=T/2. Each
interval in the display has length (T-t)|G|. PTC's power estimate
thus supplies the factor (T-t)^beta, uniformly in x and n. This
proves the claimed upper bound C(T-t)^(beta-1). For t<=T/2,
KPD's original finite-sum bound is uniformly bounded. Decreasing
beta to lie strictly between zero and one is legitimate.

## AKP3. Density powers and clocks

Each conditional density has mass one, so

    integral p_i(t,x)^q dx<=||p_i(t,.)||_infinity^(q-1).

The endpoint time exponent is (1-beta)(q-1). Its strict inequality
with one gives exactly q<1+1/(1-beta), an interval extending beyond
q=2. For q=2 the endpoint contribution is bounded by C delta^beta.
No estimate at the limiting exponent is asserted.

The explicit KPD density version obeys the pointwise upper bound
for every preterminal x. Its time integral is finite. Hence both the
self-density clock along any measurable path and every Gaussian
collision clock are bounded by the same deterministic integral of
the supremum norms. The singular law at the single time T contributes
zero to the time integral; replacing its density value at T by zero
is therefore harmless. The same argument applies to each fixed
mixture of the two branches.

## AKP4. Scope

The proof uses the literal independent-velocity and integer-lift
factorization of KPD. A general state-dependent continuation after
a fresh receiver need not retain that factorization. The argument
does not propagate it, give a bound uniform over repeated focal
constructions, or address recurrent visits to a phase singularity.
Within the stated construction, the singular endpoint therefore
fails to obstruct PCC's pathwise-clock premise, and in fact the
stronger unweighted L2 occupation estimate already holds.
