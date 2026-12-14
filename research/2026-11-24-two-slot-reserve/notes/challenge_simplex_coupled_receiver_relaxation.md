# The exact simplex retains a coupled receiving penalty

Date: 24 November 2026 UTC. Author: `/root/reserve_challenge`.
Identifier: **SCR38**.
Status: exact finite-mark algebra and local Hessian calculation; no full
stable reserve is proved. The observations apply to any fixed finite number
of slots, including the proposed three-slot gray completion.

## 1. Same-prior objective and scope

Use QSE37, blob `ffc8eb9089f566b50757e9585d72eb0c371b3139`, summed over
`n>=2` slots on one prior and one Gaussian. Let `m=2/p>2`, `k>0`,
`c=(k+1)/k`. At a fixed old source write

    pi_i=2B_i s_i^(m-1)=2k(v_i-s_i),
    C_i=B_i s_i^m, chi_i=B_i s_i^(m-2),
    Psi_i=c[(1-p)J_i+pC_i+k(v_i-s_i)^2].

Assume the native vector is an exact simplex at the old source and its true
receiver:

    v_i>=0, v_i'>=0, sum_i v_i=sum_i v_i'=1.                         (S1)

No disjointness is assumed. Each receiver source is the canonical QSE
source for its own true native feature. The exact physical coefficient is

    P_Q=sum_i[Psi_i'-Psi_i-c pi_i(v_i'-v_i)].

For a declared constant `C_E>0`, allow the original full native energy
debit `C_E k sum_i(v_i'-v_i)^2`. Every statement below is pointwise in the
original source and true physical mark; no source population is refitted.

## 2. Exact elimination of the simplex native displacement

Let `x_i` denote a proposed receiving source, `z_i=x_i-s_i`, and
`d_i=v_i'-v_i`. QSE's completed-square identity gives exactly

    P_Q/c=(1-p)sum_i(J_i'-J_i)
       +sum_i[pB_i' x_i^m-pC_i-pi_i z_i+k(z_i-d_i)^2].               (S2)

The native simplex imposes `sum_i d_i=0`. Define

    theta=C_E/(c+C_E),  0<theta<1,
    z_bar=(sum_i z_i)/n.

The unconstrained affine minimization has the exact value

    min_(sum d_i=0) {c k|z-d|^2+C_E k|d|^2}
      =c k[theta|z|^2+(1-theta)(sum_i z_i)^2/n].                     (S3)

Indeed decompose `z=z_perp+z_bar 1`. The optimum is
`d=(1-theta)z_perp`; the common component of z cannot be removed by an
admissible native displacement. The true bounds `0<=v_i+d_i<=1` only
increase this minimum.

Consequently

    P_Q+C_E k|v'-v|^2 >= c R_simplex,

where

    R_simplex=min_(x_i>=0) {
      (1-p)sum_i(J_i'-J_i)
      +sum_i[pB_i' x_i^m-pC_i-pi_i(x_i-s_i)]
      +k theta|x-s|^2+k(1-theta)(sum_i(x_i-s_i))^2/n }.              (S4)

This is an honest lower relaxation, with the original old source,
receiving B/J values and complete physical mark retained. It makes no
assertion that the actual receiver attains the relaxed minimum. It can be
integrated against any remaining positive part of the actual physical row;
the energy debit is paid only once on the original history.

Dropping the last term of (S4) yields the separate per-slot QRR penalties
`K_0=k theta`. The exact simplex supplies the additional positive rank-one
term. An independent per-slot minimization loses it.

## 3. Unique minimizer and mark-zero normalization

The objective in (S4) is strictly convex on the nonnegative orthant due to
`k theta|x-s|^2`; its coercivity yields a unique minimizer. At the zero mark
`B_i'=B_i`, `J_i'=J_i`, it is exactly `x=s`, because `pi_i=2B_i s_i^(m-1)`.
The value is zero. At a zero source slot with v_i=s_i=pi_i=0, the
orthant constraint must be retained; the Hessian formula below is stated
only on positive active slots or through a justified positive regularization.

## 4. Exact coupled local Hessian

Fix a physical direction D and positive old active sources. Put

    ell_i=D log B_i,
    a_i=s_i^(m-1)B_i,
    d_i=(m-1)chi_i+k theta,
    eta=k(1-theta)/n,
    z_i=a_i ell_i.

Here d_i is a Hessian diagonal, distinct from the native displacement in
Section 2. The receiver Hessian at the zero mark is

    H_xx=2[diag(d_i)+eta 11^T],

and the source/physical mixed derivative vector is `2z`. Therefore

    D^2 R_simplex
      =sum_i[(1-p)D^2J_i+p s_i^m D^2B_i]
              -2 z^T[diag(d_i)+eta 11^T]^(-1)z.                    (S5)

Sherman--Morrison gives the exact additional credit

    D^2 R_simplex
      =sum_i[(1-p)D^2J_i+p s_i^m D^2B_i]
       -2 sum_i z_i^2/d_i
       +2 eta (sum_i z_i/d_i)^2/[1+eta sum_i 1/d_i].                (S6)

This reconstructs the mixed derivative, receiver inverse Hessian and
positive rank-one correction explicitly. The correction can vanish when
the weighted source scores cancel. It cannot by itself be asserted to
control every high-response direction.

After integration against the same original prior, the first bracket in
(S5) is the sum of the literal Gaussian Fishers, exactly as in QRH37
(`862284cea9f73b665837f936cc8092a7d61199ae`). Turning (S6) into a coercive
stable reserve still needs a weighted same-law estimate on the adaptation
term, and finite shifts/full tails. No local-to-stable implication is
claimed here.

## 5. Relevance and next executable test

The proposed third feature `v_2=1-v_0-v_1` makes (S1) exact without a
square root singularity. GSO38's gray cluster then carries an actual
third color; that static obstruction no longer applies directly. The
newly exposed rank-one term should be retained when testing a full
finite-simplex receiver reserve.

The next concrete challenge is a three-or-more-source configuration with
soft overlapping simplex features and canceling weighted scores in (S6).
Such cancellation only defeats this local rank-one resource; it is not a
counterexample to the full current, which also includes incoming credit
from other source phases and all stable marks.

