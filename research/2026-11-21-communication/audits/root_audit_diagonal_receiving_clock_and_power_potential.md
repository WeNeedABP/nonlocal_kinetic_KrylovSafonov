# Audit of DCP36 and DSP36: the diagonal clock and its power-height payment

21 November 2026 UTC. Auditor: `/root`.
Verdict: **NO_GAP_FOUND at the stated conditional actual-law scope.**
The unrestricted target remains open.

Frozen targets read completely:

- DCP36, `../notes/particle_fixed_centre_diagonal_receiving_clock_and_potential.md`,
  blob `0aaec6250a661941ad25659646083c50f81902da`.
- DSP36, `../notes/particle_diagonal_clock_sublinear_height_potential.md`,
  blob `297d6fd67064cc6734f4d5273e20cdb1598a88f1`.

I also read the complete inherited TPD26 proof at
`6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`, its complete independent audit
`721f8252bd7cdc40aab6b7a7a0fb32ac1fce6b46`, GRC36 at
`f71ee2b694cfcf54b79bd6b98f7f640161193829`, and TRP36 v2 at
`19d876c7db0a17efe92ba46e5e345efd0ce9a63a`. I reconstructed the new
clock integral, stopping argument, receiving debit, and potential identity.
For provenance, I independently suggested the fixed-terminal clock
substitution while DCP was being developed. This is a line-by-line audit of
the author's frozen proof, not a claim that the underlying idea originated
independently of the collaboration. The power-reservoir proposal came from
`/root/contact_current`; its stopping argument was written by
`/root/height_particles`.

## 1. The exact terminal-power input is sufficient

TPD's bounded Student supersolution applies to every original predictable
even row, including a row depending on the complete past. Its terminal
ball estimate needs no entrance moment or density. At a stopping start S,
the remaining duration T-S is already known. Applying the same bounded
backward test conditionally therefore gives the estimate for deterministic
terminal T and fixed centre z required by DCP. No future-dependent endpoint
or centre is introduced.

For any soft exponent m greater than the terminal exponent beta, dyadic
annuli yield

    E[<(V_(S+tau)-z)/r>^(-m) | F_S]
       <= C min(1,(r/tau^(1/sigma))^beta).

On annulus n the bound is
`C 2^(-mn) min(1,(2^(n+1)r/tau^(1/sigma))^beta)`.
The inner geometric sum converges because m>beta; its outer tail is of
order `(r/tau^(1/sigma))^m`, which is no larger than the displayed beta
power when the ratio is at most one. DCP uses m=d+sigma.

For `r=(T-s)^(1/sigma)`, conditional Tonelli reduces the complete clock
to

    C c integral_0^1 (1-u)^(-1)
           min(1,((1-u)/u)^(beta/sigma)) du.

It is finite at u=0 and at u=1. In particular the singularity at u=1 is
`(1-u)^(beta/sigma-1)`, with a positive exponent beta/sigma. Its value is
independent of T-S and the entrance state. The result is a bounded
conditional future clock at every honest start; it is not a uniformly
vanishing small-time clock. This distinction is correctly retained.

## 2. The selected receiver is genuinely part of the original row

For the bounded bump supported in `z+r B_R`,

    |u-v| <= C_R r <(v-z)/r>.

Thus the product of the proposed sender rate and bump density is at most
`c ||rho_0||_infinity r^(-d-sigma)<(v-z)/r>^(-d-sigma)`.
The stated smallness choice for c makes it a subdensity of the original
lower row. This is a finite channel at each preterminal time, even if it
includes arbitrarily small individual increments. The integrated count
has finite conditional expectation by the preceding clock bound. Its
total number is therefore finite almost surely.

The selected channel need not be even. No scalar even-row estimate is
applied to a row obtained by subtracting it: the whole physical row stays
in the product current. The selected channel identifies only a positive
source. This ordering is essential and is correct in the targets.

## 3. Bounded and logarithmic receiving potentials

For a bounded concave reservoir, the exact identity is

    phi'(h) h' = D_phi(h,h') + h phi'(h)-phi(h)+phi(h')
               <= D_phi(h,h')+L.

The complete concavity debit is paid once by `phi(H_S)+A(T-S)`; the final
constant is paid by L times the conditional channel count. Passing from
T-epsilon to T is nonnegative conditional monotone convergence. Thus the
total receiving cost is integrable even without an entrance moment of H.

Writing this total cost as C, the process
`E[C|F_t]-integral_a^t B_s ds` is its ordinary class-D potential. Its
source is exactly -B and its terminal value is zero. The integral C is
measurable strictly before the terminal time, so there is no unobserved
terminal cost atom. Positivity and the upper bound at rational times
extend simultaneously by right continuity for each fixed external
parameter.

For the logarithmic reservoir,
`r <= 2(r-1-log r+1)` holds for every positive r; this is equivalent to
`2 log r <= r`. This proves the stated logarithmic receiving payment.
The entrance logarithmic moment is necessary for the global class-D
construction and is explicitly assumed.

Adding eta times the potential changes the complete height source to
`A-eta B`, preserves nonnegativity and the native own-height lower trace,
and leaves all actual receiving values of the new height in the jump
remainder. Its new continuous martingale part is vertical. Consequently
the convex product formula supplies the claimed positive term
`eta[-g'(Hbar)] K B`; no claim that B pays Hbar's own post-height is made.

## 4. DSP's stopping estimate is valid without independence

If J is continuous increasing and
`E[J_T-J_tau|F_tau]<=K` at every honest stopping time, the first time X
exceeds a level l gives

    integral_S^T 1_(X_t>l) dJ_t
       <= 1_(tau_l<T)(J_T-J_(tau_l)).

The hitting instant contributes no atom because J is continuous. Optional
conditioning at tau_l, followed by layer cake, proves
`E_S integral X dJ <= K E_S sup X` for nonnegative adapted cadlag X.
No unconditional count bound alone would prove this inequality.

The actual process `U_t=1+H_t+A(T-t)` has its nonnegative
supermartingale/optional interpretation on the original finite-mean
components. Conditional weak-L1 and integration of its tail give exactly

    E_S (sup_(S<=t<=T) U_t)^a <= U_S^a/(1-a),  0<a<1.

The same conditional statement follows by localization when H_S is only
finite almost surely. The argument does not assert a finite first moment
of the running supremum. Taking X=U^a proves DSP's power-weighted clock.

## 5. The power receiving debit and entrance distortion

With x=1+h, y=1+h', r=y/x,

    D_a=x^a(1-a+a r-r^a).

Young's inequality `r^a <= (a/2)r+C'_a` yields
`a x^(a-1) h' <= 2D_a+C_a x^a`. All receiving heights are allowed;
there is no restriction to moderate marks. The selected debit is bounded
by the complete original concavity debit. Its other term is precisely
the power-weighted base clock already paid in Section 4.

The actual concavity formula can be applied first to phi_a(H_M), with
`H_M=MH/(M+H)`, and then passed by Fatou in nonnegative jump debits.
Its derivative is at most a, so the source cost is at most `a A(T-S)`.
This verifies every term of DSP S11. Finite entrance a-moment makes its
total receiving integral integrable and gives the potential S12.

On a fixed strip its bound is `C(1+H_t)^a+C`. For each fixed eta and
delta>0, the elementary sublinear estimate
`eta C(1+h)^a <= delta h+C_delta` proves S16. Constants may depend on
eta and delta, as stated. Neither the potential nor this comparison is
source-free.

## 6. The exact limits of the result

Both proofs require the actual full conservative physical law on the
declared strip. Stopping a velocity at an exit destroys the lower stable
row needed by TPD. A valid full extension with separately retained exit
terms, or a separately proved stopped bound, is still required when only
a native pre-exit law is available.

For an output-indexed family, parameterwise conditional potentials and
Tonelli are legitimate on the standard canonical spaces in use. No
uniform exceptional-set assertion for every uncountable output is needed.
The resulting weighted observation is generally not a convolution, and
these arguments provide no derivatives of its height in output space.

Most importantly, the clock and height payment do not lower-bound the
selected rate under a rare observer posterior. They do not equalize two
separate tangent-source weights. Every factor
`j(V) [-g'(Hbar)] phi'(H)` remains in an actual source comparison.
The targets state these remaining obligations explicitly. Within this
precise scope, no gap was found.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
