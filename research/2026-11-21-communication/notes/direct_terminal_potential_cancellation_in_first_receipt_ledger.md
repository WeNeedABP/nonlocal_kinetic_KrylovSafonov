# TPC36 — Exact cancellation in the linear first-receipt ledger

21 November 2026. Author: `/root/direct_proof`.
**Scoped auxiliary proposition.** This records a precise limitation of
inserting TRP/DCP potentials into the already established ASH/LSH first-
receipt argument. It does not rule out the new nonlinear current or
native pair-source uses of those potentials.

## 1. Actual optional identity

On one actual legal law over `[a,T]`, let H be a nonnegative height with
upper source A. Let B>=0 have integrable actual total cost, and set

    P_t=E[int_t^T B_s ds | F_t],
    Hbar_t=H_t+eta P_t,       eta>=0.                       (C1)

Take the càdlàg class-D version of P. For every honest bounded stopping
time `a<=tau<=T`, including the independent actual marking enlargement,

    E[P_tau+int_a^tau B_s ds | F_a]=P_a.                  (C2)

This is optional sampling of the uniformly integrable martingale
`P_t+int_a^t B_s ds`. It keeps the actual stopping value on no-receipt
paths as well as on paths with a selected receipt.

The augmented source is at most `A-eta B`. Its linear stopped-height
estimate is

    E[Hbar_tau+eta int_a^tau B_s ds | F_a]
                           <=H_a+eta P_a+A E[tau-a|F_a]. (C3)

Substitution of C2 cancels EVERY potential term and gives exactly

    E[H_tau|F_a]<=H_a+A E[tau-a|F_a].                    (C4)

Thus the terminal potential by itself does not improve the original
linear first-moment budget. C3 and C4 are the same inequality once its
true entrance and receiver faces are retained. The proposition applies
also to a self-completed potential, using its true completed B.

## 2. A coupled receipt submeasure does not remove the unmatched face

For simplicity write expectations unconditionally on a finite-mean
component. Let nu be the full law at tau, including the no-receipt
stopping state, and let beta<=nu be any nonnegative receipt submeasure.
Assume all these measures retain the actual receiving potential value.
Using C3 as an upper bound for the nonnegative augmented receipt height
and then C2 yields only

    int H dbeta
       <=E H_a+A E(tau-a)+eta int P d(nu-beta).           (C5)

The unmatched last term is nonnegative. The original budget C4 already
gives the stronger bound `int H dbeta<=E H_a+A E(tau-a)`.
If beta=nu, the extra term vanishes and cancellation is exact.

For a two-colour source coupling, apply this separately to its two
dominated receipt marginals. Coupling their records does not turn either
unmatched potential into a negative source. Conditioning on a future
record also does not supply a new unweighted source estimate unless its
own actual optional/selection ledger is proved.

A new comparison involving P itself, or a nonlinear transform of Hbar,
can carry additional information. C5 excludes only the claimed gain
obtained by keeping `-eta B` while omitting its matching potential faces.

## 3. Exact comparison with LSH29 and ASH29

The complete source

`../../2026-11-18-morning-continuation/notes/native_one_dimensional_small_order_holder.md`,
blob **`5b3a20ebd10a09d3156d6537ac6a3980051d7b89`**,

was recovered and read in full. Its nonnegative original slacks R_i have
initial value zero and satisfy equation (2)'s own stopping budget

    E R_i(tau,Z_tau)<=C(1+Lambda) alpha H/sigma^2.          (C6)

The true first-receipt laws, with the stopping time H on no receipt,
dominate the common characteristic record measure in its equation (8).
The exact tail comparison is its equation (10):

    (lambda H/64) M^(-sigma)
                  alpha/[sigma(sigma^2+alpha)]
             <=C2(1+Lambda) alpha H/sigma^2.              (C7)

Applying C1--C5 to either R_i, or to R_i/alpha, leaves C6 unchanged.
Without an additional geometric/current estimate for the potential it
therefore leaves C7 unchanged. In particular the extra `1/sigma` in the
large-velocity temporal comparison is not amplified merely by replacing
the stopped slack with its terminal-potential augmentation.

The all-dimensional preparation/receipt source

`../../2026-11-18-morning-continuation/notes/root_all_dimension_small_order_original_holder.md`,
blob **`4cb588b3b00b872aac4c22cea02941683ebfabaa`**,

uses the same type of nonnegative own-receiver linear budget after its
preparation step. C2 applies to each of those actual stopped laws too.
It says nothing adverse about the validity of ASH's existing small-order
theorem; it only prevents an unsupported all-order extension of its
source-versus-tail comparison by this substitution.

CRS29, source
`a56c88127a535d4d32b707e2debaf25eb0fe9466`, already gives d=1 record L2
regularity and diffuse conditional physical receipt times at every
order and contrast. Those upper estimates do not alter the optional
identity C2 or make its unmatched source weights disappear.

## 4. Exact next use that remains open

The genuinely new input is a nonlinear source current such as BHC36, or
PMR36's actual independent-pair rate

    B>=j w(S)[S+L_native(X0,X1)].                         (C8)

Those terms were not present in the old scalar first-receipt moment
comparison. Using them with actual characteristic-record geometry and
all conditional mass/height costs is a separate mathematical task. No
claim about that task is implied by the cancellation proposition.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
