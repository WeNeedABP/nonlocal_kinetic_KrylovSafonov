# Native finite spatial projections are dense at every positive time

Date: 2026-11-05. Author: `/root/receiving_pressure`.
Abbreviation: NFD.

Claim status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This is a source-sensitive consequence for the actual native epigraph
limits. It excludes an open spatial wall such as PWS, but supplies no
common finite-height spatial component and does not resolve the target.

## 1. Inputs, statement, and the finite-level distinction

Use the two positive classical native fields `h_(j,i)` and their SAME
joint epigraph subsequence from MTP/GMT or SPC, on a prescribed buffered
finite strip. The load-bearing statements are:

* GMT, `native_overlap_global_minimum_time_budget.md`, blob
  `a06780d2e1010f836d7fdf24fc3ac23a3c4d737e`, especially GMT3--8:
  compact actual global minima, the original receiving-excess bound,
  and the total nonnegative minimum-defect budget.
* CFE, `../../2026-11-04-window/regularization_contact_fibre_envelope_initialization.md`,
  blob `9a9e9563a5fdbd0bd2442dad76a7b28dd33ce0ee`, CFE2:
  sublinear quadratic-envelope initialization from an ACTUAL common
  prelimit receiving fiber.
* GBR, `receiving_geometry_good_blocks_relative_envelopes.md`, blob
  `3232220eba729bd41ffaa164cce58ae9296ce864`, Section 4:
  the selected NET ledger relative to the actual time-dependent minimum,
  with its exact telescoping increments. Its derivation uses no special
  late-block property; that property only bounds the integrated defect.
* NET, `../../2026-11-04-window/core_near_extremal_transport_envelope.md`,
  blob `a2df8ab8a4492258f59e4dff574ade80b5dc83b0`, NET2--5:
  actual selected Euler continuation, the full adverse-curvature bound,
  and the essential-source passage on fixed classical receiver compacts.

Write the extended lower semicontinuous limits as `h_i`. For a fixed
time `t>0`, set

    K_i(t,M)={x: there exists v with h_i(t,x,v)<=M},
    E_i(t)={x: there exists v with h_i(t,x,v)<infinity}.
                                                               (NFD1)

Uniform native coercivity makes each `K_i(t,M)` compact. The assertion
is that **each `E_i(t)` is dense in the whole spatial space, for every
fixed positive time** in the admitted strip.

More quantitatively, fix `0<tau<H<infinity` and `Y<infinity`. There are
constants `C` and `r_0>0`, depending on these quantities and the fixed
native structural data but not on the native index, such that, for
every `t in [tau,H]`, `y in B_Y`, and `0<r<=r_0`,

    dist(y,K_i(t,M_H+C r^(-(d+sigma))))<r,
    i=0,1.                                                    (NFD2)

The constants are uniform over this entire target ball and time strip.
The height in (NFD2) nevertheless diverges as `r` decreases. Thus a
fixed finite-level compact projection is `r`-dense at its specified
resolution; it is NOT shown to contain the target ball.

## 2. A common actual minimum fiber immediately before the target time

Fix the strip `[0,H+1]` before all native limits. GMT supplies constants
`M_H,X_H,V_H,B_H`, which we enlarge so `B_H>=1`, such that for both colors

    1<=m_(j,i)(s)<=M_H,
    |x_min|<=X_H,       |v_min|<=V_H,
    g_(j,i)=a+epsilon_j-m_(j,i)'>=0,
    int_0^H(g_(j,0)+g_(j,1))ds<=B_H.                         (NFD3)

Here the minima are the actual classical global phase minima, and
`epsilon_j->0` after every fixed source/receiver compact has been chosen.
Increasing the native index absorbs the finite-strip source error into
these constants. The time derivatives exist almost everywhere.

Fix one target time `t in [tau,H]`, one target point `y in B_Y`, and a
number `0<delta<=min(1,tau/2)`. On the interval

    I_delta=[t-delta,t-delta/2],

the set of times at which the two minima are differentiable and

    g_(j,0)(s)+g_(j,1)(s)<=4 B_H/delta                       (NFD4)

has measure at least `delta/4`. This is Chebyshev's inequality using
(NFD3). Choose a common such time `s_j` and any actual minimizing
phase point `(x_(j,i),v_(j,i))` for each color. Put

    ell_j=t-s_j in [delta/2,delta],
    c_(j,i)=(y-x_(j,i))/ell_j.                                (NFD5)

The two colors may have different centers, but all these centers obey
`|c_(j,i)|<=2(Y+X_H)/delta`. Choose one fixed absolute receiver radius

    R_delta=D_Y/delta,
    D_Y=2(Y+X_H+V_H+2),

so that every unit neighborhood of every center in (NFD5) lies inside
`B_(R_delta)`. All corresponding increments from the minimizing
velocities have length at most `R_delta+V_H`.

At the SAME actual prelimit minimum fiber, GMT4 therefore gives

    int_(B_(R_delta))
       [h_(j,i)(s_j,x_(j,i),u)-m_(j,i)(s_j)]du
       <=lambda^(-1)(R_delta+V_H)^(d+sigma) 4 B_H/delta
       <=K_delta,

    K_delta=C_(H,Y) B_H delta^(-(d+sigma+1)).                 (NFD6)

Enlarge the constant so `K_delta>=B_H+1`. The estimate uses the
nonnegative receiving EXCESS, so no additional minimum-height volume
term is required. GMT's essential-source proof applies simultaneously
at every minimum at the chosen differentiability times. No Borel row
is evaluated on a null contact set.

## 3. A finite quadratic strength gives a small endpoint error

Suppress the color index. Put `e_j=h_j-m_j` and define, with the center
in (NFD5) held fixed during the whole continuation,

    D_j(s,x,c)=inf_v {e_j(s,x,v)+b|v-c|^2}.

CFE2 applied to (NFD6) gives, uniformly in the native index and all the
centers under consideration,

    D_j(s_j,x_j,c_j)
       <=C_d[K_delta+K_delta^(2/(d+2)) b^(d/(d+2))]
       =:D_0(b,delta).                                      (NFD7)

For clarity, this follows by averaging `e_j` on `B_eta(c_j)` and
minimizing `K_delta/(omega_d eta^d)+b eta^2`, using a fixed radius
when the formal minimizer exceeds one. It is a statement about actual
prelimit receiver values, not separately chosen recovery sequences.

Apply the selected Euler construction of NET, with the relative
minimum bookkeeping of GBR, on `[s_j,t]`. It yields at least one path
`X_j`, and a probability measure on its actual active velocities, with

    X_j(s_j)=x_j,
    X_j'=int v dmu_(j,s),

    D_j(s,X_j(s),c_j)
       <=[(D_0(b,delta)+B_H)^(sigma/2)
                                +C b^(sigma/2)(s-s_j)]^(2/sigma).
                                                               (NFD8)

The scalar source debit is the actual integral of `g_j` on the
continuation interval, bounded by `B_H`. In the finite-mesh proof the
increments `m_j(s_next)-m_j(s_current)` telescope EXACTLY; no uniform
bound or Riemann-sum approximation for `m_j'` is used. Any singular
downward loss of a limiting minimum is consequently retained.

The structural constant `C` in (NFD8) comes from

    int (delta_q^2 e_j)_- nu(dq)
          <=C b^(sigma/2) D_j^(1-sigma/2),

at actual active velocities. This is the full stable integral, with
the original row kept. No receiving tail is truncated to improve the
constant. The favorable finite-radius curvature can be retained as
in GBR10, though it is not needed for the present endpoint assertion.

For `b>=K_delta`, (NFD7) and `K_delta>=B_H` imply

    [(D_0(b,delta)+B_H)/b]^(sigma/2)
              <=C_1(K_delta/b)^(sigma/(d+2)).                (NFD9)

Choose ONE finite strength, after `delta` and `K_delta`, by

    b=L K_delta delta^(-(d+2)/sigma),                         (NFD10)

where the fixed structural factor `L>=1` is large enough that the
right side of (NFD9) is at most `delta`. Dividing (NFD8) by `b` gives

    D_j(s,X_j(s),c_j)/b<=C_2 delta^(2/sigma)
                      for all s in [s_j,t].                 (NFD11)

Every actual active velocity satisfies the same penalty estimate,
and hence

    |v_active-c_j|<=C_3 delta^(1/sigma),
    |X_j(t)-y|
      =|X_j(t)-x_j-(t-s_j)c_j|
      <=C_3 delta^(1+1/sigma).                               (NFD12)

The second estimate also holds for the relaxed selected velocity mean.
It is not assigned to an arbitrary convexified active flow.

At the endpoint, every actual active velocity has original height at
most `m_j(t)+D_j(t)`. Equations (NFD6), (NFD10), and (NFD11) give

    h_j(t,X_j(t),v_active)
       <=M_H+C_2 b delta^(2/sigma)
       <=M_H+C_(H,Y) delta^(-(d+sigma+1+d/sigma)).             (NFD13)

All constants in these inequalities can be chosen uniformly for
`t in [tau,H]` and `y in B_Y`.

## 4. Fixed compact order and exact-time passage

Choose `delta` so

    C_3 delta^(1+1/sigma)<r/2,

with `delta` a fixed structural multiple of `r^(sigma/(1+sigma))`
for sufficiently small `r`; reduce `r_0` so `delta<=min(1,tau/2)`.
Since

    d+sigma+1+d/sigma=(d+sigma)(1+sigma)/sigma,

(NFD13) becomes

    h_j(t,X_j(t),v_active)<=M_H+C_(tau,H,Y) r^(-(d+sigma)).     (NFD14)

The order is: fix the finite strip, target time and ball, then `delta`,
the receiver radius and bound, and the finite `b` in (NFD10). The
centers are allowed to depend on `j`, but all lie in one compact chosen
before the native index. Equations (NFD11)--(NFD12) confine every active
velocity and the entire spatial path to fixed compacts. Choose the
classical source and receiving compacts large enough for ALL these
possibilities, then take the native index. The finite classical Euler
mesh is sent to zero before each native limit, as in NET.

At the EXACT target time `t`, choose any actual active velocity at the
endpoint. These phase points lie in one fixed compact, and their
heights obey (NFD14). Extract a convergent further subsequence,

    (X_j(t),v_j(t))->(x_*,v_*).

The same existing epigraph lower bound gives

    h_i(t,x_*,v_*)<=liminf_j h_(j,i)(t,X_j(t),v_j(t))
                  <=M_H+C_(tau,H,Y)r^(-(d+sigma)),
    |x_*-y|<=r/2<r.                                        (NFD15)

Thus (NFD2) holds. There is no time synchronization loss at this step:
every approximating endpoint already has time `t`. Further subsequences
preserve the same joint epigraph limits, so the separate choices for
each target point or radius do not change the limiting functions.
No diagonal with `b`, the radius, or the horizon tending to infinity
along the native index has been used.

## 5. What a local minimum-defect improvement can and cannot buy

The proof also records precisely where stronger local source
information would enter. Suppose, for one fixed time and scale, that
the actual prelimit defects satisfy

    int_(t-delta)^t(g_(j,0)+g_(j,1))ds<=B(delta)
                      for all sufficiently large j.         (NFD16)

Repeat the proof with `B(delta)+delta` in place of the total `B_H`
in the good-time threshold and receiving bound; the added `delta`
only keeps harmless constants positive. The selected path's defect
is bounded by the same number. The resulting height is

    h_i(t,x_*,v_*)
       <=M_H+C_(H,Y)[B(delta)+delta] r^(-(d+sigma)),
    delta comparable to r^(sigma/(1+sigma)).                 (NFD17)

The local form follows from the same inequalities and does not assume
that `g_j` has a uniform pointwise bound. After Helly extraction the
full positive measures `g_(j,i)ds` converge locally weakly to the GMT
defect measures. At Lebesgue-almost every interior time their summed
limit has finite local density. A slightly enlarged interval with
atom-free endpoints then supplies (NFD16), for each sufficiently
small fixed scale and all sufficiently large native indices, with
`B(delta)<=C_t delta`. Thus at those times the upper cost improves to

    M_H+C_(t,H,Y) r^(-(d+sigma-sigma/(1+sigma))).               (NFD18)

One may choose the enlarged interval endpoints outside the countable
atomic set and use the local weak convergence there; the interval
in (NFD16) is contained in that enlargement. All its scales are fixed
before the native index. No singular defect mass has been discarded.

Even this improved exponent is strictly positive for `d>=1` and
`0<sigma<2`. The current source/receiver and selected-envelope ledger
therefore still gives a divergent height as the endpoint error tends
to zero. The proof has not established a better bound from the full
off-contact native equation.

## 6. Topological scope and the remaining overlap obligation

The compactness noted after (NFD1) implies

    E_i(t)=union_(n=1)^infinity K_i(t,n),

so each finite spatial projection is an `F_sigma` set. Density of two
such sets does not force intersection: disjoint dense meager sets
exist, for example `Q^d` and `Q^d+(sqrt(2),0,...,0)`. This is only a
topological caution, not an example satisfying
the native equation. In particular no Baire-category argument is
available from density and the `F_sigma` property alone.

The quantitative bound means one common height works for `r`-dense
coverage of an entire fixed target ball. It does not mean the height
is uniform as `r` decreases. Closing `K_i(t,M)` under limits while
allowing `M` to diverge cannot insert any additional finite point.
The exponential finite-level separation from FLR is compatible with
the polynomial height cost above; this proof gives no contradiction
to that separation.

There is also a contact-versus-finite-point distinction. The endpoints
in (NFD15) are finite points and need not have a full spacetime lower
jet. Genuine finite lower contacts are nevertheless dense in the
interior spacetime projection: start with one of these finite points,
minimize `h_i(z)+A|z-z_*|^2` on a small closed phase-time ball, and
take `A` large enough that its boundary values exceed the finite
value at the center. A finite interior minimizer exists and supplies
a smooth quadratic lower test. Increasing `A` makes its distance
from the center arbitrarily small. Its time may change; no exact-time
density of genuine spacetime lower contacts is asserted.

PWS's positive and negative half-space profiles therefore cannot be
native limits of the present class: each has a nonempty open spatial
complement at every time, whereas (NFD2) forbids such a complement.
The same argument excludes any such open spatial exclusion at one
positive time. It does not give an ordinary spatial occupation
density, a receiving-fiber trace at every endpoint, or a common
finite-height component for the two colors. A source-controlled
improvement that keeps height bounded through arbitrarily accurate
spatial steering remains an explicit sufficient next obligation.
