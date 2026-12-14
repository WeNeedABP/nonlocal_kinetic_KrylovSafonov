# Native polynomial support removes exponential base rarity on fixed compacts

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **NPR37**.
Status: proved actual-law compact estimates and a revised native field-stage
order. No complete current estimate or common spatial-overlap theorem is
asserted.

## 1. Exact inputs and the distinction needed here

The inherited polynomial phase-box theorem is PBO,
`../../2026-10-30-window/cutoff_polynomial_terminal_open_box_support.md`,
exact Git blob `5df855a7c457bcaa7dc56f69e56139f3951b4044`. Its complete
audit is `../../2026-10-30-window/scalar_audit_polynomial_terminal_support.md`,
`2f89684ef0f60cac547691faa456b064bbc3ffe0`. Both were read in full.
PBO concerns an already constructed conservative kinetic law with even
predictable full-stable row bounded above and below, zero symmetric
truncation drift, and no continuous velocity martingale. It allows
history-dependent rows. It proves polynomial mass of each prescribed
small phase box; it does not prove a transition density or a common
submeasure for two laws.

The native fields and actual source-law interfaces are GCP35,
`37236ccd745edc8334a58a80269949704ba4821a`, audited at
`04ac8f9f3e409dfe538f0b01737dd10fc2b86838`; DCC35,
`5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6`, audited at
`971f57c4998fad5e06cdca9f182b39d5b36fb543`; and NCF35,
`6e9d78fadc0ca0422e358a267e57f2a5f27a593c`, audited at
`e86f8b7ccf840c61fc87d7c53d02d7b594bcae86`.
The latter two complete sources were re-read for the parameter order.
Use UPF37 `5bd98ebc68f0fb89132bb2345ee0df2d3282945c`, DGI37
`332f359e6954bc7e5f8a635f168da36dcbecfbbf` with audit
`319abc5b9ed85fb877ac8f9a1a01f18ec5c65ecd`, and DGO37
`c16daeb7a41a0780877460d63329f5fbd17926dd` for the unweighted power sum
and its conditional closing criterion. VSL37
`2e9f66627ea66e4c359768e9340fdaa44491b746`, audited at
`a82520906316c53dc24b79808e63cf842ae925ea`, supplies an alternative
actual powered-cap source law; the support argument applies to that
law as well, with its own fixed row bounds.

The root proposed fixing the native classical field stage before p and
using the resulting actual-law polynomial base bounds. The exact coarse
factorization and the compact Laplace estimates below make that proposal
precise. The field stage may be fixed; later law annuli, lag parameters
and optimization errors still have their usual p-dependent order.

## 2. PBO uniformly for bounded target phases

Let the actual initial phases lie in a fixed compact set, let elapsed
time belong to a closed interval `[t_min,t_max]` with `t_min>0`, and let
the target phase range in a fixed compact set. PBO's proof gives constants
`c>0,Q>0,r_0>0`, uniform over these choices and over all admissible actual
rows, such that the actual marginal satisfies

    mu_t(B(z,r)) >= c r^Q,       0<r<=r_0.                 (N1)

A cohort of fixed positive mass can be used instead, multiplying c by
that mass. The constants may depend on the displayed time and phase
compacts and on the fixed ellipticity tuple. They do not depend on p or
on a stage's finite control-annulus rate.

Here is the only change needed from PBO's displayed target. After its
compact-prefix event, write the actual phase as `(x_0,v_0)`. In the final
short window of length h, prescribe target `(x_*,v_*)` and a waypoint Y
of sufficiently large fixed norm relative to all the phase compacts.
At nominal times `h/4,h/2,3h/4`, use impulses

    w_1=4(Y-x_0)/h-2v_0,
    w_2=4(x_*-2Y+x_0)/h+v_0-v_*,
    w_3=4(Y-x_*)/h+2v_*.                                 (N2)

The position at time h/2 is Y, the position at time 3h/4 is
`x_*-h v_*/4`, and the terminal phase is exactly `(x_*,v_*)`.
Each impulse has size comparable to `1/h`, uniformly in the target.
PBO's short time windows, small mark balls, even intensity tilt,
likelihood estimate and compensated small-jump maximal bound are
therefore unchanged. Its choice `h=eta r^sigma` fits inside every time
interval above after decreasing r_0. In the original normalization one
may retain its exponent

    Q=3[sigma(d+sigma+1)+d+1].                             (N3)

Ordinary kinetic scaling changes constants, not the polynomial nature
or the uniformity asserted in N1. Euclidean balls and the phase boxes in
PBO contain one another at fixed dimensional changes of radius. No
velocity confinement is imposed: the successful skeleton itself uses
velocities of size `r^(-sigma)`. In particular, N1 is compatible with
the full stable receiving tails and is not a killed-law statement.

## 3. The actual Gaussian base has no exponential small-p cost

Work on a fixed positive elapsed-time band as in section 2. A terminal
free-coordinate shear bounded together with its inverse on that band
only changes the constants in N1. Write the phase dimension as n=2d.
Let `mu_p` be any of the actual marginals above, normalized to mass one,
and let

    Gamma_p=p Sigma,       lambda_* I <= Sigma <= Lambda_* I,
    P_p=K_(p Sigma)*mu_p,       0<p<=p_0.                  (N4)

The matrix may depend on the physical time within a fixed closed
positive observer-age band. Its lower and upper constants are fixed
before p. For every fixed phase compact K, N1 with radius `sqrt(p)` and
the elementary Gaussian upper bound give

    c_K p^((Q-n)/2) <= P_p(y) <= C p^(-n/2), y in K.     (N5)

Indeed the kernel is at least `c p^(-n/2)` on that ball, and the actual
ball mass is at least `c_K p^(Q/2)`. Consequently

    sup_(y in K) |p log P_p(y)|
                          <= C_K p[1+|log p|],
    |p log(P_p(y+h)/P_p(y))|
                          <= C_K p[1+|log p|]             (N6)

whenever y and y+h belong to K. This is a uniform bound for the actual
base, even when the selected law varies with p. It excludes an
exponentially rare base phase pocket on a fixed compact at positive
elapsed time. It says nothing about arbitrary measurable sets, pointwise
densities of mu_p, or overlap of two original spatial marginals.

## 4. Fixed native fields give a quantitative colored Laplace principle

Fix the native classical cap fields before p. At a time in a compact
band let `0<=u<=1` be one such feature, with support in a fixed compact
and with `sup u>=u_*>0`. Uniformity in time is allowed if the same
support, lower maximum and fixed-stage first-derivative bounds hold.
The own-cohort feature-mass band gives such a lower maximum in the
applications. Fix c>=2 and set

    b(z)=-c log u(z), with b=+infinity where u=0,
    A_p(y)=K_(p Sigma)*(u^(c/p) mu_p)(y),
    I(y)=inf_z [b(z)+|y-z|_(Sigma^(-1))^2/2].              (N7)

For y in a fixed compact K, I is uniformly bounded above: use a point
where `u>=u_*`. Every minimizer is in a fixed compact and satisfies
`b<=C_K`, hence `u>=exp(-C_K/c)>0`. The fixed-stage bounded phase
gradient of u implies a uniform Lipschitz bound for b in a neighborhood
of all such minimizers. This uses only first phase derivatives; no
unavailable second spatial derivative is assumed.

The global upper bound is

    A_p(y)<=C p^(-n/2) exp[-I(y)/p].                       (N8)

For the lower bound, take a minimizer z_y and integrate over
`B(z_y,p)`. On that ball the cost in N7 exceeds its minimum by at most
`C_stage p`, while N1 gives actual mass at least `c_K p^Q`. Thus

    A_p(y)>=c_K p^(Q-n/2) exp[-I(y)/p-C_stage],
    sup_(y in K) |-p log A_p(y)-I(y)|
                          <= C_(stage,K) p[1+|log p|].    (N9)

Together with N6 this proves the precise same-law ratio estimate

    sup_(y in K) |p log(A_p/P_p)(y)+I(y)|
                          <= C_(stage,K) p[1+|log p|],
    sup_(y in K) |(A_p/P_p)^p(y)-exp[-I(y)]|
                          <= C_(stage,K) p[1+|log p|].    (N10)

The second follows because both logarithmic exponents are nonpositive.
The constants depend on this fixed native field stage; no uniform
modulus across classical approximations has been inferred. A merely
continuous fixed feature has the corresponding modulus-of-continuity
error in N9 instead.

For completeness, the passive backprojection
`J_p=K_(p Sigma)*[(A_p/P_p)^p]` converges to `exp(-I)` on compacts.
The boundedness of the bracket by one controls the Gaussian tail; the
local Lipschitz modulus of I gives the safe rate

    sup_K |J_p-exp(-I)| <= C_(stage,K)[sqrt(p)+p|log p|].   (N11)

No O(p) rate is asserted at a nondifferentiable infimum corner. In
particular, N10-N11 are compact function-value estimates, not a theorem
about full-stable generators or Euler backprojections with negative
powers.

## 5. A native classical field stage can precede p

The two-atom coarse face used in DGI/UPF has an exact factorization
that is stronger than demanding `k f_i/H ->0`. Let its actual own
features be `t_i=u_i(z_i)>0`, with the opposite feature zero, and let
the two positive masses be w_i, summing to one. With `K_i=K(y-z_i)`,

    P=w_0 K_0+w_1 K_1,
    N_p=sum_i t_i^c int P^(1-p)(w_i K_i)^p,
    U_c=sum_i w_i t_i^c.

Define

    G_i(p)=int P^(1-p)(w_i K_i)^p-w_i >=0.               (N12)

The sign holds pointwise after integration because `P>=w_i K_i`.
Therefore the genuine entrance gap satisfies

    Z_p=sum_i t_i^c G_i(p)
        >=min_i(t_i^c) Z_(unit,p).                       (N13)

The saturated affinity gap `Z_(unit,p)>=z_*(A)>0` is the exact DGI/UPF
coarse estimate for `Gamma=p Sigma`, uniformly for sufficiently small
p. If the own native entrance heights are at most M_0, Bernoulli's
inequality gives

    min_i t_i^c >= (1-M_0/H)^c >= 1-c M_0/H.             (N14)

Thus a fixed sufficiently accurate classical field stage, chosen after
c,A,H and the fine observer age but before p, preserves a fixed positive
coarse gap. The required own-height accuracy contains no factor 1/p.
The initial baseline defect likewise costs at most `c M_0/H`.

This order is consistent with the actual cap construction: DCC's cap
fields and structural source bound do not depend on k or p. NCF's
global native receiving geometry is exact after its literal classical
corrections, rather than an error subsequently multiplied by k. UPF's
fine floor is uniform in p under `p log H<=1`. Hence the native fields
may be fixed after c,A,H and the positive fine age. One then chooses p
and finally constructs the actual raw law with its required control
annuli, current-time lag, regularization and near-optimality tolerances.
Those later choices do not replace the fixed fields.

The statement concerns the precise coarse interface above. An
alternative entrance or law approximation must still verify its own
coarse comparison; N13 does not license replacing an arbitrary evolved
cohort by two atoms. For VSL the own-height and baseline constants are
those of its new source law, and c=2 alpha is fixed first.

## 6. Exact uses and the remaining contact/current transfer

N6 removes an exponential small-p BASE action on fixed compacts of an
actual history. N10 identifies the colored action with the fixed-field
quadratic infimum in N7, with a quantitative `p log(1/p)` error. These
facts do not apply to the p-dependent rare-center profiles of RCS37,
which use a fixed-scale phase pocket of exponentially small actual base
mass and a p-dependent exterior. Such profiles can be valid static
calibrations while failing the actual-history hypotheses of N1.

Three interfaces remain before using this in the complete current:

1. A compact function-value error does not control its paired stable
   small-mark integral. A quantitative contact or second-difference
   estimate is still needed near zero marks.
2. The amplified colored Euler weights and the true receiving powers
   must remain the original ones. N10 does not by itself justify a
   full-space saddle approximation for `K(R^(p-1))`, or replacement of
   the signed SMR paired means by their pointwise limiting values.
3. The complement of a fixed phase compact and arbitrarily large
   receiving marks retain their actual source/tail ledgers. Tightness
   alone cannot discard an amplified signed current there.

The positive elapsed-time restriction in N1 must also be retained if
one integrates from an entrance. No free initial boundary layer is
discarded here. Accordingly, this note proves a native restriction on
the difficult static configurations and a legitimate parameter order,
not the missing complete-current inequality in DGO37.
