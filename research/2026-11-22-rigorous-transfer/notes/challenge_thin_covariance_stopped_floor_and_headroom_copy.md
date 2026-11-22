# Thin covariance, a stopped native floor, and the remaining headroom copy

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **TCF35**. Status: proved parameter extension and conditional current interface; no completion of the authoritative target.

This note refines root's SNC35, exact `fb5d5674a96b778e0dcd54c32e63c3d73dc2d692`, using NCF35 `6e9d78fadc0ca0422e358a267e57f2a5f27a593c`, JEM35 `c5d03e8118dcee2dbfcb4ab87d0aea1b8eecc1b1`, EFS35 `f2666506fbfa5da5452349a1b9bd1f551245c013`, and FHR35 `7c13bcfc0ea53c9362eee7832fddcbc2f8e6d17f` (the complete growing-headroom note was read). The stage-first/root-entrance observation was independently supplied by `/root/original_communication`; the copy reduction and parameter comparison below are reconstructed here. Frozen exact dependencies and their audits remain authoritative.

## 1. The initial root, rather than the initial entropy, is the needed quantity

Fix a sufficiently large native cap H and a legal source horizon T. Choose the exterior radius and then one classical native stage with structural source C and own entrance capped heights at most one. This selection is made BEFORE taking the power k large. The actual DCC conservative law, its capped fields, and its original receiving convention do not change when k changes.

At the two entrance atoms, write `u_i=1-f_i/H`, so the own values satisfy `u_i>=1-1/H`; the other color vanishes. The anchors lie in a fixed bounded normalized phase set. Give each atom mass one half. For a Gaussian covariance `a Gamma_bar(0)` with a fixed positive matrix `Gamma_bar(0)`, the actual FPC coarse entropy obeys

    E(0) >= 2^(-2p) (u_0 u_1)^(kp) exp(-C_anchor/a).          (T1)

Indeed `P=(K_0+K_1)/2>=sqrt(K_0 K_1)`, while the colored priors are `u_i^k K_i/2`; integrating the resulting square-root Gaussian affinity gives T1. There is no requirement that `k f_i(entrance)` tend to zero. In particular

    E(0)^(1/(kp)) >= (1-1/H)^2
        exp[-C_anchor/(a kp)-2 log(2)/k].                    (T2)

For

    a=a_k=k^(-s),                 0<=s<1,                    (T3)

the last exponential tends to one. Thus the initial ROOT remains close to one after first choosing H large, even though the initial entropy itself need not have a positive lower bound independent of k. The classical stage may remain fixed throughout this limit. This is a precise alternative to the fixed-coarse-covariance premise in the original SNC statement, not a claim that its original uniform coarse bound holds for shrinking covariance.

## 2. The stopped-floor criterion survives this thinning

Use the usual kinetic covariance family multiplied by `a_k`; in physical coordinates its velocity width is at most `C sqrt(a_k) tau^(1/sigma)` and its spatial width is at most `C sqrt(a_k) tau^(1+1/sigma)`, where `tau=T-t`. Fix `0<p<=1/4` and `L_0>0`, and put `beta=kp/H`.

Since `a_k<=1`, NCF's uniform native fine-face estimate still gives

    E(t)<=C_(beta,p) tau^(q/sigma),
    q=beta c_phi/(2 log 2),
    log C_(beta,p)<=C_p[1+beta+beta log(1+beta)].               (T4)

We have simply enlarged the widths in this upper bound; no k-dependent covariance factor is hidden in the constant. It is not necessary to use the stronger thin-width factor from NCV35.

Suppose the COMPLETE actual physical-current plus covariance-copy estimate, after the exact scalar source is separated, satisfies on `E>=exp(-L_0 k)`

    E' >= -gamma_k E/tau -(2kp C/H) E^(1-1/(kp)),
    gamma_k [1+log(1+k)]/k ->0.                              (T5)

Then the native contradiction family is excluded. Here T5 is an EXTRA current premise, not a conclusion of T1--4.

To prove the conditional assertion, first choose H so large that `(1-1/H)^2` is strictly above `exp(-L_0/p)` and `2CT/H` is small compared with their gap. For large k, T2 implies `E(0)>exp(-L_0 k)`. The first floor crossing `t_*` exists by T4. Exactly as in SNC,

    log(T/tau_*)<=C_(p,L_0,T)[H+log(1+k)+1].                  (T6)

For `F=E^(1/(kp))`, integrate T5 only to this crossing, retaining its true value:

    E(0)^(1/(kp))-exp(-L_0/p)
       <=gamma_k/(kp) log(T/tau_*)+2CT/H.                    (T7)

T2, T5 and T6 contradict T7. The order is H and source collar, then classical stage, then k. Any already fixed strictly small source-error margin is included in C; it is not multiplied by k after taking the root.

EFS supplies the PHYSICAL part of T5 with

    gamma_k^physical <= C a_k^(-sigma/2) k^(1-sigma/2)
                     = C k^(1-(1-s) sigma/2).                (T8)

For every s<1 this is strictly sublinear and satisfies the logarithmic condition. The actual copy remains separate.

## 3. The Gaussian base slot need not have its own positive reserve

The following identity is valid for every finite same prior and Gaussian covariance; no native source is needed. Write

    P=K mu,  a_i=K(u_i^k mu),
    R=P^(1-2p)a_0^p a_1^p,  E=int R,
    g_*=L^T grad log P,  g_i=L^T grad log a_i,
    g_R=(1-2p)g_*+p(g_0+g_1),
    kappa=||Gamma^(-1/2)L||.

All vector norms below are in the d physical mark directions. Gaussian log-semiconvexity and integration by parts give

    int R g_R dot g_* = -int R tr(L^T D^2 log P L)
                       <= d kappa^2 E.                      (T9)

The equality may first be taken with compact cutoffs. JEM's original-noise moments make the score products integrable; the lower Hessian bound and vanishing cutoff errors give the displayed upper inequality without assuming an upper Hessian bound for P.

Since `1-2p>=1/2`, Young's inequality in T9 bounds the base-score square by a constant times `kappa^2 E` plus the colored-score squares. Consequently the ordinary geometric entropy Fisher in the L directions satisfies

    V_L=int R[(1-2p)|g_*-g_R|^2+p sum_i|g_i-g_R|^2]
        <=C_p[kappa^2 E + sum_i int u_i^k phi_i
                                   E_(Q_(i,z))|B|^2 dmu],   (T10)

where

    phi_i=K^*(pR/a_i),
    Q_(i,z)(dy)=K(y-z)(pR/a_i)(y)dy/phi_i(z),
    B=L^T Gamma^(-1)(Y-z).

The literal factor p is included: `u_i^k phi_i mu` is p times the colored source marginal of JEM's joint law. The colored-score estimate in T10 is conditional Jensen at the original source/output joint law. No receiver posterior, original row, or source carrier is replaced.

Thus a positive reserve for the colored joint-noise moment can pay the nontrivial part of the covariance copy. A separate base-slot fractional reserve is unnecessary; the remaining base term costs only a structural `E/tau` for the kinetic covariance below.

## 4. A conditional good-headroom absorption for sigma>1

Assume `1<sigma<2`. Fix exponents

    0<=delta<min(1/2,1-1/sigma),
    2/sigma-1+2delta < s < 1.                                (T11)

Take T3 and define each active source's logarithmic headroom

    h_i=(k-1)log(1/u_i).

Call the source good when `h_i<=k^delta`. For large k this lies in FHR's range `h_i<=eta_0 sqrt(k)`. Retaining FHR on good sources and GNP/EFS on the other sources gives the complete physical lower bound

    J_physical >= c k^(-delta sigma)
        sum_i int_good u_i^k phi_i E_Q |B|^sigma dmu
                    -C kappa^sigma k^(1-sigma/2) E.          (T12)

The base contribution is included in the last term. To justify T12, the good-source FHR loss is at most `C kappa^sigma k^(delta(1-sigma/2)) sum_i int u_i^k phi_i`, while the bad-source negative part is bounded by the same nonnegative integrals used in EFS. Their sum is bounded by the displayed EFS-scale loss. All true jump marks remain present.

For the standard kinetic covariance there are fixed constants with

    kappa <= C a_k^(-1/2) tau^(-1/sigma),
    adverse copy <=C a_k tau^(2/sigma-1) V_L.                 (T13)

On the entropy floor, JEM also gives a true relative tail estimate. Choose A sufficiently large depending on p,L_0. Then

    sum_i int u_i^k phi_i
        E_Q[|B|^2 1_(|B|>A kappa sqrt(k))]dmu
                      <=C kappa^2 E exp(-k).                (T14)

Indeed `|B|<=kappa |xi|`, and the absolute JEM exponential moment in `cp|xi|^2` beats the factor `M/E<=exp(L_0k)` at the indicated threshold. T14 holds on both good and bad sources; no conditional Gaussian tail is postulated.

On the remaining good-source region,

    |B|^2 <=(A kappa sqrt(k))^(2-sigma)|B|^sigma.

Multiplication by the copy coefficient in T13 costs at most

    C a_k^(sigma/2) k^(1-sigma/2)
      =C k^(1-sigma/2-s sigma/2)

times the good fractional moment. T11 makes this smaller than half of the positive coefficient `c k^(-delta sigma)` in T12 for large k. Thus the good-source square copy is genuinely absorbed.

Define the remaining BAD-headroom square moment

    S_bad(t)=sum_i int_(h_i>k^delta) u_i^k phi_i
                                      E_Q |B|^2 dmu.         (T15)

Combining T10--14 yields the actual conditional interface

    J_physical + J_copy
       >= -C[1+k^(1-(1-s)sigma/2)] E/tau
          -C a_k tau^(2/sigma-1) S_bad(t).                   (T16)

No sourcewise good-headroom assumption has been imposed on the bad region. The exact scalar source must still be added as in T5.

Consequently, the additional SAME-law bound

    a_k tau^(2/sigma) S_bad(t) <= b_k E(t),
    b_k[1+log(1+k)]/k ->0                                   (T17)

on the floor would close T5, hence exclude the native family for sigma>1. T17 is a sharply identified remaining obligation, not a consequence of the known native height ledger.

## 5. Why the last condition has not been proved

The entropy floor alone gives only the crude `a_k tau^(2/sigma) S_bad<=C k E`, which is linear and insufficient. The good-height condition in physical units is approximately `f_i<=H k^(delta-1)` when H is fixed; it SHRINKS as k grows. An ordinary first-moment bound for original height does not place the actual Euler law in that region.

Likewise FHR's absolute bad-height estimate cannot be divided by an arbitrarily small E without paying its exact floor factor. The root-entrance observation licenses k after the classical stage; it does not license replacing `(1+h)^(-sigma)` by a fixed positive constant on all active sources. No such replacement occurs in T12--17.

At sigma<=1 the interval T11 is empty. This is a limitation of this particular amplitude/partial-reserve comparison, not a counterexample to the target or to some different current mechanism. The complete native covariance-copy estimate remains open in every order.
