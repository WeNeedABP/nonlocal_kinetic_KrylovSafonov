# The exact fidelity cost of suppressing a high-rate source channel

Date: 2026-11-03. Author: `/root/entropy_gate`.
Status: complete auxiliary calculation; independent audit requested.
This addresses the possible source-sensitive reopening of SD, rather than
repeating its diffusion limit. It identifies an estimate-level obstruction.
It is not a counterexample to the target or to a deterministic sharp physical
profile. The unrestricted target remains unchanged and unresolved.

## SSF1. A no-event likelihood and its optimal bounded-deficit bound

Let `N` be a rate-q Poisson counting process in the original filtration,
`T>0`, `A={N_T=0}`, and `B=qT`. The actual no-selected-event law is

    dQ/dP = exp(B) 1_A.

For every random variable `0<=D<=1` with `E_P D<=alpha`,

    E_Q D <= min(1, exp(B) alpha).                 (SSF1)

Both regimes are sharp among such deficits. For `alpha<=exp(-B)`, use
`D=alpha exp(B)1_A`; for larger alpha, use `D=1_A`. Thus no universal
replacement of `exp(B)` by a polynomial in B follows from boundedness and
the original first moment. The same likelihood with a predictable rate
bounded by q gives the upper bound in SSF1, though equality need not hold.

Relative entropy does not remove this restriction. Here
`H(Q|P)=B`, and for every `eta>0`, the variational inequality and convexity
of the exponential on `[0,1]` give

    eta E_Q D <= B+log E_P exp(eta D)
              <= B+log[1+alpha(exp(eta)-1)].       (SSF2)

Choosing `eta=log(1/alpha)` gives
`E_Q D<=(B+log 2)/log(1/alpha)`. This is a valid alternative bound, but
does not permit small Q deficit when B is much larger than `log(1/alpha)`.
The sharp examples above show why an entropy inequality cannot yield an
unconditional polynomial-amplification theorem here.

## SSF2. The loss persists with original martingale and receiver control

Set `alpha=exp(-qT)`, use the immutable anchor `I=0`, and define

    M_t = exp[-q(T-t)] 1_{N_t=0}.

This is the bounded nonnegative martingale
`E_P[1_A | F_t]`. It satisfies, exactly,

    M_0=alpha,
    E_P |M_t-I|=alpha  for every t,
    E_P [M]_T=alpha-alpha^2,
    M_tau=0  at the first selected jump tau<=T.    (SSF3)

Indeed, before the first jump `dM_t=qM_t dt`, and at that jump
`Delta M=-M_-`; hence

    dM_t = -M_(t-) (dN_t-q dt).

After the jump M vanishes. Every selected postjump receiver value is zero,
so its nonnegative receiver deficit from I is identically zero. This is
stronger than an `O(alpha)` selected receiver estimate. Nonetheless under Q

    M_t=exp[-q(T-t)],
    M_T=1,
    integral_0^T q M_t dt = 1-alpha.              (SSF4)

The removed selected channel has generator `L_J M=-qM` on its live branch.
Thus its exact new drift `-L_J M=qM` has total variation `1-alpha` under Q.
The prevalue part of the source, not a missed receiving value or bracket
term, carries the whole cost. A bound for selected receiving values alone
therefore cannot replace the ordinary-time term in FCT8 by a quantity
uniform in the removed rate.

This clock can be realized as a finite even channel inside an actual
constant full stable velocity process: select all marks in a symmetric
annulus, or independently mark a fixed finite even subkernel. The
remainder is independent and retains its stable floor after a sufficiently
small fixed fraction is selected. The displayed martingale is then a
functional of the selected-jump HISTORY. It has NOT been represented as
`U_alpha(t,X_t,V_t)` with the original sharp deterministic modulus. This
limitation is essential. SSF3--4 rules out a proposed improvement using
only the clock, nonnegativity, original martingale error/bracket, and
selected receiver error; it does not rule out an improvement using new
physical geometry of that original profile.

## SSF3. Consequence for SD's normalized diffusion comparison

SD3 uses a physical small-jump cutoff a and horizon h, with

    epsilon = h^(-1/2) a^(sigma/2),
    h a^(-sigma)=epsilon^(-2).

Its no-large-jump likelihood is bounded by
`M_epsilon=exp(C epsilon^(-2))`. Therefore the available ordinary-time
fidelity estimate for a suppressed law has coefficient at most

    E_Q |F_alpha-I| <= C M_epsilon alpha.          (SSF5)

The finite-channel martingale calculation in SSF2 shows that improving
this coefficient cannot be justified from source-clock information alone.
For a constant stable row the discarded rate has this same order, so the
normalization is not merely an artifact of an upper bound.

There is a second, separate resolution requirement. Suppose a sharp
same-time spatial profile obeys

    |F_alpha(x,v)-F_alpha(y,v)|
        <=exp(C0 alpha)|x-y|^(alpha/(1+sigma)).

Its epsilon_level-near-zero and near-one sets have separation at least

    r_level=[(1-2 epsilon_level)exp(-C0 alpha)]
                                              ^((1+sigma)/alpha).

Taking `epsilon_level=k alpha log(1/delta)` with a fixed small k gives
`r_level>=c delta^theta` for a fixed `0<theta<1`, within the sharp window
`alpha log(1/delta)<=c0`. A receiver classifier at spatial resolution delta
then has a source-error contribution bounded by

    C M_epsilon / log(1/delta).                   (SSF6)

Consequently this particular source-to-classifier argument needs

    log(1/delta) >> M_epsilon                     (SSF7)

to make that contribution small. Equivalently, the required resolution is
smaller than `exp[-C exp(C epsilon^(-2))]`, with constants depending on
the desired smallness. A fixed positive target error uses `>=` with a
sufficiently large structural constant in place of `>>`.

This is a requirement of the AVAILABLE bound, not a lower bound for the
actual classifier error. It cannot by itself prove the route impossible.
It explains precisely why an unspecified diffusion convergence modulus
does not pay the receiving-set enlargement once suppression fidelity is
included.

## SSF4. The same issue for all-subcoupling logarithmic separation

Let the original tagged occupation measures be `mu_0,mu_1`, and suppose
every positive same-time subcoupling gamma of them obeys

    integral log_+(1/|x-y|) dgamma <= C.

If a suppressed tagged occupation is dominated by
`tilde mu_i <= M_epsilon mu_i`, then every subcoupling `tilde gamma`
of the suppressed measures satisfies

    integral log_+(1/|x-y|) d tilde gamma
                                             <= C M_epsilon, (SSF8)

because `tilde gamma/M_epsilon` is an original subcoupling. Only one
factor of `M_epsilon` occurs; using two factors would overcharge the
change of law. Thus a paired mass m at distance at most delta is bounded
by `C M_epsilon/log(1/delta)`. This is exactly the same resolution
threshold as SSF6, now without a classifier or pointwise level-set argument.

For comparison with SD2.1, its finite-resolution error is
`(1+delta^(-1)) kappa(epsilon)`. Paying this error and the label error
using the above bounds requires a delta for which simultaneously

    kappa(epsilon) << delta,
    log(1/delta) >> exp(C epsilon^(-2)).           (SSF9)

In particular, a sufficient quantitative reopening would require a
correspondingly stronger convergence modulus, or an improvement of the
specific suppressed-law source/logarithmic bound. Ordinary polynomial
accuracy in epsilon cannot satisfy SSF9. SD supplies no rate for kappa,
so one must not claim that SSF9 is a theorem of impossibility for its
actual processes. It is the exact unpaid tradeoff in that proposed use
of SD and the inherited sharp-profile estimates.

## Supported conclusion

The favorable selected receiving trace, a nonnegative original martingale,
its `O(alpha)` bracket, and relative entropy of the conditioning do not
alone replace the exponential suppression cost by a polynomial one.
The full physical sharp profile remains an additional possible source of
structure. A successful reopening must use that structure to improve the
suppressed-law estimate or avoid suppression; simply combining SD's weak
diffusion approximation with the existing logarithmic separation leaves
SSF9 unpaid.

Sources reconstructed: `../../fixed_order_small_jump_diffusion_occupation_20261027a.md`,
SD1--4; `copy_fixed_channel_macro_observer_trace.md`, FCT1--3 and 6--7,
blob `5fc889c0851bc750b17e172711875405fe6205e5`; and SCL's
all-subcoupling logarithmic separation as recorded in NCT6,
`entropy_fixed_channel_natural_amplitude_trace.md`,
blob `ccb74621d6bad7c1998a9c923bbc422728656273`.
