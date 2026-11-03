# The exact cutoff estimate that would transfer, and its unavoidable floor

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: elementary checked reduction and constant-row countertest. Neither
the required cutoff estimate nor the unrestricted target is proved here.

This note follows `alternative_three_jump_cutoff_minorization.md` (TJM).
Its purpose is to formulate a mathematically correct next theorem for that
route, rather than asking a false uniform Holder estimate of finite activity.

## CHT1. Every fixed finite cutoff retains arbitrarily fine classical oscillations

Fix any `epsilon>0`, `0<sigma<2`, `d>=1`, and `lambda>0`, and set

    k_epsilon(w)=lambda |w|^(-d-sigma) 1_(|w|>=epsilon),
    q_epsilon=integral k_epsilon(w)dw
             =lambda |S^(d-1)| epsilon^(-sigma)/sigma.

For each positive integer `n`, define

    psi_epsilon(n)=integral [1-cos(n w_1)] k_epsilon(w)dw,
    f_n(t,x,v)=exp[-t psi_epsilon(n)] cos(n v_1).

These are globally bounded smooth classical solutions of

    partial_t f_n+v.grad_x f_n=L_(k_epsilon) f_n,

with source zero, and `||f_n||_infinity<=1`. The integral defining
`psi_epsilon(n)` is finite because the cutoff kernel has finite total
mass. Substitution of the cosine proves the equation directly. Since
`k_epsilon` is integrable, its cosine transform tends to zero as
`n->infinity`, so `psi_epsilon(n)->q_epsilon`.

Fix one `t0 in (1/2,1)` and compare the admitted velocities `0` and
`(pi/n)e_1`. Their value gap is

    2 exp[-t0 psi_epsilon(n)] -> 2 exp[-t0 q_epsilon]>0.
                                                               (CHT1)

For EVERY positive exponent beta, their beta-Holder quotient diverges
like a positive constant times `n^beta`. Thus a uniform full Holder
estimate is FALSE for the finite-cutoff class, already at a constant
coefficient and source zero. TJM's minorant does not remove the remaining
no-jump atom or its arbitrarily fine initial oscillations.

In particular, any bound of the form

    |f(z)-f(z')| <= C N [distance(z,z')^beta+omega(epsilon)]

valid for this class must have

    C omega(epsilon) >= 2 exp[-t0 q_epsilon].            (CHT2)

This lower floor is exponentially small as epsilon decreases. A power
floor `epsilon^beta` is therefore consistent with the countertest; a
zero floor at a fixed epsilon is not. This is a counterexample ONLY to
the stronger cutoff estimate. The cutoff row fails the target's lower
bound for `|w|<epsilon`.

## CHT2. A uniform estimate with a vanishing cutoff floor is sufficient

Here is a precise sufficient theorem, labeled CONDITIONAL.
Fix the target parameters and a fixed interior compact `Omega` and
a slightly larger comparison region `Omega_plus`. Suppose there are
`beta>0`, `C<infinity`, and `omega(epsilon)->0` such that, for EVERY
admissible even row `K`, every sufficiently small epsilon, and every
bounded classical function `g` solving

    T g=L_(K 1_(|w|>=epsilon))g+h_epsilon

on `Omega_plus`, one has on `Omega`

    |g(z)-g(z')| <=
      C (||g||_infinity+||h_epsilon||_infinity)
        [|z-z'|^beta+omega(epsilon)].                  (CHT3)

All constants, including the choice of comparison regions and the
cutoff floor, must be independent of K, g, and epsilon. Essential source
norms are sufficient if the estimate has that convention.

Then the corresponding full-row Holder estimate holds on `Omega`.
Indeed, take ONE fixed classical full-row solution f and set exactly

    h_epsilon=h+(L_K-L_(K 1_(|w|>=epsilon)))f.

On the compact comparison region, for epsilon small enough that all
small-mark receivers stay in a fixed larger velocity compact, paired
Taylor expansion and evenness give

    ||h_epsilon-h||_infinity
       <=C_(d,sigma) Lambda epsilon^(2-sigma)
                              ||D_v^2 f||_(L-infinity(compact))
       ->0.                                           (CHT4)

No uniform Hessian bound over different solutions is asserted or needed
for THIS limit: apply the assumed uniform estimate first to that fixed
f for every epsilon, and then let epsilon tend to zero. Equation (CHT3)
gives

    |f(z)-f(z')| <=C (||f||_infinity+||h||_infinity)|z-z'|^beta.

The constants are uniform because those of (CHT3) were uniform. For the
open interior time interval approaching 1, apply the argument on compact
time caps `b<1` with the SAME constants, then let `b` increase to 1.
The sup-norm term is already bounded by the right-side norm. A structural
kinetic modulus in place of Euclidean distance likewise suffices after
the usual fixed-domain comparison of the two distances and adjustment
of the exponent.

The classical convention used here includes local continuous velocity
Hessians, as in ER/TJM. If a weaker classical convention is intended, the
only additional passage required is the actual uniform-on-compacts
convergence in (CHT4); it cannot be silently assumed.

## CHT3. What remains after the three-jump lemma

TJM proves one microscopic-scale overlap at time `epsilon^sigma`, for
phase boxes of velocity radius epsilon and position radius
`epsilon^(1+sigma)`. It does NOT prove (CHT3) on fixed interior regions
or on scales much larger than epsilon. Treating its constant as a fixed
macroscopic overlap after deleting the small jumps would omit both the
correct holding factor and the degeneration of its endpoint box.

Thus a meaningful next theorem is a cutoff-uniform estimate WITH a
vanishing floor such as (CHT3), proved using the full finite-cutoff
chronology on all scales. Its uniformity is the outstanding mathematical
obligation, not an implication of finite activity or the explicit local
Jacobian. CHT1 prevents replacing that obligation by a false pure Holder
claim for every fixed cutoff.

Proof dependencies: the cosine substitution, the elementary Fourier
vanishing property of an integrable kernel, and the paired Taylor bound.
No external regularity theorem or uninspected source is imported.
