# An evenized solution-color transform with original-energy path-law cost

Date: 2026-10-26. Author: `/root/fresh_target_attack/parabolic_fiber`.
Status: complete auxiliary candidate, author reconstructed; whole review requested.

The parent proposed evenizing a solution Doob transform after the ordinary
transform was seen to destroy increment-evenness. This note proves that the
repair is possible with a quadratic relative-entropy cost paid by the ORIGINAL
solution energy. A clipped version retains fixed ellipticity constants and
compares the unregularized terminal solution color against a genuine even-kernel
law, uniformly over bounded path functionals. It does not bound OCS's spatial
posterior loss or resolve the Holder target.

Complete local inputs read: SR0/SR8 in `shell_response_20261026.md`, OCS1--5 in
`original_color_spatial_smoothing_20261026.md`, and SWO1--4 in
`solution_weighted_random_occupation_20261026.md`. They motivate the interface;
none of their Fourier or occupation estimates is a proof input below. The
stochastic changes of measure and estimates are proved here for the stated
existing stopped process. No new rough martingale-problem existence theorem
is assumed.

## ECT1. Actual process, solution color, and the existence scope

Let P be an existing actual kinetic law up to a stopping time zeta<=T.
Its velocity is a pure-jump semimartingale with increment-even predictable
compensator K_s(w)dw ds, zero symmetric-truncation velocity drift, and

    lambda |w|^(-d-sigma) <= K_s(w) <= Lambda |w|^(-d-sigma).

Its spatial path has the original exact transport, with either fixed sign.
Let C_s=F(s,Z_s) be a bounded classical solution color in [0,1], evaluated
along this same actual law, with

    dC_s=-h_s ds+dM_s,
    Delta_w C_s=F(s,X_(s-),V_(s-)+w)-C_(s-),
    d<M>_s=Gamma_s ds,
    Gamma_s=integral |Delta_w C_s|^2 K_s(w)dw.              (ECT1.1)

All stopped identities retain the actual triggering state, including its
color. In particular a velocity jump across an exit or color threshold
has its actual postjump color, rather than a fictitious zero value.

For existence of each density process used below, assume the admitted
compact classical stopping scope: before zeta, the time, position and
base velocity lie in a fixed compact interior region; F has a deterministic
finite local velocity C1 bound on a neighborhood of that region and is
globally bounded. Then Gamma_s<=M_F before zeta for some finite deterministic
M_F. Indeed small increments use the local Lipschitz bound and
integral_(|w|<r) |w|^2 |w|^(-d-sigma)dw<infinity; larger increments use
|Delta F|<=1 and the finite stable tail. M_F need not be structural and
does not enter the final comparison constants.

Assume also a deterministic bound

    integral_0^zeta |h_s|ds <= B.                           (ECT1.2)

For the target bounded-source case one can take B=T||h||_infinity.
Alternatively stop the original energy clock and source-variation clock
at deterministic finite budgets. This supplies the same existence arguments
on that additionally stopped interval. Mere finite EXPECTED energy, without
this localization or another martingale criterion, is not asserted to make
a stochastic exponential a true martingale.

## ECT2. Even and odd color increments

At each prestate put

    a_s(w)=[Delta_w C_s+Delta_(-w) C_s]/2,
    o_s(w)=[Delta_w C_s-Delta_(-w) C_s]/2,
    Gamma_e=integral a_s(w)^2 K_s(w)dw,
    Gamma_o=integral o_s(w)^2 K_s(w)dw.

The two increments are respectively even and odd. By evenness of K and
Cauchy--Schwarz to justify the cross integral,

    Gamma=Gamma_e+Gamma_o.                                 (ECT2.1)

This is a prestate identity for the full original kernel, including its
stable floor. It does not integrate by parts in the base velocity.

For u=epsilon+C with fixed epsilon>0, the usual color ratio and its
arithmetic evenization are

    r_h(w)=(epsilon+C^+(w))/u=1+(a(w)+o(w))/u,
    r_a(w)=[2epsilon+C^+(w)+C^-(w)]/(2u)=1+a(w)/u. (ECT2.2)

Here C^+(w),C^-(w) denote the actual candidate postjump colors at +/-w.
Both ratios lie between epsilon/(epsilon+1) and its reciprocal; r_a is
even, whereas r_h generally is not. Precisely,

    integral |r_h-r_a|^2 K dw=Gamma_o/u^2,
    integral |r_a-1|^2 K dw=Gamma_e/u^2.                    (ECT2.3)

Changing the actual compensator from K to r_a K retains zero symmetric
velocity drift. In the canonical truncation formula the drift correction
is integral_(|w|<=1) w(r_a-1)Kdw=0. This integral is absolutely
convergent under the stated local classical bounds (and also by a
Cauchy--Schwarz estimate against integral |w|^2 K).

The actual color under the evenized law has drift

    -h + integral Delta_w C (r_a-1)Kdw
       =-h+Gamma_e/u.                                    (ECT2.4)

Thus evenization has an exact nonnegative color bias. It does not make
F solve the original PDE under the changed law. The ordinary Doob ratio
has bias Gamma/u and generally introduces a nonzero velocity drift.

## ECT3. Fixed-class clipping for the unregularized color

Fix 0<eta<p<=1 and suppose first C_0=p is deterministic. Stop at

    rho=zeta wedge inf{s>=0:C_s<=eta}.

Before rho, C_(s-)>eta, apart from immaterial endpoint conventions for
dt-integrals. A threshold-crossing jump may have C_rho=0. It is retained.
Use the original stopped jump measure, with its predictable multiplier
1_(s<=rho), throughout. Define, before this stop,

    r_h(w)=C^+(w)/C,
    r_a(w)=[C^+(w)+C^-(w)]/(2C)=1+a(w)/C,
    r_e(w)=projection_[1/2,2](r_a(w)).                     (ECT3.1)

Set all ratios to one after rho if the underlying path is continued.
The clipped even ratio satisfies

    r_e(-w)=r_e(w),          1/2<=r_e<=2.                  (ECT3.2)

The corresponding changed law therefore has an increment-even kernel
between (lambda/2)|w|^(-d-sigma) and 2Lambda|w|^(-d-sigma) before
the stop, and still has zero symmetric-truncation velocity drift.
These ellipticity constants are independent of eta.

Orthogonality gives a useful exact estimate. Write e=r_a-r_e, an even
function. Since projection onto [1/2,2] fixes 1,

    |e|<=|r_a-1|=|a|/C,
    r_h-r_e=o/C+e.

The odd-even cross integral vanishes, whence

    integral |r_h-r_e|^2 Kdw <= Gamma/C^2,
    integral |r_e-1|^2 Kdw <= Gamma_e/C^2.                 (ECT3.3)

The exact color drift under the clipped law is -h+D_e, where

    D_e=integral a(w)[r_e(w)-1]Kdw,
    0<=D_e<=Gamma_e/C.                                    (ECT3.4)

The first inequality uses that clipping around an interval containing 1
preserves the sign of r_a-1; the second uses |r_e-1|<=|a|/C.

## ECT4. Genuine density processes and quadratic relative entropy

Write E=E_P integral_0^rho Gamma_s ds and
S=E_P integral_0^rho |h_s|ds. The ordinary color-transform density is

    Z_h(t)=(C_(t wedge rho)/p) exp(A_t),
    A_t=integral_0^(t wedge rho) h_s/C_(s-) ds.             (ECT4.1)

Product Ito gives dZ_h=Z_(h,-) dM/C_-, so its jump multiplier is
r_h, including a possible zero multiplier at a threshold jump. It is
a nonnegative local martingale bounded by exp(B/eta)/p, hence a true
martingale of mean one. Let Q_h have terminal density Z_h(T).

Let Z_e be the stochastic exponential with jump multiplier r_e and
compensated jump driver integral(r_e-1)(N-Kdw ds), stopped at rho.
It is strictly positive. Equations ECT1 and ECT3 give a deterministic
finite bound on integral_0^rho integral(r_e-1)^2Kdw ds, so Z_e is a
true martingale. For completeness, after ordinary localization the
identity for Z_e^2 factors it into the positive stochastic exponential
with jump multiplier r_e^2 and exp(integral(r_e-1)^2K). The latter
factor is deterministically bounded. Uniform L2 bounds for the localized
Z_e follow, proving uniform integrability and expectation one. Let Q_e
have terminal density Z_e(T).

Under Q_e, jump Girsanov gives the compensator r_eK, no continuous
martingale part is added, and the drift correction is zero by evenness.
Thus Q_e is an actual law with the stated fixed-class characteristics;
it was constructed from P, not substituted without a likelihood payment.
The pathwise stopping rule rho is used under both changed laws.

Since Q_h is absolutely continuous with respect to Q_e, the jump
likelihood identity gives

    D(Q_h || Q_e)
      =E_Qh integral_0^rho integral
          [r_h log(r_h/r_e)-r_h+r_e]Kdw ds.                (ECT4.2)

Here 0 log 0=0. The formula includes threshold jumps and uses the
entire stopped filtration, so data processing only improves it after
passing to the state-path law. All likelihood integrals are justified
by localization and the deterministic bounds above. For x>=0,y>0,

    x log(x/y)-x+y <= (x-y)^2/y.

Using r_e>=1/2, ECT3.3, and the predictable density
Z_(h,s-)=C_(s-)*exp(A_s)/p before rho yields

    D(Q_h || Q_e)
      <=2 E_Qh integral_0^rho Gamma_s/C_(s-)^2 ds
      <=[2 exp(B/eta)/(p eta)] E.                         (ECT4.3)

In particular the right side uses ORIGINAL P-energy, not an unproved
energy estimate along Q_e. The same proof for ECT2's positive
regularization compares Q_h to Q_a using only Gamma_o in the numerator
and its stated positive lower bounds; ECT2.3 identifies the exact
odd-increment cost of restoring evenness in that case.

## ECT5. Terminal-color comparison for every bounded path functional

For any measurable functional G of the stopped history with |G|<=1,
Pinsker in the convention sup_(|G|<=1)|E_Qh G-E_Qe G|<=sqrt(2D)
and ECT4.1 give

    |E_P[C_rho G]-p E_Qe G|
      <=2 exp(B/(2eta)) sqrt(p E/eta)
                     +[exp(B/eta)/eta] S.                (ECT5.1)

Indeed the difference between E_P[C_rho G] and p E_Qh G is at most
E_P[C_rho |exp(A_T)-1|], bounded by exp(B/eta)S/eta.
When h=0 the source term vanishes exactly and the color measure has
total mass p. This is a path-law comparison; no Fourier transform,
conditional density, or particular receiving test is used.

The same comparison holds for a random initial prior with C_0>eta
almost surely. Put p=E_P C_0 and give BOTH changed laws initial density
C_0/p relative to P's initial prior. The dynamic likelihoods are as
above, and the conditional density for Q_h remains C_s exp(A_s)/p.
The initial relative entropy between Q_h and Q_e is then zero, so
ECT4.3--ECT5.1 are unchanged. This initial tilt must not be omitted.

## ECT6. What this does and does not repair

The ordinary Doob transform of an actual solution does not remain in
the increment-even class. ECT4--5 repair precisely that failure: a
genuine even-kernel law with fixed ellipticity constants represents the
stopped positive solution-color measure, with source error and a
quadratic path relative-entropy cost controlled by original Gamma.

The comparison retains a color-threshold stop. Removing it requires
an actual estimate of its probability, not silently dropping the stop.
For example, on the stopped interval the nonnegative gap 1-C and
optional stopping give

    P{the color threshold is reached by zeta}
       <=[1-p+S]/(1-eta),                                (ECT6.1)

provided that event includes only paths whose retained stopped color is
at most eta. This is useful for an initially near-one color; it does not
make a general threshold exit small. The corresponding low color can
be treated by replacing C with 1-C and h with -h.

Most importantly, Q_e has changed coefficients. It is not the SAME
original population in OCS, and no upper bound for its spatial posterior
loss has been proved here. Applying SR0 to Q_e gives another legitimate
modewise estimate, but that alone does not control the quotient in OCS.
The new output is the all-path-functionals comparison ECT5.1 and the
exact even/odd energy decomposition, not a claim of spatial smoothing
or full-target closure.
