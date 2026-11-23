# Independent audit of TEX36

21 November 2026 UTC. Reviewer: `/root/direct_proof`.
**Verdict: NO_GAP_FOUND in the declared conditional actual-pair scope.**

Reviewed complete candidate:
`../notes/current_time_weighted_exponential_pair_current_and_tail.md`,
blob **`d4ab011d23a6f9fe8e8893ca6329ef7d9f4fb67c`**.
No candidate edits were requested. This audit reconstructs the new
time-dependent exponential conjugate, its full-row lower bound, central
source payment, absolute far-tail estimate, and the scalar nonclosing
calibration. The actual pair, source potential, native carrier, and
hard-cap kernel results are explicit inputs.

For the native coefficient I also checked EGB36, v2 blob
`b8703617035141d548d25fde30cd7080bec2f708`: its E13 is precisely the
barrier used in T3, with metric
`d_0=|W|+|D|^(1/(1+sigma))`. Its E14 supplies the compatible common-u
spatial bound, within that note's actual receiving scope. This reconciles
the candidate's explicitly pending EGB provenance without enlarging its
legal carrier. EGB's independent audit is
`01be26a59271416528884441eb9237e9f55a4e75`.

## 1. Exact scalar conjugate and cancellation before integration

For fixed e>0, differentiating the scalar receiving expression gives
the unconstrained minimizer `Y=U+A_mark/e`. The boundary Y=0 applies
exactly when A_mark<-eU. Substitution gives T5. The inequality
`exp(x)-1>=x` then proves both lower bounds in T6, including the
boundary branch. The minimum is used only as a bound; it is not an
actual receiving-height choice.

The HHD lower log remainder has opposite linear terms at w and -w.
Adding the two `f>=A_mark` inequalities gives
`f(w)+f(-w)>=-2 c_h|w|^r`; adding the two scalar floors gives
`f(w)+f(-w)>=-2(1+eU)`. Taking the stronger bound proves T8.
This is a paired-mark argument. It does not bound the two individual
remainders by the minimum separately, and does not require a score
moment.

Evenness of the full original relative row permits this pairing. Radial
integration at `rho=[(1+eU)/c_h]^(1/r)` gives exactly
`C c_h^(sigma/r)(1+eU)^(1-sigma/r)`. Both radial pieces are finite
because r>sigma>0. With `c_h<=C h^(-r/sigma)` this is the claimed
`C h^(-1)(1+eU)^delta`, delta=1-sigma/r. No selected non-even channel
has been removed from the row, and all receiving excess remains
nonnegative. Symmetric truncation and Fatou handle the possibly
infinite positive part.

## 2. Time-dependent height weight and normalized current

The PKH normalized density is `exp(-eU)p(Z_h)/C_*`, bounded by one.
Its exact posterior entropy identity implies `E_Pi eU<=L-1`, and
concavity gives the stated delta-moment bound. The kinetic normalization
has exponent `q_kin=d(1+2/sigma)` and contributes `-q_kin D/h`.

Since `d tau/dt=1/h` and `e=tau^p`, differentiating only the explicit
weight gives

    partial_t g_h(U)|_U=-(p/(h tau)) eU g_h(U).

Thus the coefficient p/tau in the tau-current is exact. The physical
variation of U is counted separately and only once through T1. Its
source gives `-2A eD+eta D E_Pi[eB]`, with the signs in T13. Changing
coordinates from physical time to tau multiplies these terms and the
raw copy by h. This verifies T13, subject to the genuine product passage
and true faces already required by PKH and the candidate. It is not a
derivative of unrelated terminal potentials.

## 3. Parameter feasibility and actual central payment

For each 0<sigma<2 choose `max(0,1-sigma)<a<1`. Then the interval
`max(1,sigma)<r<min(2,sigma+a)` is nonempty, as is
`r/sigma-1<p<a/sigma`. These strict inequalities imply

    q=(p+a)/(1+sigma)>p,
    max(p,r/sigma)<p+1.

The increasing left side of T17 is asymptotic to `R^(1+sigma)log R`,
so its largest admissible radius has the T18 asymptotic. In particular
`R_eta/tau^p` tends to infinity. Its logarithm is O(log tau), hence T3
gives `S>=tau/(2sigma)` throughout the central region for all sufficiently
large tau. There `|W|/h^(1/sigma)<=R_eta` and
`|D|<=h^(1+1/sigma)R_eta`. The latter is within any fixed spatial gate
`|D|<=h^kappa`, kappa<1, and EGB's common-u spatial bound tends to
infinity there.

Inserting these facts in the actual source T2 and then T17 proves T19.
The factor two is sufficient to pay the positive raw copy on that same
central region. This step does not couple a new receiving law or presume
a lower bound on a selected posterior mass. An additional legal-space
gate can remove sources and is correctly left as a separate loss.

## 4. Absolute tail and its precise leading exponent

The native lower bound for S and U>=S give
`exp(-tau^p U)<=exp[-tau^(p+1)/sigma+C tau^p](1+R)^(tau^p)`.
Combining this with PKH's global pointwise density upper bound proves
T20, even where the native lower bound is negative.

For all R>=R_eta, `tau^p/R` tends uniformly to zero. Therefore
`tau^p log(1+R)+log F(R)` is absorbed by half the negative
`c R log(2+R)` exponent. Multiplication by the actual source mass M
then gives the first line of T21. The radius asymptotic yields

    R_eta log(2+R_eta)
       asymp_eta tau^q (log tau)^(sigma/(1+sigma)).

Since q>p, it also absorbs the positive `C tau^p` term. This proves
the stated second line. The estimate is an **absolute** bound on the
tail current. It supplies no bound after division by the actual D.
The spatial-gate complement lies in that tail for large tau, whereas
an unrelated legal-space loss need not do so.

Optimizing the global factor in T20 uses only
`sup_R[tau^p log(1+R)-c R log(2+R)]<=C tau^p log(2+tau)`.
Consequently T23 retains exactly the same leading coefficient 1/sigma
as the absolute tail. No sharper coarse estimate is inferred from it.

## 5. No-tail comparison and the actual fast branch

If the forcing and all negative faces were absent, positivity of D
would yield T24. For `Y=L^(1-delta)`, its differential inequality is

    Y' <= (1-delta)p Y/tau+C.

Integration gives the growth stated in the candidate, with a logarithmic
factor at equality. Its largest polynomial power is strictly below
p+1 by T14, contradicting the native fine upper bound for D. This
conditional calculation is correct.

For the proved inequality, however,
`D_*=M exp[-2 tau^(p+1)/sigma]` has logarithm L of order tau^(p+1),
while its derivative has magnitude only a polynomial times D_*.
The absolute tail divided by D_* diverges because
`q=(p+a)/(1+sigma)<p+1`. Thus the negative forcing dominates and this
positive scalar function satisfies T22 for large tau. It also satisfies
T23. This verifies the stated obstruction to dropping the tail, without
constructing a kinetic process or refuting the target.

The genuine remaining obligation is the one identified in the note:
pay that tail using the same actual receiving/source chronology, bound
it relative to the same D, or compare its full weighted cost to a
proved coarse value for the same potential and parameters. Increasing
eta changes the potential and its entrance weight, so it is not a
free tail adjustment. This audit establishes the conditional estimates
and their stated limitation, not unrestricted Holder regularity.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
