# Independent audit of original fields on actual filled jump interiors

Date: 22 November 2026. Auditor: `/root/proof_challenge`.

Source: `../notes/communication_native_height_and_label_on_filled_jump_bridges.md`,
current exact **f2bd80ea5438b2838049394bce81cf357374372a** (NBI35).
The predecessor **35f533042c9bda928374425e8e70ecd2e23b72d6** was read in full.
The inspected delta explicitly requires `0<=X<=1`, plus provenance;
the predecessor is preserved in `communication_nbi_predecessor_35f53304.md`.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.** The field-range
clarification is sufficient; no further change is requested.

Inputs read completely during this audit:

* SDR, `research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`,
  exact **ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4**;
* HOC35, `communication_balanced_own_height_occupation_and_return_trace.md`,
  exact **1f6ae9bacfcf37fc4adba60e7e1de1118b07ea87**;
* the original IPB/BPC, classifier, and full-curvature resources cited
  in NBI, already reconstructed in the auditor's previous exact audits.

## 1. Marking and attachment preserve the original receiver

The Gaussian variance decomposition of `|w|^(-d-sigma)` makes the
variance intensity `c_beta bar_q(a) a^(-1-beta) da`. Conditional on
the mark a, the actual displacement density is `q(w)g_a(w)/bar_q(a)`.
Conversely, conditioning on w cancels q, so this is an actual marking
of an existing jump rather than a replacement endpoint law.

For the normalized tilt, SDR supplies a continuous martingale from
zero with the exact dilation marginals and uniformly elliptic bracket.
Its weighted-parameter construction applies to the actual stopped
marked population: the expected sum of `min(a,1)` is bounded by a
structural constant times `E U`. A null parameter or endpoint set
therefore occurs at no selected atom, almost surely. Disintegration
attaches the bridge to the already realized endpoint.

The martingale filtration reveals the strict original past, the current
variance mark, and the bridge progressively. It must not reveal the
private endpoint, the future original coordinates, or a terminal-jump
flag before that endpoint is reached. Averaging the attached bridge
over its conditional original endpoint gives precisely SDR's martingale
law. NBI does not require future state-dependent variance marks to be
independent of that history, and does not reveal them in advance.

The pre-jump live compensator includes the last jump if it is the true
exit. The entire inserted interval for that jump, and its actual final
receiver, remain in the construction. Small selected intervals have
finite total expected length by N8; SDR's maximal small-interval bounds
justify their concatenation. Marks with `a>A` remain actual unfilled
jumps.

## 2. The interior occupation kernel and its full-tail bound

At fraction s of a bridge of variance a, scaling its dilation marginal
gives density

    q(z,y/sqrt(s)) g_(as)(y)/bar_q(z,a).

Multiplication by the mark intensity and its actual added duration
`a ds` gives exactly N5. Integrating over y gives `bar_q(z,a)` for
every `s>0`, so N6 is also exact before its upper bound.

The elementary scaled-Gaussian estimate

    g_b(y) <= C b^(sigma/2) |y|^(-d-sigma)

has the correct dimension. Substitution `b=as` cancels `a^(-beta)`
in N5, leaves the integrable factor `s^beta`, and leaves a single
integral of 1 over `0<a<=A`. This proves the global kernel bound
`K_A<=C Lambda_* A nu`, including every large receiving velocity.
Evenness of K_A follows from the ORIGINAL even row, without a
receiving-state symmetry assumption.

## 3. Original-field estimates on the added carrier

The exact source equality `X=I` and the global kernel bound directly
give N9. For the original nonnegative F, even pairing gives

    int K_A(y) F(z+y)dy
      =F(z) int K_A +(1/2)int K_A(y) delta_y^2F(z)dy.

The positive second difference is bounded with N7, and the negative
part is integrable because it is at most `2F(z)` against the finite
kernel mass. Thus the identity and inequality are valid without an
unpaid first increment when `sigma>=1`. This yields exactly the two
terms `A^(1-beta) H_mu + A P_mu` in N10.

HOC supplies the unscaled original height occupation on the actual IPB
physical and residual carriers. It does not replace it by the height
guard of order `1/alpha`. No source inequality is evaluated at a new
bridge interior in this argument.

## 4. Conditional endpoint martingale resources

At the bridge's initial information, conditional Jensen gives
`|M_0-I|<=E(|X(endpoint)-I| | source,a)`. The expected bracket of
the bounded martingale is its terminal conditional variance, at most
the conditional mean of `(X(endpoint)-I)^2`. Doob's L2 inequality
applies directly to the martingale `M_s-I`, including its initial
nonzero mean. With `X in [0,1]`, the terminal square is at most the
absolute difference. The original selected-mark compensator is a
submeasure of the full jump compensator, bounded by `Lambda_* nu`.
These facts prove all three summed inequalities in N11 with the stated
factors, including infinitely many selected small marks by nonnegative
exhaustion.

The endpoint martingale is allowed to retain the original source and
row history. Its identification with a function of the current phase
alone is neither needed nor proved.

## 5. Retained limitation

The new estimates concern actual original fields on an additional
velocity diffusion carrier. Original calendar time and physical
position remain frozen on that carrier. Uniform ellipticity there
does not supply a local kinetic equation with transport on the same
clock. Native PDE validity, maximal original-field retention throughout
each bridge, spatial density, and common-clock overlap remain separate
obligations. No target conclusion is obtained by this audit.
