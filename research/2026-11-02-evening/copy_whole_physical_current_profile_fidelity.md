# Whole physical-current fidelity and original-profile work

Date: 3 November 2026. Author: `/root/copy_current`, with the exact
whole-current and face scope specified by `/root`.
Status: auxiliary actual-law theorem; independent audit requested.

The result concerns the ORIGINAL physical (t,x,r) current on fixed
compacts, not its possibly highly stretched own chart. It shows
that existence and smallness of physical original-U work are paid.
The remaining pressure-amplified/rescaled horizontal pairing is a
different quantitative obligation.

## PWF1. Un-killed selected law and the exact finite boundary

Use the scalar GSL/GSC selected law Q_i, i=0 or 1, WITHOUT an
individual velocity or fidelity death. Keep its one actual forced
source and the ORIGINAL continuous profile U. The fixed structural
source is the uniform ball channel of BVT, of radius B and rate
lambda_A. For sufficiently small h, GSC has the nonnegative extra
intensity q_h-lambda_A before that source. Its true phase equation is

    (partial_t+u partial_x)nu_i=L_K^*nu_i+Q_extra,i,
    Q_extra,i=beta_extra,i *_u Gamma_B-beta_extra,i.        (PWF1)

Here beta_extra,i is the actual pre-source intensity measure with
weight q_h-lambda_A, dominated by the FULL actual distinguished
pre-source measure. Both genuine selected time faces are unchanged.
The original forcing in U's equation, when present, changes the
paid profile fidelity budget, not the phase equation (PWF1).

Let Delta be the compensated-original-profile budget from GSC,
including any forcing restoration. Its conclusions give

    sup_(t in J) E_Qi |U(t,X_t,V_t)-i| <=C Delta,
    sup_(t in J) E_Qi |U(t,X_t,V_t)-i|^2<=C Delta,
    E_K(U):=E_Qi int_J int |Delta_w U|^2 K(w)dw dt<=C Delta,
    int |U-i|d beta_i^post<=C Delta.                    (PWF2)

The last measure is the actual distinguished POSTsource law.
All these are inputs already proved by GSC/BVT; a mean drift bound
alone is not substituted for the quadratic energy.

Fix a bounded physical spatial compact A, a physical threshold strip
(-L,L), L>=1, and times interior to the true selected slab J=(s,T).
The sharp-profile normalization gives a uniform bound for U on this
physical compact, say |U(t,x,r)|<=C_(A,L). Equivalently this bound
may be included as an explicit hypothesis of the following theorem.
Use the exact RHF gauge W_L and define its full ORIGINAL-row current

    T_i=(rho_i,<r, j_i,<r, -Z_i,L),
    rho_i,<r=int 1_(u<r)nu_i(du),
    j_i,<r=int u 1_(u<r)nu_i(du),
    Z_i,L=int W_L(r;u)nu_i(du)dr dt.

RHF supplies a finite normal current on each retained physical
compact, with the WHOLE finite interior boundary

    div T_i=Q_extra,i(u<r)dr.                           (PWF3)

No separate measure assertion for partial_r Z_i,L is used.

## PWF2. The actual local first-velocity tail is uniform in h

The selected law has uniformly weak-sigma initial velocity tails.
It has at most one bounded forced jump and an original uniformly
bounded residual even row. The actual maximal upper-row estimate
therefore gives uniformly weak-sigma velocity tails, including its
true pre-source velocity. This is also the fixed-ball case of BSS10
and the selected-law maximal estimate used in GCR.

For clarity the required stronger LOCAL occupation bound follows
directly from RHF's bounded primitive argument. Choose a smooth odd
nondecreasing chi, zero on [-1/2,1/2] and equal to sign outside
[-1,1], and put chi_R(u)=chi(u/R). Its residual generator is bounded
by C R^(-sigma). Apply the product formula to F(X)chi_R(V), where
F'=phi>=1_A and F is a bounded primitive. The endpoint products
are O(R^(-sigma)) by the actual weak tail. The residual generator
cost is also O(R^(-sigma)). At the one distinguished jump of size
at most B, for R>=4B its increment is bounded by

    |Delta chi_R|<=C B/R 1_(|V_pre|>=R/4).

Its EXPECTED contribution is O(R^(-1-sigma)) by the actual pre-source
tail, with the genuine postvalue retained. The positive transport
term therefore proves

    int_J int_(x in A, |u|>R) |u|nu_i,t(dx,du)dt
                                  <=C_A R^(-sigma).   (PWF4)

The same bound, with a changed constant, holds for 1+|u| on that
set. Fixed small values of R are paid by RHF's local first-moment
bound. No global first velocity moment or time-stop tail inference
is used.

## PWF3. Horizontal and vertical receiver fidelity

Let H_i be the positive measure dominating the horizontal variation,

    dH_i=dt dx dr int (1+|u|)1_(u<r)nu_i,t(x,du).

This notation is disintegration notation only; no spatial density
is presumed. Every displayed integral means the corresponding
measure integral over the actual (t,x,u) law. On the fixed physical
compact its total mass is uniformly bounded by RHF2.

Take R>=max(2L,4B,1). For |u|<=R and |r|<L, the stable lower bound
gives

    (1+|u|)1_(u<r)<=C_L R^(2+sigma) K(t,x,u,r-u).

Using `|U(r)-i|^2<=2|U(r)-U(u)|^2+2|U(u)-i|^2`, (PWF2) yields

    int_(|u|<=R) |U(t,x,r)-i|^2 dH_i
                                  <=C_L R^(2+sigma) Delta. (PWF5)

The harmless term C_L R |J| Delta from the departure error is
absorbed here. For the corresponding LINEAR error it is useful to
use the original L1 departure bound directly and apply Cauchy only
to the jump difference. Uniform local mass and (PWF5) then give

    int_(|u|<=R) |U(t,x,r)-i|dH_i
                        <=C_(A,L)[sqrt(Delta)R^(1+sigma/2)
                                                       +R Delta].

For |u|>R the boundedness of U at the RETAINED receiving threshold
and (PWF4) give a linear error at most C_(A,L) R^(-sigma).

The vertical component has the analogous, easier estimate. RHF7
and the stable lower bound give, for |r|<L,

    W_L(r;u)/K(t,x,u,r-u)<=C_L(1+|u|).                 (PWF6)

For |u|<=2L this follows from the bounded, logarithmic and
|r-u|^(1-sigma) cases, respectively; their ratios are locally
bounded. For |u|>2L use R_u-|r-u|<=2L, so W_L<=C_L|r-u|^(-sigma)
and its ratio is O_L(|u|). The low-departure quadratic receiver
error is consequently C_L R Delta; the departure-error term uses
RHF's uniformly bounded threshold mass. For high departures the
same threshold mass and the ordinary weak-sigma tail give
C_L R^(-sigma). Thus its linear receiver error is bounded by the
larger horizontal expression already displayed.

Combining the two components proves

    int_(J x A x (-L,L)) |U(t,x,r)-i| d|T_i|
       <=C_(A,L)[sqrt(Delta)R^(1+sigma/2)+R Delta+R^(-sigma)].
                                                               (PWF7)

Choose R=max(2L,4B,1,Delta^(-1/(2+3sigma))). For 0<Delta<=1,

    int |U-i|d|T_i|<=C_(A,L) Delta^kappa,
    kappa=sigma/(2+3sigma)>0.                          (PWF8)

All departure velocities and full original tails remain present.
The split is an estimate, not a killed law or deleted row.

## PWF4. The WHOLE boundary and intrinsic physical work

For the exact extra-source measure in (PWF1), BVT/BVW gives

    Q_extra,i(u<r)dr=partial_r Z_extra,i,
    int |U(t,x,r)-i|d|partial_r Z_extra,i|
                      <=B int |U-i|d beta_i^post<=C_B Delta. (PWF9)

The first equality keeps its original physical base and original
threshold. Its second bound is the specific SOURCE receiver-boundary
domination. It is not inferred from a bulk or compensator estimate.

Because T_i and its WHOLE divergence are finite measures locally,
the continuous original profile defines the intrinsic distribution

    W_i^phys=div(U T_i)-U div T_i.                    (PWF10)

For every physical C1 compact test phi supported at interior times
and in the retained physical spatial/threshold compact, subtracting
the constant label i gives exactly

    <W_i^phys,phi>=-int (U-i) grad_(t,x,r)phi dot dT_i
                              -int (U-i)phi d(div T_i).

Therefore (PWF8--9) prove

    |<W_i^phys,phi>|
       <=C_(A,L) Delta^kappa ||grad_(t,x,r)phi||_infinity
                              +C_B Delta ||phi||_infinity. (PWF11)

This is WHOLE physical original-U work. For classical U it equals
the literal grad U dot T_i. For continuous U it is a distribution
of order at most one; finite Radon variation is not asserted.
No multiplication by the singular separate vertical derivative is
needed, because (PWF3) is the finite WHOLE boundary.

## PWF5. Exact remaining faces and the own-chart limitation

Multiplying the current by a smooth physical time/spatial/threshold
cutoff theta adds the genuine boundary grad theta dot T_i. Its
receiver error is paid by (PWF8) with the explicit derivative of
that cutoff. The RHF threshold gauge is unchanged. The estimates
do NOT infer a receiver trace on a prescribed sharp initial or
terminal time face from the time-integrated jump energy. Those
actual faces must be retained and paid separately if tested.

An own-chart test pulled back to physical coordinates introduces
the forward base derivative DS. A rescaled-time test typically
introduces 1/h. Neither factor is uniformly bounded by (PWF11).
Thus this theorem cannot silently be substituted for a uniform
pressure-amplified or rescaled horizontal work bound. Even if a
specific diagonal makes an explicit 1/h cost small, the remaining
own-chart pressure factor still requires its actual estimate.

The pure vertical push statements in BVW/FVW avoid that factor
because a base map does not change a threshold derivative. The
whole physical statement here cannot use that special argument
for its horizontal components. No positive overlap or signed
receiving-log gain is established.

Provenance: GSL/GSC gives the genuine un-killed source law and all
four profile budgets (PWF2); RHF2--4 gives the full physical current,
its gauge and local first-velocity occupation; BSS/GCR supplies the
selected-law weak tails; BVW supplies the actual extra-source
boundary trace. The new combined conclusion is the complete
physical-current receiver fidelity and work bound (PWF8--11).
