# Independent audit of fixed-prefix posterior mean potentials

Date: 2026-11-14 UTC. Reviewer: /root/independent_route.
Verdict: **PASS at the stated fixed-positive-prefix scope.**

Audited file:

- notes/fixed_prefix_posterior_mean_potential_error.md, PME v1,
  exact blob **1f641d29c99f84b4187d8cc7f23164539dfb0820**.

I read the complete saved file and reconstructed its estimates against
the exact original first-product source, RBE's potential, and IRA's
full reference convolutions. No mathematical correction is requested.

## 1. Mass-relative tightness, including the first birth edge

Choose 0<r<min(1,sigma). At each literal source state the initial
Student velocity has a uniform finite r-moment and the spatial birth
position is in the stated compact set. The compensated small-jump
velocity martingale has uniformly bounded expected quadratic variation
on the fixed horizon. Its maximal L2 estimate bounds the maximal
r-moment. The original-even cutoff convention has no omitted small
drift. The large-jump absolute r-powers have uniformly bounded expected
sum, since r<sigma, and the subadditivity for r<=1 bounds the r-power
of their total absolute variation. These give a uniform per-cohort
maximal velocity r-moment. The identity X=X_S+int V then gives the
corresponding spatial moment. Integrating cohorts proves PME4 with
m(t), not only with total source mass.

Consequently one fixed phase ball contains at least half of the mass
of EVERY nonzero M_t. At a fixed positive tau floor, a bounded output
set and |Z|<=1, the positive factors g, k and K in the exact output
density have a uniform positive lower bound on that phase ball.
The factors tau^(-d)/z are also bounded below on the fixed interval.
This proves PME5. Both numerator and denominator contain m(t), so
the conditional estimate does not deteriorate as the first-source
mass tends to zero. No positive lower mass of either color is needed.
At m(t)=0 the stipulated zero convention is consistent.

## 2. Full-tail absolute potentials

For PME7, the absolute global C2 bound of v -> g(v)K_a(W-v) is
uniform at the positive age floor. Pairing the original-even small
row gives an integrable |w|^2 factor without differentiating q. The
whole large-mark rate is finite and acts on a uniformly bounded test.
The separate lower-age numerator is bounded. For the terminal
reaction, K_a(y)|y| is bounded near zero at the fixed age floor and
is at most C|y|^(1-d) outside the unit ball; this is bounded because
d>=1. The derivative of k is bounded. Thus every numerator in PME7
is uniformly bounded before integration against the finite M_t and
Gaussian law.

The stronger integrated tail estimate PME8 uses the sender g and
cannot be replaced merely by PME7. Its proof keeps that distinction.
The f-to-W Jacobian cancels tau^(-d). The lower-age term has convolution
int k p_a<=1; the reaction term uses the complete IRA16 convolution.
For the physical term, the fixed-floor relative C2 bounds and bounded
unit translations give the small paired estimate by |w|^2 g(V)K_a.
For large marks, BOTH receiving and sending reference convolutions
are bounded by Cz, and the remaining full receiving Student integral
is at most Cg(V). These prove PME10 and PME8, including the displayed
1/(tau z) cost. Every physical and reference tail is retained. The
cutoff limit is dominated by precisely these absolute estimates.

## 3. Conditional multiplication and native order

The ratio of PME7 to PME5 bounds A_abs/p on each compact output set,
uniformly in the native stage. On its complement, E<=C_e p allows
the direct bound |bar ell|E<=C_e A_abs. The output weight h then
gives the explicit eta_R tail. The proof therefore works equally
well with the larger conditional mean E_N[|ell||F] in place of
|E_N[ell|F]|. This observation is a consequence of the same estimates,
not a pointwise bound on hidden-state ell.

At a fixed positive prefix the critical multiplier z exp(-C tau)
is bounded. Hence the prescribed compact/tail order pays the product:
choose R to control the tail, then remove the native errors at that
fixed prefix. No assertion uniform on a fine floor that moves with
alpha is proved or needed for this lemma. The file expressly keeps
this distinction from the original constant fine-fidelity budget.

## 4. Pair defect and the absence of a new sign

Writing e=B_0+(1-B_1), one has H_B=1-e and
1-H_B^2=2e-e^2 in [0,1], so the displayed bound by 2e is exact.
The two pair marginals n_0 u and n_1(1-u) are bounded by n_i;
the pair mass p_0p_1/p is at most p/4. Thus PME15 satisfies both
parts of PME12 by the same original field fidelity and IRA5.
The prereward restriction on the field is necessary and is stated.

Paying this denominator error alone does not add a signed gain.
For example, on a source-free strip, put Phi=1-(B_1-B_0)^2 and
b_j=(partial_t+A_j^(gK))B_j. The exact RBE pair equation gives

    d/dt int Phi dPi
      =int [-2(B_1-B_0)(b_1-b_0)-Gamma_1 B_1-Gamma_0 B_0]dPi
        +int (ell_0+ell_1-bar ell)Phi dPi.

Here ell_0,ell_1 denote the two copies of the FULL potential, not
the separately named core potential. The generator terms are the
already paid native field drift and square work. The potential
defect is an error term, including PME's denominator factor. Sending
these errors to zero yields only the preservation of a vanishing
defect. Equivalently, testing (B_1-B_0)^2, which approaches one,
recovers the same total risk balance. Genuine birth faces must be
retained when present; they do not appear on a source-free strip.

Thus PME closes the stated normalization-error gap. A closing proof
still needs an additional signed source, transport, or mixing estimate;
neither terminal coalescence nor a new correlated-population fine
budget follows from this audit.

## Provenance

The reviewer previously isolated the conditional denominator product.
The mass-relative compact estimate and its full-tail payment were
derived by the PME author and reconstructed independently here.
