# The ordinary flight variation is small; reselection retains a mesh-scale gate

Date: 2026-11-06. Author: `/root/native_overlap`. Abbreviation: NTR.

Status: **WRITTEN AUXILIARY PROOF AND CONDITIONAL CRITERION; audit requested.**
This retains additional estimates on NUP's actual finite-index scheme.
It does not choose an unproved relation between the native exponent and
the admissible Euler mesh. The initial-color retention problem remains
open.

## 1. Exact setting and permitted diagonal

Use NUP, `native_overlap_union_profile_energy_ledger.md`, blob
`41c531a50b51b66026e944c381dbc97957c41284`, with

    U_j=W_j(1-W_j)/alpha_j+K Q_j,
    D_j(t,x,c)=inf_v[U_j+b|v-c|^2],

and its actual common-profile split-step law. Fix a finite height cutoff
H, source and center compacts, and an observation horizon strictly inside
the available native time strip. Stop and freeze as before. The selected
winner velocities then stay in one fixed compact. All constants below
may depend on these fixed choices, but not on j or the admitted mesh.

We refine the allowed native diagonal as follows. For each fixed alpha,
choose a finite receiving radius large enough that NCI's ORIGINAL W
tail below is `o(alpha)`. Choose the native classical index after that
radius and after the positivity/exterior radii already required by NUP.
Finally choose the Euler mesh after the classical field, so all source
Taylor and finite-radius continuity remainders used below are `o(alpha)`
in their summed estimates. Every operation is finite before moving to
the next alpha. This order is permitted by NCI but supplies no lower
bound for the mesh size in terms of alpha.

## 2. Absolute centered curvature of W on the actual selected sources

Let `a=W_j(t,x,v)` at an active low-height winner. NUP8 gives
`|a-I|<=C_H alpha_j` for its current color I, hence
`|1-2a|>=1/2` for all large j. The exact quadratic identity is

    (1-2a) delta_q^2 W_j
      =alpha_j delta_q^2 U_j-alpha_j K delta_q^2 Q_j
          +[W_j(v+q)-a]^2+[W_j(v-q)-a]^2.              (NTR1)

Consequently, for every fixed radius R admitted before the classical
index,

    int_(|q|<=R)|delta_q^2 W_j|nu(dq)
      <=2alpha_j int_(|q|<=R)|delta_q^2 U_j|nu(dq)
         +2alpha_j K int |delta_q^2 Q_j|nu(dq)
         +4 E_R(W_j;t,x,v).                            (NTR2)

The last factor follows by even pairing. At the active source the
negative curvature of U is at most
`C b^(sigma/2)D^(1-sigma/2)`. Its positive curvature and the energy
`E_R(W_j)/alpha_j` are both retained by NUP13. The barrier has the
full absolute bound NUP5. Thus on the SAME actual selected scheme,

    E sum_alive h_k int_(|q|<=R)|delta_q^2 W_j|nu(dq)
                                           <=C_H alpha_j+o_mesh(1). (NTR3)

The bound is uniform in the admitted receiving radius R. No original-law
energy is being transferred to this new law.

### The Borel exterior and an essential original source

NCI3 gives, at a bounded source and for all original receiving velocities,

    |W_j(t,x,v+q)| <=C_T(1+|q|)^alpha_j.

Its constants are uniform in the admitted native indices and small alpha
on the fixed strip. Therefore, for `R>=2`,

    int_(|q|>R)|delta_q^2 W_j|nu(dq)
                             <=C_T R^(alpha_j-sigma).   (NTR4)

Choose a radius R_j so that this bound is at most `alpha_j^2`, and put
that entire finite receiver compact inside the native classical region
before choosing the field. The uniform-radius NTR3 then gives its full
absolute-curvature version, with an additional harmless `T alpha_j^2`.

To bound TW at a selected source when the equation is only essential,
first use at nearby equation points

    |T W_j|<=||g_j||+(Lambda/2)
          int_(|q|<=R_j)|delta_q^2 W_j|nu(dq)
                      +C_T R_j^(alpha_j-sigma).

The finite-radius integral is continuous on the chosen classical compact,
using the local velocity Hessian near zero and continuity on finite
annuli. The explicit tail bound is uniform. Passing to the selected
source is therefore legitimate. One never evaluates the original rough
row on its exceptional source set and never passes a positive Borel tail
by a continuity assertion. Integration and NTR3--4 yield

    E sum_alive h_k |T W_j(t_k,X_k,v_k)|
                                            <=C_H alpha_j+o_mesh(1). (NTR5)

Here `||g_j||=o(alpha_j)` on the source compact as already required by
NCI. NTR5 is a finite-index estimate; it does not assign a classical
transport derivative to a sharp limiting profile.

## 3. Absolute W variation during the actual straight flights

Define the actual pre-reselection flight increment

    A_k^W=W_j(t_k+h_k,X_k+h_k v_k,v_k)
                                 -W_j(t_k,X_k,v_k).     (NTR6)

At the fixed field, Taylor's formula and uniform continuity of TW on
the enlarged compact give

    A_k^W=h_k T W_j(t_k,X_k,v_k)+o_j(h_k),

with a uniform remainder whose sum tends to zero. Choose the mesh so
that this summed error is `o(alpha_j)`. NTR5 proves

    E sum_alive |A_k^W| <=C_H alpha_j+o(alpha_j).         (NTR7)

Thus ordinary physical flight does not contain an unpaid order-one
variation of the scalar W. Changes in the selected current color must
be traced through winner reselection in velocity, at the postflight
fiber or after its fresh center increment.

At a smooth active winner one also has the exact stationarity identity

    grad_v W_j
       =alpha_j[-K grad_v Q_j-2b(v-c)]/(1-2W_j),

so `|grad_v W_j|<=C_H alpha_j` there. This is only a gradient estimate
on the active graph. It does not control W between separated winners,
and does not by itself bound a jump of the selected velocity.

## 4. Retain the nonnegative flight-reselection gain

There is an additional exact favorable term in the same scheme. At the
postflight fiber with the OLD center, set

    A_k^D=U_j(t_k+h_k,X_k+h_k v_k,v_k)+b|v_k-C_k|^2
                     -D_j(t_k+h_k,X_k+h_k v_k,C_k)>=0.  (NTR8)

The free-flight competitor formula in NSE discards this gain. Retaining
it improves the normalized NUP13 ledger by adding `E sum_alive A_k^D`
to its left-hand side. Therefore

    E sum_alive A_k^D <=C_H,                            (NTR9)

simultaneously with the receiving, color-energy, and Gaussian Bregman
budgets. It is a positive work measure on the actual scheme, not a
budget for arbitrary convexified paths. The gain can be arbitrarily
small when two branches just cross, so NTR9 alone is not a switch-count
estimate.

## 5. A weighted color-switch estimate and its exact limitation

For simplicity take a uniform mesh h, and consider successive mesh
states that are both alive. Observe only up to a horizon with one spare
mesh interval inside the native strip, so the next active source is
included in the source ledger. If the scheme stops, freeze the previous
valid color and charge no artificial exit color change.

Let I_k be the binary color of the active v_k at `(t_k,X_k)`. At the
postflight fiber write

    a_k=W_j(t_(k+1),X_(k+1),v_k),
    b_k=W_j(t_(k+1),X_(k+1),v_(k+1)).

The Gaussian center change does not move position, so these are literal
values at the SAME fiber. If `I_(k+1)!=I_k` and `|A_k^W|<=1/4`, then,
for all large j, the low-height endpoint bounds give `|b_k-a_k|>=1/2`.
NUP17's elementary common-receiver identity consequently gives, for
one fixed radius R_* containing a common receiver ball from both
bounded source velocities,

    1_(I_(k+1)!=I_k)
       <=4|A_k^W|+C_H[E_(R_*)(W_j;postflight,v_k)
                              +E_(R_*)(W_j;postflight,v_(k+1))].
                                                               (NTR10)

The finite-radius energy at the postflight old velocity differs from
its preflight value by a quantity uniformly tending to zero with the
mesh at each fixed field. Choose the mesh after that field so the
summed time-weighted difference is `o(alpha_j)`. The other energy is
at the next actual active source. NUP's energy budget and NTR7 yield

    E sum_(both alive) h 1_(I_(k+1)!=I_k)
                                     <=C_H alpha_j+o(alpha_j). (NTR11)

For an unweighted count this only says

    E number_of_color_switches
                         <=C_H alpha_j/h+o(alpha_j)/h. (NTR12)

The ordinary-flight term by itself is better, `O(alpha_j)`, but the
same-fiber receiving-energy conversion introduces the division by h.

Accordingly, **if** a further argument supplied admissible uniform
meshes with `alpha_j/h_j->0` and the same `o(alpha_j)` source/continuity
errors, NTR12 would force vanishing probability of any color switch on
the stopped interval. This would retain the initial color for that
construction. The existing fixed-field refinement order does NOT
supply such meshes: its required regularity scales may be much smaller
than alpha_j. Choosing alpha after observing the mesh of a different
native field would not repair that dependence.

NTC's strong L1 time compactness does not remove this gate. A single
genuine jump has vanishing time-weighted count as h decreases and is
consistent with both NTC and NTR11. A source-paid finite-step trace
estimate, or a different argument at the actual continuous scheme,
is still needed.

## 6. Current use

NTR proves that the ordinary transport derivative and actual straight
flight variation of W are small on the common-profile law. It also
retains the predictable flight-reselection work. The remaining question
is therefore specifically a velocity-reselection trace question, with
the exact mesh-rate obstruction in NTR12 visible. No compatible rate,
initial-label retention, or native spatial overlap is claimed.
