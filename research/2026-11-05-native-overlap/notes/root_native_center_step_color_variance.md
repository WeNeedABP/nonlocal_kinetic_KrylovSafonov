# Fresh-center color uncertainty is paid by native Bregman work

Date: 2026-11-06. Author: `/root`. Abbreviation: NCS.
Status: **WRITTEN AUXILIARY PROOF; independent audit requested.**

This is an estimate on the actual NUP split-step scheme. It uses a
conditional fresh Gaussian increment at its actual frozen postflight
fiber, not a conditional density of the old center given position.
It controls microscopic color uncertainty due to that increment.
It does not control deterministic color changes during physical
flight or give time compactness of the full color process.

## 1. Inputs and exact quantity

Use these frozen sources:

- NUP, `native_overlap_union_profile_energy_ledger.md`,
  `41c531a50b51b66026e944c381dbc97957c41284`.
- NBG, `root_native_gaussian_bregman_budget.md`,
  `4e800bf771666424f65c879bafbe8883890a53a2`.
- NCL, `root_native_center_label_variation.md`,
  `e83a29d1bd6b04befbb53aefdbd56c96af15392b`.

Fix b, a finite horizon T, a physical source compact, a bounded
center region, and a height cutoff H. All precede the native index.
Use the exact NUP scheme and stopping convention, with mesh lengths
h_k and maximal mesh size m. For an alive step let `(t_k^+,X_k^+,C_k)`
be the postflight state BEFORE its fresh Gaussian increment. Write

    D_k(c)=inf_v[U_j(t_k^+,X_k^+,v)+b|v-c|^2],
    phi_k(c)=[b|c|^2-D_k(c)]/(2b),
    xi_k~N(0,2h_k I),
    R_k=phi_k(C_k+xi_k)-phi_k(C_k)-u_k dot xi_k.          (NCS1)

The actual postflight active u_k is chosen before xi_k. It is a
subgradient of phi_k, so R_k>=0, and

    E[R_k | preincrement history]
                         =int_0^(h_k) P_s Delta phi_k(C_k)ds. (NCS2)

The postflight height is at most H+1 after sufficiently fine mesh
refinement at each fixed classical native field. Indeed the same
free-flight inequality used in NUP13, with its positive terms
discarded, bounds its upward increment by a structural O(h_k)
plus the fixed-field Taylor remainder. Choose the mesh after the
field to make that remainder smaller than h_k. This is the native
order already used in NUP; no uniform derivative bound is assumed.

NCL therefore supplies a uniform winning-velocity bound and a
uniform opposite-color separation delta>0 on the enlarged center
region. At almost every center there is a unique winner; let I_k(c)
be its zero/one color. On that region NCL's Lipschitz separator and
convex-gradient composition prove the LOCAL measure inequality

    |D_c I_k|<=delta^(-1) mu_k,
    mu_k=Delta phi_k.                                    (NCS3)

For completeness this follows by mollifying the convex phi and the
1/delta-Lipschitz velocity separator: the norm of the derivative
of the smooth composition is bounded by delta^(-1) times the
positive Hessian trace. Testing locally and taking limits yields
NCS3. It is stronger than merely using a global perimeter bound.

Define `I_k^+=I_k(C_k+xi_k)` on a unit enlargement of the controlled
center region. Give it arbitrary values in {0,1} outside. On every
non-exiting step it is the actual post-increment winner's color;
on the exiting step its controlled pre-freeze value is still
well-defined by the same native potential. The extension outside
the enlargement enters only the Gaussian tail below.

## 2. A conditional Gaussian/BV inequality

Suppress k, condition on the preincrement history, and put c=C_k,
h=h_k. Let L>=1 with L sqrt(h)<=1, and set B=B(c,L sqrt(h)).
Let a be the Lebesgue average of I over B. Since 0<=a<=1 and I is
binary, `(I-a)^2<=|I-a|`. The maximum Gaussian density is
`(4pi h)^(-d/2)`. Consequently

    Var[I(c+xi)]
      <=C_d h^(-d/2) int_B |I-a| dc
                      +P(|xi|>L sqrt(h)).

The L1 Poincare estimate on a ball gives
`int_B|I-a|<=C_d L sqrt(h)|DI|(B)`. One may first apply the
usual segment-integration proof to mollifications on a slightly
larger ball and then take a radius limit; the same bound with
mu on the closed ball is sufficient. Using NCS3 and the Gaussian
exponential moment gives

    Var[I(c+xi)]
      <=C_d delta^(-1)L h^((1-d)/2) mu(cl B)
                                      +C_d exp(-L^2/8).   (NCS4)

For h/2<=s<=h and y in cl B, the heat kernel obeys

    p_s(y-c)>=(4pi h)^(-d/2) exp(-L^2/2).

Integrating this lower bound over s and using NCS2 gives

    E R >=c_d h^(1-d/2) exp(-L^2/2) mu(cl B).

Thus the exact conditional bound is

    Var(I_k^+ | preincrement history)
       <=C_d delta^(-1)L exp(L^2/2) h_k^(-1/2)
               E(R_k | preincrement history)
                                      +C_d exp(-L^2/8).   (NCS5)

It remains true for arbitrarily singular joint past laws of X and C.
The only Gaussian used is the actual fresh increment after their
past and the whole postflight slice have been fixed.

## 3. Uniform time-integrated consequence on the native scheme

Multiply NCS5 by the predictable alive indicator and h_k, then sum
and take expectation. Since `sqrt(h_k)<=sqrt(m)`,

    E sum_alive h_k Var(I_k^+ | preincrement history)
      <=C_d delta^(-1)L exp(L^2/2) sqrt(m) E sum_alive R_k
                                      +C_d T exp(-L^2/8). (NCS6)

NUP13 retains `E sum R_k<=C_(b,T)+o_mesh(1)` uniformly in the
native index and the admitted localization order. For small m
choose `L^2=(4/5)log(1/m)`, increasing L to one only when needed.
Then `L sqrt(m)<=1`, and NCS6 gives

    E sum_alive h_k Var(I_k^+ | preincrement history)
       <=C_(d,b,T,H,compact)
           [1+sqrt(log(1/m))] m^(1/10)+o_mesh(1).        (NCS7)

The o term is taken at each fixed classical field before the
native passage; alternatively select the meshes along the native
diagonal so the retained Bregman mass is uniformly bounded. The
explicit right side then tends to zero uniformly along that
selected diagonal. Variable mesh lengths are allowed.

If `p_k=E(I_k^+ | preincrement history)`, the predictable binary
choice `J_k=1_(p_k>=1/2)` has conditional classification error
`min(p_k,1-p_k)<=2p_k(1-p_k)`. Therefore

    E sum_alive h_k |I_k^+-J_k| ->0                       (NCS8)

in the same order. This is a precise absence of unbudgeted
microscopic random color selection from fresh center noise.

## 4. What has and has not been resolved

An arbitrary adapted threshold that puts its shock at the current
center on every step has order-one conditional color variance and
order h^(-1/2) total Bregman work. NCS excludes that mechanism from
the uniformly budgeted native scheme. It uses both native finite
height separation and the retained positive center work.

The predictable J_k can still oscillate rapidly due to changes of
the physical fiber or its profile in time. NCS8 is not a total
variation estimate for J, nor does it imply that J equals the
initial color. Weak time averaging of such predictable colors can
still produce a mixed limit. Also the constants depend on the
fixed height cutoff through delta; sending that cutoff to infinity
requires its original order and tail bound.

The next needed estimate concerns color changes during physical
flight, or an equivalent source-paid joint trace. It must use the
original off-contact source and full receiver equation. NCS pays
the fresh-center part of that analysis, not the remaining part.
