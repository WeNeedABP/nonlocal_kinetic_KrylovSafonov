# A receiver-weighted relative logarithm pays the overlap-conditioning current

Date: 2026-11-19 UTC. Author: `/root`.

Status: auxiliary source identity and localized overlap-loss estimate;
independent audit requested. The genuine rounding source and the remaining
native communication comparison are not removed.

I read the complete source-relative coupling note
`duality_source_relative_overlap_and_joint_colour_criterion.md`, version 1,
blob `41885f125ad21bfa9293d693ca9d3cd44e2a6a29`. Its R6 is an exact
receiver-weighted loss of a reference common component, and R9 is the
additional source current after weighting by the reference potential.
The argument below pays that current by the logarithmic jump dissipation
which the earlier unweighted source estimate was allowed to discard.
The elementary entropy inequality is standard; the new interface here
is its exact combination with that positive first-added-mark coupling.

## 1. One actual law, one reference potential, and all source terms

Use the pure-jump kinetic convention, with no continuous velocity
martingale and no additional velocity drift under symmetric truncation.
Let Q be one existing law with predictable even row `ell<=q<=u`.
Write `nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`, and put

    d_t(w)=u-q_t(w)>=0,
    A_t=int_0^t int d_s(w)nu(dw)ds,
    xi_t=exp(-A_t),       E_Q A_T<infinity.             (L1)

The physical path retains `X'=V`. All expectations below are under Q;
the actual law is never silently changed.

Let a fixed positive source field satisfy `m<=F<=M`, with m>0, and

    (partial_t+v.grad_x+L_q)F<=a(t)F-R,
    a>=0 deterministic and integrable,   R>=0.         (L2)

At first use bounded smooth fields so every jump chain rule is legal.
The same-row semiconcave extension is specified in Section 5. Define

    l(r)=r-1-log r>=0,         r>0.

The exact logarithmic source includes the full jump dissipation:

    (partial_t+v.grad_x+L_q)log(F/m)
       <=a-R/F-int q(w) l(F'/F)nu(dw).                (L3)

Primes always mean the literal receiver `(X,V+w)` at the SAME time.
In particular no receiver is replaced by its sender.

Fix a measurable endpoint weight `0<=rho<=1`, and let

    psi(t,z)=S^u_(T-t)rho(z),
    b=psi(0,z0)>0,
    Dpsi(t,z)=int d_t(w) psi(t,z+(0,w))nu(dw).         (L4)

The entrance is a fixed point z0. The initial-law version simply keeps
the corresponding weighted initial term. First regularize rho so
`0<psi<=1`; the zero-weight limit is discussed below. The constant-u
backward equation and the FINITE one-sided perturbation give

    (partial_t+v.grad_x+L_q)psi=-int d(w)(psi'-psi)nu,
    drift(xi psi)=-xi Dpsi.                           (L5)

Thus `E xi_t psi(t,Z_t)<=b` and the exact receiver loss is

    L_rho=E int_0^T xi_t Dpsi(t,Z_t)dt
                      =b-E xi_T rho(Z_T).             (L6)

These formulas also hold with the matching literal stop if one is
introduced. This note states the deterministic horizon version to
avoid replacing stopped entropy by a different continuation.

## 2. The relative logarithm and an exact nonnegative remainder

Put

    Z(t,z)=log(F(t,z)/(m psi(t,z)))>=0,
    r_F=F'/F,       r_psi=psi'/psi.

The key scalar identity is

    l(r_F)-l(r_psi)-(r_psi-1)log(r_F/r_psi)
                    =r_psi l(r_F/r_psi)>=0.           (L7)

It keeps the relative logarithmic remainder rather than bounding the
mixed jump product by absolute values. Applying the product and chain
rules to `xi psi Z`, and using L2--L5, gives

    drift(xi psi Z) <=xi [
        psi a-psi R/F
        -int q(w) psi' l(r_F/r_psi)nu(dw)
        -(Z-1)Dpsi-psi int d(w)nu(dw)].               (L8)

For verification, the q product term is
`psi int q(r_psi-1)log(r_F/r_psi)nu`. Combining it with
the two logarithmic chain terms is exactly L7. The finite d terms
are `int d(psi'-psi)-Z int d psi'`, giving the last two terms of L8.
The symmetric small-mark compensators cancel in the chain/product
identities; the remaining cross products are quadratic at zero.

After integration, define the nonnegative quantities

    R_psi=E int_0^T xi psi R/F,
    J_rel=E int_0^T xi int q psi' l(r_F/r_psi)nu,
    J_send=E int_0^T xi psi int d nu.

Then the exact source inequality is

    E xi_T rho Z_T + R_psi + J_rel + J_send
          +E int_0^T xi (Z-1)Dpsi
             <=b [log(F(0,z0)/(m b))+int_0^T a(t)dt]. (L9)

All terms are on the original Q history and its original marks. The
source term is multiplied by the reference mass b because of L5.
There is no division of an unconditional source budget by a rare-event
probability. The initial relative logarithm still contains log(1/b),
which is a genuine conditioning cost.

## 3. The only negative deletion term is explicitly localized

The signed term in L9 is favorable on `{Z>=1}`. On its complement,

    psi>exp(-1),       F<exp(1)m.                    (L10)

Indeed `F/m>=1` and `Z=log(F/m)-log psi`. Therefore L9 implies

    E xi_T rho Z_T + R_psi + J_rel + J_send
       +E int_0^T xi (Z-1)_+ Dpsi
       <=b [log(F(0,z0)/(m b))+int a]+L_low,           (L11)

where the only new debit is

    L_low=E int_0^T xi 1_(Z<1)(1-Z)Dpsi.             (L12)

It concerns states of height within a factor exp(1) of the floor and
already macroscopic reference potential. It is not the entire
unweighted expected activity. For any H>1, L11 also bounds the
receiver loss from the region `{Z>=H}` by its right side divided
by H-1. The intermediate and low regions are not discarded.

## 4. A conditional absorption for the one-sided rounded selector

Suppose specifically that

    d(w)=Delta D_+/sqrt(D_+^2+epsilon^2 F^2),
    D=delta_w^2 F,
    R>=c_R int |D|nu,
    epsilon>=epsilon_min>0.                          (L13)

These are the actual selector and reserve, not a new row chosen after
the potential is fixed. Since `psi'<=1` and L10 gives
`1<=exp(1)psi` on the low region,

    L_low <=c_low R_psi,
    c_low=exp(1)Delta/(c_R epsilon_min).              (L14)

The elementary mark bound used here is
`int d nu <=Delta R/(c_R epsilon F)`. If `c_low<1`, L11 becomes

    E xi_T rho Z_T +(1-c_low)R_psi+J_rel+J_send
       +E int_0^T xi (Z-1)_+Dpsi
          <=b [log(F(0,z0)/(m b))+int a].             (L15)

This proves a genuine relative source estimate under its displayed
rounding-size condition. It does not make choosing a large epsilon
free: the same selector's source a contains its actual rounding
reaction, increasing with epsilon. In particular L15 is not a
parameter closure for the native theorem.

Even without L14, L9 is useful as an exact ledger. It identifies the
conditioning current and its remaining localized deletion term,
rather than treating that current as an unspecified error.

## 5. Legal regularization and exact limits

For smooth positive rho and F, localize the actual path and A_t,
apply the ordinary jump product formula, and then remove the stops.
The negative part of `(Z-1)Dpsi` is bounded by Dpsi and hence by
`int d nu`; L1 pays it. The other costs are nonnegative. The source
on the right is bounded by L5, and nonnegative Fatou keeps all
positive costs. The terminal quantity `psi log(F/(m psi))` is
bounded by `log(M/m)+1/e`, so no terminal entropy integrability is
assumed from an unknown density.

For a bounded semiconcave source field of the current one-sided
construction, use the audited fixed-row source passage
`duality_same_row_semiconcave_source_passage.md`, blob
`1a8d2f565af07108adc231acdea6e15f523a0f61`, at fixed preterminal m>0.
Convolve the whole constant-row equation plus its finite q-u
perturbation, retain the logarithmic jump remainder, and pass on
the SAME law. Uniform convergence of F and the perturbation
commutator, actual occupation absolute continuity and nonnegative
Fatou justify L3 and L9. No q is reselected from a smoothed F.

For a merely measurable endpoint weight, first use positive smooth
approximations on a positive reference-time strip, or replace rho
by `(1-epsilon)rho+epsilon` and retain that strip. The explicit
constant reference semigroup supplies the needed smooth potential.
Then let the strip and epsilon decrease with the bounded terminal
quantity and nonnegative costs retained. The reference endpoint
and the actual common submeasure use their own literal traces.
No conclusion at a vanishing source floor m is inferred.

## 6. Remaining obligation

For the reference common component in the coupling note, use
`rho_i=d gamma/dP_(i,T)` and apply L9 to each entrance. Their
receiver losses still enter the exact overlap inequality R7 there.
L9--L15 pay a substantial part of the conditioning current, but the
logarithmic initial rarity cost, the low-region term when epsilon
is small, and the genuine selector source must all remain in any
native parameter comparison. The unrestricted target is open.
