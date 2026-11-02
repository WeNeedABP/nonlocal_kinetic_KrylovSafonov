# Independent audit of the terminal commuting entropy window

Date: 2026-11-02. Auditor: /root/signed_current.
Frozen source: `direct_terminal_commuting_entropy_window.md`, blob
`6e8f39e8ea135a191a886809aade2e3b94fcce3b`.
Verdict: NO_GAP_FOUND in TCW1--5 in the actual finite-cap scope of
TCW4, and in the stated whole-source domination used in TCW6.
SKL's source inequality was independently audited by /root/direct_contact.
Neither note proves the unresolved diagonal transverse-source payment.

## ATW1. The terminal frame removes the actual continuous transport

For fixed terminal t, semimartingale integration by parts gives

 d[X_s-(s-t)V_s]=-(s-t)dV_s.

Thus the phase jump is (-(s-t)w,w), and there is no continuous
transport term. The formula is pathwise in the usual symmetric small-
jump convention. Large jumps are finite in number on compact times;
their first absolute moment is unnecessary. Pairing the original even
row gives the generator in the displayed jump direction, with no
unverified adjoint symmetry. The physical observation and terminal
product observation in TCW1 are the same after the determinant-one
linear coordinate change.

## ATW2. The signed state estimate uses different facts on the two bands

For H=R^(-1)+|s-t|/S, the product rational kernel has bounded first and
second logarithmic derivatives in the jump direction. Differentiating
its two positive convolutions gives the ratio bounds in TCW3. The
second derivative of log(1+r) is bounded by C H^2 min(r,1); the old
r term is bounded by C H^2 r. On |w|H<=1 every intermediate shift
has uniformly bounded moderation, so integrating the paired Taylor
remainders against the old and recent weighted priors costs only
mass(n). The radial integral is exactly of order H^sigma.

For |w|H>1, two-sided rational moderation bounds each logarithmic
increment by C log(1+H|w|). This bound applies before averaging over
the actual history, so different posterior rows cause no problem.
The recent and old logarithmic terms cost respectively N and M.
The remaining OLD term is retained with its sign:

             -r(z+ell_a(w))+r(z)<=r(z).

Its positive part therefore costs N times the finite large-mark rate.
Both radial integrals, with and without the logarithm, are of order
H^sigma for every 0<sigma<2. This verifies the full stable-tail bound
without a first moment or a polynomial tail-moderation integral.

For completely arbitrary priors, the clean interpretation is through
these pulled-back generator increments, allowing the negative old
large-mark term to equal minus infinity. Writing separately
integral log(1+r)c_n and integral[log(1+r)-r]c_m presupposes their
integrability. In TCW4 the actual cap r<=1/h makes all these tests
bounded, so the actual window identity has no such ambiguity.

## ATW3. The actual flags and the entropy derivative are consistent

At an A jump, split the old increment exactly into G_pre times the
kernel increment and Delta G times the POSTjump kernel. The latter
is S_all. Split the recent increment in the same way with its
predictable incoming weight and retained birth b/h. This gives TCW9;
the source is not evaluated at the departure velocity. All remaining
actual rows retain increment evenness after predictable weighting.

For fixed S,R and a bounded time window, the L1 norm of the paired
kernel increment is C min(H^2|w|^2,1), integrable against the stable
upper bound. The whole/recent masses and source/death rates are
bounded. Consequently both observed densities are absolutely
continuous as L1 functions. On the actual cap cone the derivatives
of the entropy perspective are bounded, permitting its L1 chain rule.
This checks the derivative before any observation limit is taken.

The old source multiplies log(1+r)-r<=0 and is favorable. The recent
death satisfies integral n log(1+r)>=F. Keeping the nonnegative
selected-source logarithm gives exactly TCW10, with the correct signs.

## ATW4. The integration factor pays the full shear age

Multiplying TCW10 by the exponential integrating factor retains the
initial entropy face with coefficient exp(-ell/h). Direct substitution
u=a/h gives

 integral_0^ell exp(-a/h)(R^(-1)+a/S)^sigma da
             <=C_sigma[h R^(-sigma)+h^(sigma+1)S^(-sigma)].

This proves TCW11. The finite cap gives
F<=N log(1+1/h), checking TCW12. In particular S=hR is legitimate
even when ell/h grows; replacing the shear factor by its maximum on
the entire window would lose the actual exponential integration.

For the WSA/TSE weights, W<=G makes the true whole receiving source
dominated by (lambda_A/2) times the compact-mark translate of the
G-weighted old measure. SKL applies to this upper envelope. Its test
log(1+r) is nonnegative, so domination bounds the actual selected
source without replacing its future history. This is precisely the
source qualification stated in TCW6.

The logarithmic R,S dependence of that bound remains. TSE's exact-base
source payment has a different order of limits and is not available
at a prescribed S=hR. TCW explicitly retains this distinction. The
new window bound is a valid quantitative observed-entropy estimate,
not a fine-base current closure or a resolution of the saved target.

## ATW5. Audited refinement and historical scope

The complete revised TCW version
`345d83d82e32f4a2fdb1a566bf6026964c53b97b` was subsequently read.
Its N-only sharpening is correct: keep the entire old test
f_m(r)=log(1+r)-r together on the large band. Since -r<=f_m<=0,
its increment is at most r at the departure point. Thus the old
large-mark cost is the large-mark rate times N, and only the recent
logarithm needs shift moderation. Every small-mark term already costs
N. This proves C_psi<=C Lambda H^sigma N, with the same extended-value
qualification and the same finite-cap evolution proof.

The inherited ASR source, blob
`02cce641b0bcf7146b4ce523d19f6e7eb9063287`, was also read in full.
ASR2 already contains the N-only stable-order signed state estimate,
and ASR8/10 have a stronger logarithmic subscale resolution comparison.
The revised TCW7 correctly credits this and limits its distinct content
to the terminal-frame chronology and full-tail L1-AC justification.
Neither the current audit nor the new product-kernel calculation should
be read as discovering that inherited stable-order bound anew.
