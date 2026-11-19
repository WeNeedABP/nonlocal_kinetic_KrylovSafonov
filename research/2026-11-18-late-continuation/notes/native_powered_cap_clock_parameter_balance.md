# Exact parameter balance for a powered-cap age-clock certificate

Date: 2026-11-18 UTC. Author: `/root/native_current`.
Identifier: **NCB31**, version 1.
Status: proved obstruction to the specified available receipt
certificate; independent audit requested. This is not a lower bound
on actual cap losses, a general observer obstruction, or a target
counterexample.

## 1. Exact inherited method and three dimensionless parameters

Use NFC31 v1 `56d129073524b79e267918b34ce2af341689fe97`,
NSG31 v1 `5d8a6aeeaa2817bcc368e81c5416fb669339b3a2`,
NHP31 v1 `84d21297422aea14c95130d3bc3b3b9f8bd3bbb9`, and
QHC31 v3 `74f6a9b538c5a9d186131d20dc2ddbe329e92b85`.
The full relevant proofs were read. NSG supplies a finite ordinary
clock only in its stated sigma>1 super-Gaussian regime; nothing below
extends that existence theorem to sigma<=1.

Let

    h=exp(-theta F/alpha),
    a=(1+eta)^(-1),       0<eta<1,
    z=n log(1+eta),       c=n theta,
    L=log(1+eta)/theta=z/c.                              (NCB1)

The actual h-cap is exactly the fold cap `F>=alpha L`. Its literal
powered receiver is at most `a^n=exp(-z)`, including a jump
undershoot. The nonnegative fold's maximal inequality gives the
AVAILABLE bound

    D_cap^(h^n) <= exp(-z) min(1,C_H/L)+o_j(1).          (NCB2)

This bound may be wasteful. The actual cap probability can be smaller
than C_H/L and its actual powered receiver can be smaller than a^n.
No reverse inequality for either actual quantity is used below.

The initial powered feature is `exp(-c F/alpha)`. Its coarse lower
mass estimate depends on c, typically through a factor `exp(-C_H c)`
on a fixed tight core. Thus large n does not come without a coarse
price if c grows. This cost cannot be omitted when comparing very
small receiving errors with a very small coarse overlap.

## 2. Normalize the real integrating factor before horizon averaging

Let H be a fixed upper bound for every observation age, let
`x=log(H/r_f)`, and normalize the integrating factor as

                         ((T-t)/H)^(-gamma).

This retains the factor H^gamma that is otherwise easy to lose.
For gamma>1, integrating this weight over all possible ages gives

    A_gamma(r_f,H)
       = H [exp((gamma-1)x)-1]/(gamma-1).                (NCB3)

At gamma=1 the value is Hx. For gamma<1 it is at most H/(1-gamma).
These are genuine horizon integrals, not a worst-floor power times
the full mass.

On a fixed positive-length terminal interval J, the operator norm
of this averaging map on positive arbitrary receiving measures is
bounded above by NCB3. It is also asymptotic to NCB3 in the regimes
used below: place a unit receipt at an interior time of J, so the
available age range is `[r_f,b]` for a fixed b>0. The exact integral
is

    H [exp((gamma-1)x)-(H/b)^(gamma-1)]/(gamma-1).

When x tends to infinity and gamma-1 is bounded below positively,
the second term is negligible. Constants from a bounded positive
horizon interval therefore do not remove the exponential factor.

The certificate obtained by combining the available mass bound with
this positive-measure operator norm is, up to structural factors,

    U_cap=exp(-z) min(1,C_H/L) A_gamma(r_f,H).             (NCB4)

The statement that this certificate fails to vanish is a statement
about NCB4. It is NOT a claim that the true weighted receiving loss
is bounded below by NCB4.

## 3. The fine classifier constrains L for a fixed observer family

Keep the radial profile, covariance shape and overall amplitude fixed,
or in a family with uniform fine-geometry constants. Live opposite
original tags, after the genuine own-branch stop, are separated at
least by `rho=exp(-4L-C_s)`. The standardized noise must fit inside
that separation to use the SFC/NSG central-noise classifier.

For a fixed positive standardized noise cutoff, even this necessary
geometric prerequisite gives

                    L <= C_1(1+x).                     (NCB5)

Using an increasing cutoff to make the super-Gaussian tail vanish
only strengthens the requirement. In the usual small-age normalization,
the sharper form is `4L <= x/sigma-C_2-log R_noise`.

NCB5 is expressly a FIXED or uniformly controlled observer-family
statement. An arbitrarily shrinking covariance amplitude changes
its additive constant. QHC's uniformity over covariance shapes does
not by itself make NCB5 uniform over all such changing amplitudes.

## 4. A vanishing powered cap and a vanishing floor cannot be paid by NCB4

For a fixed admissible power-profile exponent, or a bounded range of
such exponents, QHC gives positive constants b_0,B_0 with

                       gamma >= b_0 z-B_0.             (NCB6)

Its constants are uniform over covariance shapes and scalar physical
amplitudes. Suppose now that

    z_n -> infinity,       x_n -> infinity,
    L_n <= C_1(1+x_n),

and use the available worst-receiver/Markov certificate NCB4.
Then

                         U_cap,n -> infinity.          (NCB7)

Indeed `min(1,C_H/L)>=c_H/(1+L)`. Equations NCB3--6 give, for
large n,

    log U_cap,n >= -z_n+(gamma_n-1)x_n
                  -log(1+L_n)-log(gamma_n-1)-C.

The expression is eventually increasing in gamma_n at fixed x_n.
Using NCB6, its positive leading term is at least a fixed multiple
of z_n x_n, while the negative terms have size z_n and logarithmic
size. Since both z_n and x_n diverge, the right side tends to infinity.
Equivalently, first absorb log(gamma_n-1) into half of its positive
linear term and then use `L_n<=C_1(1+x_n)`.

Thus QHC's shrinking-slack/high-power plan cannot repair the old cap
ledger by NCB2 plus the ordinary clock when the observation floor
also tends to zero in this fixed fine-geometry family. A slow alpha
diagonal does not change NCB4: its native cap bound has no vanishing
alpha factor after division by the cap height alpha L.

This does not exclude a new actual receiver estimate exploiting jump
undershoots, a stronger cap-probability estimate, shared-output native
constraints, or a different functional. QHC's qualitative extension
to every fixed convex radial profile need not give the LINEAR bound
NCB6; the present quantitative conclusion uses that linear bound.

## 5. Fixed-power regimes and the exact integrability threshold

For fixed n and eta, z is fixed. To make the available cap probability
vanish one may take theta down to zero, so L tends to infinity and
c=n theta tends to zero. The fixed-observer fine geometry then forces
x to infinity with `L<=C_1(1+x)`.

- If gamma<1 is fixed, the horizon operator is bounded and NCB2 is
  O(1/L). This receipt payment is compatible with the super-Gaussian
  fine tail and a sufficiently small native alpha. It is the valid
  conditional regime already stated by NSG; gamma<1 is not proved.
- If gamma=1 is fixed, NCB4 is of order `exp(-z) x/L` and cannot be
  certified to vanish from these bounds. It may be a small FIXED
  number for particular constants, so this is not a blanket
  impossibility of paying a prescribed coarse gap.
- If gamma>1 is fixed, NCB4 diverges along this fine geometry. The
  vanishing unweighted cap probability alone does not pay the clock.

The actual own-branch receipt has an O(alpha) bound, unlike the native
cap probability in NCB2. With all stage parameters fixed first, a
sufficiently small alpha on a slow diagonal can pay that branch
factor even after a finite integrating factor. Original-box receivers
are handled in the original j-first passage. Neither fact removes
the special cap obstruction in NCB4.

## 6. What a changed-amplitude escape would still need to prove

If the observer amplitude s_n shrinks, the fine requirement becomes
schematically

    4L_n <= x_n/sigma-log s_n-C-log R_noise,n.

Then NCB5 is no longer uniform. In particular keeping x_n fixed while
shrinking s_n lies outside NCB7. It is not ruled out merely because
gamma_n diverges.

Such a route must compare all three REAL quantities at the same stage:

    exp(gamma_n x_n) E_fine,n,
    exp(-z_n) min(1,C_H/L_n) A_(gamma_n)(r_f,n,H),
    the actual powered coarse overlap E_coarse,n.

For a fixed-shape super-Gaussian, the available fine tail is of the
form `C exp[-c(rho_n/(s_n r_f,n^(1/sigma)))^p]`; a small amplitude
also shrinks the coarse overlap between separated tagged cores.
Its lower bound and the `exp(-C_H c_n)` feature cost must be retained.
QHC supplies a necessary lower bound on gamma, not a matching upper
bound or a favorable coarse/fine comparison. No feasible or impossible
general changed-amplitude schedule is asserted here.

The result is therefore a precise failure of the presently available
fixed-family cap-clock certificate, together with the remaining
parameter obligations for other families. It does not constrain the
law-averaged PES/NLA signed current, which retains shared actual
receivers instead of independent scalar minimizers.
