# Two forecast slices: the exact switching receipt and a focus common component

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: auxiliary identities and conditional marked-law communication.
Independent audit pending. No ordinary-time receiver estimate follows
from a terminal atom in time.

Inputs: fractional-envelope note
`mollification_fractional_forecast_penalty.md`,
blob `8656e692efbd152d4abcb2d2dcd347924ab1819a`; corrected actual-law
marking argument in `mollification_relative_contact_cost_and_forecast_coupling.md`,
blob `8ebc03104910a8c68a63de8f35724282b884df74`; exact signed source
ledger in `mollification_signed_receiving_reserve.md`,
blob `774e33e3670ecbee2902ff20880690c24b0da0e0`.

## 1. A focus change is not free at the same physical state

At one fixed physical time, write

    F_c(y)=inf_(a,v) [g(a-cv,v)+|y-a|^2/(2delta)
                                             +b|v-v0|^p].     (F1)

The original g, delta, b, p and velocity anchor v0 are unchanged.
Let (a*,v*) be a contact at y, and let `e=y-a*`.
For a physical phase (X,V), its old and new forecasts are

    y=X+cV,     y'=X+(c+Delta c)V=y+Delta c V.

Use `(a*+Delta c v*,v*)` as a competitor at y' for F_(c+Delta c).
Its original point `(a*-cv*,v*)` is EXACTLY the old contact, but the
quadratic output offset is `e+Delta c(V-v*)`. Hence

    F_(c+Delta c)(y')-F_c(y)
      <=[2 Delta c e dot(V-v*)+(Delta c)^2|V-v*|^2]/(2delta).
                                                               (F2)

Reversing the two contacts yields the analogous lower bound with
the NEW contact and new offset. Thus a second forecast projection
does not preserve the source height unless this genuine switching
receipt is paid. No original PDE has been used in (F2).

If `F_c(y)<=h`, then `|e|<=sqrt(2delta h)` and
`|v*-v0|<=(h/b)^(1/p)`. On the actual velocity gate `|V-v0|<=R`,
(F2) is bounded above by

    |Delta c| sqrt(2h/delta)[R+(h/b)^(1/p)]
     +(Delta c)^2[R+(h/b)^(1/p)]^2/(2delta).           (F3)

The gate is a restriction of the actual law; an unconditional use
must separately retain its complement and any true exit value.
In particular, a quadratic V moment cannot be assumed for a stable
row of order below two.

For comparison, the deterministic anchor translation
`y -> y+Delta c v0` gives the same formula with V replaced by v0.
This can be estimated entirely by the contact penalty, but it is not
the physical new forecast unless the actual V equals v0. Substituting
it into a two-slice communication law would change the observable.

## 2. Two close projections do determine a phase point

For two ORIGINAL points `(x,v)` and `(x',v')` at the same physical
time, put `Delta Y_j=x-x'+c_j(v-v')`, with `c_1!=c_2`. If both
projections have norm at most eta, then

    |v-v'|<=2eta/|c_1-c_2|,
    |x-x'|<=eta+2|c_1|eta/|c_1-c_2|.                 (F4)

Thus two forecasts could provide the missing phase comparison.
However (F4) concerns the SAME two original points in both slices.
Selecting independent new minimizing contacts at the second slice
does not preserve that premise. Equations (F2)--(F3) are the explicit
price of retaining the same original contact on a real physical path.

## 3. One common forecast family gives an original-position common part at its focus

Fix a small physical horizon T and take `c(t)=T-t` on `[0,T]`.
Assume a specified conservative consistent strong Markov family for
Y with Y-jump density

    q(t,y,eta/c(t)) c(t)^sigma |eta|^(-d-sigma),
    ell<=q<=upper,       q(t,y,w)=q(t,y,-w),           (F5)

for `t<T`, and its canonical kinetic lift. The value of the row at
the single deterministic time T is immaterial to dt characteristics.
This premise is the SAME forecast-family requirement as in the
corrected marking note, not a consequence of an arbitrary full-phase
Markov selection under possible nonuniqueness.

Take initial phase points in a fixed compact. Their initial forecasts
`x+Tv` lie in a fixed compact uniformly for `0<T<=1`. Choose a fixed
forecast gate and reset density r as in the corrected note. During
`0<=s<=T/2`, the lower Y-jump density in (F5) is at least

    ell (T/2)^sigma |eta|^(-d-sigma).

Therefore the ACTUAL jumps can be independently marked as positive
resets with channel

    kappa T^sigma 1_gate(y) r(y+eta)deta,

where kappa>0 depends only on the fixed gate, initial compact and
ellipticity tuple. The actual upper-row maximal estimate gives a
uniform pre-reset gate probability at least `1-C T^(1+sigma)`;
the weaker `1-C T` is sufficient as well. The chance of an earlier
positive mark is at most `kappa T^(1+sigma)`. For small T, their
combined survival/gate mass is at least one half.

The first-mark argument then gives a common terminal Y measure

    mu_T(dy)=(kappa T^sigma/2) int_0^(T/2)
                        int r(u) P_(s,T)(u,dy)du ds,
    |mu_T|=kappa T^(1+sigma)/4.                      (F6)

The future P is the specified actual forecast transition family.
Marking does not replace the row or choose a new continuation.

The kinetic lift is literal: before T,

    dV_t=c(t)^(-1)dY_t,     X_t=Y_t-c(t)V_t.          (F7)

The stochastic integral is well-defined up to the focus for a valid
lift with the stated physical stable bounds. Equivalently its
transformed physical jump characteristics are precisely q(t,Y,w)
nu(dw)dt, whose `int(1 wedge |w|^2)` integral is finite on finite
time intervals. Evenness cancels the odd truncation adjustments.
The upper-row maximal estimate gives a finite cadlag physical
velocity through T. Integration by parts gives `dX_t=V_t dt` and

                             X_T=Y_T.               (F8)

Consequently (F6) is also a common ORIGINAL POSITION measure at the
terminal focus, of order `T^(1+sigma)`. No position density is needed
for this common-measure statement.

There is also a direct coupling interpretation preserving the same
family. After the two Y paths have been put at the same reset value,
use their common post-reset Y path. Their V increments coincide, so
the velocity difference stays constant and

                     Delta X_t=-(T-t)Delta V_t.

The original positions therefore meet exactly at T. This is a
geometric consequence of the literal kinetic lift, not a statement
that their full phase laws coincide.

## 4. Why the terminal common part does not yet pay the hidden fiber

The signed reserve in the preceding note is integrated in ordinary
physical time and in original velocity marks. Formula (F6) is a
terminal marginal at ONE physical time. An original receiving cost
at the focus cannot be inserted into that dt ledger as if it were
a positive-duration cohort. A velocity reset at an exactly prescribed
deterministic time has probability zero under the actual finite
reset clock.

A real final reset must use a nonempty physical interval. Before or
after the focus the two positions differ by `|T-t||Delta V|`; using
native opposite low contacts then requires their actual phase
separation radius, plus the original pre-reset height budget on that
same cohort. Neither is supplied by the equality at t=T alone.

Similarly, switching to a second forecast family after the first
block can give further phase steering, but its envelope ledger must
start with the real height described by (F2), and its actual law must
retain its own original receivers. A new minimizer chosen freely at
the second slice is not the same original point appearing in (F4).

The next mathematical use would be a source-sensitive estimate for
the true switching receipt on a marked first-focus cohort, or a
time-thickened focus receiver estimate using the full off-contact
original equation. The terminal common part itself does not establish
either assertion.
