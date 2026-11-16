# Independent audit of the single-row smooth-product local L2 obstruction

Date: 2026-11-16 UTC. Auditor: `/root/fourier_contrast`.
Verdict: **NO_GAP_FOUND at the stated single actual-law occupation scope.**

Reviewed complete SBO26 version 1,
`notes/root_single_row_smooth_product_local_l2_obstruction.md`,
exact blob `45db9856cc1277a358495c30d721c5fd5d5fc668`.

The separate LPF26 audit in this directory reconstructs its fixed
source, full-real-frequency positivity, localization and exponent.
This audit checks the new coefficientwise comparison from a non-Haar
incoming law, the one-row construction across the accumulating
bursts, its physical clocks and the within-one-law divergence.

## 1. Coefficientwise order is the correct new comparison

For any torus probability pi with real nonnegative Fourier
coefficients, `pihat(0)=1` and `pihat(n)>=0` for n!=0. Thus its
coefficient sequence dominates Haar's sequence. This is not an
ordering of pi and Haar as positive physical measures.

The periodic actual characteristic equation has a positive
integral operator and a free term which is stable damping times
the incoming coefficient. Subtracting its two bounded solutions,
or applying the absolutely convergent Neumann series to their free
term difference, preserves coefficientwise nonnegativity. Hence
the actual periodic evolution from pi dominates the Haar evolution
at every lattice frequency and every operational time. No reset
or reinitialization of the incoming physical law is needed.

For the full concatenated kinetic row, every perturbation is again
a negative cosine with no complex phase. Its exact FMP operator
is positive on ALL real phase frequencies and has normalized norm
at most one. The fixed product source has a nonnegative transform
there. Therefore the single global Neumann expansion proves

    Phi(t;k,ell)>=0

everywhere, including the burst starts and the accumulation time.
This does not require passing positivity inductively through an
infinite sequence of endpoint restarts.

The sign convention in SBO10 is harmless: the source and the
actual expansion make Phi real nonnegative, so its values at a
frequency and its negative coincide. With either consistent
characteristic convention the incoming projected coefficients
have the asserted nonnegative values.

## 2. The displayed coefficient defines one legitimate actual row

The intervals satisfy

    S_1=1/2,  T_j=S_(j+1),  H_j=2^(-j-2),
    S_j,T_j -> T_*=3/4.

Thus their half-open union is exactly `[1/2,T_*)`. Within each
interval its remaining focal age a is positive; the assigned
values at endpoints use the next interval or the baseline. Each
frequency is finite for fixed t,w!=0. The countable definition is
Borel and remains state-continuous at each fixed t,w.

Odd rounding and the symmetric two-atom representation give the
literal evenness required by FMP. The Fourier measure has mass
one on a burst, and multiplier zero suffices off the bursts.
The coefficient lies in the one fixed interval `[1-epsilon,1+epsilon]`
throughout. Unbounded frequencies as j increases or a decreases
do not violate any of those exact hypotheses.

FMP's one general timewise construction therefore applies on the
whole interval, not merely to separate pre-accumulation laws.
It supplies the conservative actual process and its bounded
characteristic equation. The coefficient is the baseline after
T_*, so the asserted bad point is interior to the full time domain.
No uniform state-derivative bound is asserted or required here.

## 3. Projection on each actual burst and the incoming law

For the actual path inside one burst,

    Y_t=M_j[X_t+(T_j-t)V_t]

has differential `M_j(T_j-t)dV_t`. Changing the physical jump
mark to z=M_j(T_j-t)w gives exactly the same q_per and the clock

    A_j(t)=M_j^sigma int_(S_j)^t(T_j-r)^sigma dr.

The definition of M_j makes its final value at least T_(N_j).
The transformed row depends on the original state only through
Y_t modulo 2pi. Its closed actual lattice characteristic equation
is consequently the same periodic equation with its incoming
law. Alternatively one may use the FMP uniqueness for that
projected nonkinetic row. No conditional-row averaging or a
replacement continuation is being inserted.

At the start its n-th coefficient is the full phase characteristic
at `(M_j n,M_j H_j n)`, which is nonnegative by the global expansion.
Its zeroth coefficient is one. The comparison in Section 1
therefore yields exactly SBO11. The incoming law may be neither
Haar nor a product law; those properties are not used.

At the focal endpoint, X is continuous and V is cadlag, so
`(T_j-t)V_t` tends to zero. Thus the limit is M_j X_(T_j).
The change of row at the single endpoint does not change this
identity or its marginal law.

## 4. One uniform moment bound pays every physical time window

The original stable upper bound, evenness and the fixed source
p moment supply one bound for `E sup |V|^p` on [0,1]. Since
X'=V and the initial spatial source is compact, the same is true
for X. None of these bounds depends on j, M_j or the number of
bursts. Their valid range includes p=1/8<sigma=1/4 and p<1.

It follows that

    |Phi(t;k+u,0)-Phi(t;k,0)|<=C|u|^p,
    |Phi(t;k,0)-Phi(T_j;k,0)|<=C|k|^p(T_j-t)^p.

Taking
`delta_j=a1 M_j^(-1)N_j^(-1-beta_+/p)` with one sufficiently
small a1 preserves half the endpoint lower bound on the whole
claimed final subinterval. For large j it is inside the burst:
N_j grows as exp(j^2), whereas H_j shrinks only exponentially.
No row regularity, positive conditional density or independence
of the future residual is used in this transfer.

## 5. Localization and divergence within the same law

For each fixed R, LPF's one compact positive-definite cutoff chi
has nonnegative transform and a fixed positive lower bound near
zero frequency. The full characteristic remains nonnegative at
every real frequency, so its convolution with chihat has no
negative remainder. The uniform p modulus gives the frequency
ball of radius `a2 N_j^(-beta_+/p)` and hence the localized
coefficient lower bound in SBO13, with the same exponent as LPF.

If a finite L2 occupation density existed on `J times B_R`, its
cutoff density would have fixed compact support for almost every
time. Periodization and Parseval apply to that density exactly as
in LPF. The selected M_j n are distinct integer frequencies. The
resulting lower bound for the ONE window is

    c_R M_j^(-1) N_j^(43/64).

The clock choice gives

    M_j<=C H_j^(-(1+sigma)/sigma)
                            [log(eN_j)]^(1/sigma)
        <=C 2^(5j)(1+j)^8.

Since N_j>=exp(j^2), the displayed window lower bound tends to
infinity. Every sufficiently late window belongs to any fixed
open J containing T_*. Each would be bounded by the assumed
finite norm on J times B_R, which is impossible. It is not even
necessary to sum the disjoint windows; their individual lower
bounds already diverge.

The row and law are independent of R and J. The proof chooses a
cutoff separately for each claimed neighborhood, without changing
the construction or selecting a different native population.

## 6. Verdict and exact remaining distinctions

SBO establishes one actual full timewise Fourier-measure row,
with fixed strict ellipticity and one fixed smooth product source,
whose spatial occupation has no finite local L2 density in every
neighborhood of `(3/4,0)`. No gap was found in the concatenation
or in its actual-law identification.

This does not identify the occupation as singular, refute a
weaker contrast-dependent integrability exponent, or create a
native immutable bit and common harmonic near-bit field. It
does not control or refute differences of initial laws, and it
does not furnish a bounded classical Hölder counterexample.
Those limitations are explicit in the frozen target and remain
unchanged by this audit.
