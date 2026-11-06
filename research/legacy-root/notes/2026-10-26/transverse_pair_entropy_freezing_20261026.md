# Width-uniform freezing of endpoint colors on a transverse original tube

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; separate audit pending.

Inputs read completely: PET `pair_entropy_crossing_probe_20261026.md`,
frozen `6319f99ce6dc295f32bbd574513d864d98516be5` (including PET4b); TSU frozen
`3a66307e5cc5bd112211ff340f588a51b1ae3d6c`; and TCC frozen
`db7ed3f1089b2f19737af468ee50e220288c6c6e`.

PET's smooth-strip signed freezing costs O(delta) before normalization.
A transverse velocity gate improves this to O(l sqrt(delta)). Thus
endpoint colors can be frozen with a vanishing normalized error uniformly
in the strip width. The scalar receiving collision flux is still present.

## TPF1. Exact setting and statement

Use the original pair, common physical clock, retained stop, and classical
testing interface of LCO/PET. Write z_i=f(S_r,X_i,V_i), with
0<=z_i<=1 and

    dz_i=dM_i+b_i dr,  |b_i|<=eta,
    E([M_0]_tau+[M_1]_tau)<=C_E delta,
    E[z0(rho)+1-z1(rho)]<=2delta

for every stopping time rho<=T. Assume eta T<=delta<=1. Alive source
velocities and receiving velocities are bounded in fixed admitted compact
sets. All receiving tube states below lie in the equation domain.

Let F(c,z0,z1) be C2 with bounded indicated derivatives on [0,1]^3, and
put F_bar(c)=F(c,0,1), G(c,z)=F(c,z)-F_bar(c). Then

    |G(c,z)|<=C_F [z0+1-z1],
    |D_z G|+|D_z^2 G|+|G_c|<=C_F.

Fix a nonnegative smooth spatial cutoff chi supported in a bounded
interval and a nonnegative smooth transverse gate psi supported away
from W=V0-V1=0. Let w be adapted, continuous, of finite variation, with
deterministic bounds ||w||infinity<=W0 and TV(w)<=W1. Define the oriented
signed freezing error

    E_l=E integral_0^tau w(r) chi((X0-X1)/l)psi(W_r)
          integral H_U(u) integral_(X0)^(X1)
          [F_c(f(S_r,x,u),z(r))-F_c(f(S_r,x,u),0,1)]
                            L_K f(S_r,x,u) dx du dr.

Here H_U is any fixed bounded compactly supported receiving probability
density. For 0<l<=1,

    |E_l| <= C l [sqrt(delta)+delta log(e/delta)]
           <= C' l sqrt(delta).                    (TPF1.1)

Constants depend on the stated structural, cutoff, source-range, clock,
and F bounds. They do not depend on l, individual classical derivatives
of f, or the receiving collision amplitude.

## TPF2. Product identity and the transverse source boundary costs

Apply the exact PET product identity to

    w(r) chi(Y_r/l)psi(W_r) B_G(r,u),
    B_G(r,u)=integral_(X0(r))^(X1(r)) G(f(S_r,x,u),z(r))dx.

The retained receiving collision coefficient is exactly the one in E_l.
On the support of chi or chi', the tube length is at most C l, and

    |B_G(r,u)|<=C l Z_r,  Z_r=z0(r)+1-z1(r).

The moving endpoint boundary action is bounded in absolute expectation
by C E integral chi(Y/l)psi(W)Z_r dr. TCC3 gives C l delta log(e/delta).

Differentiating chi introduces chi'(Y/l)Y'/l times B_G. On psi's support
|Y'|=|W| is bounded. Choose a fixed nonnegative smooth spatial cutoff
dominating |chi'|. TCC3 applied to that cutoff bounds this additional
term by C l delta log(e/delta) as well. This step uses the source gap
on the transverse clock, not a bound on the number of strip crossings.

The initial and retained terminal products cost C l delta by the full
optional gap budget. Variation of w costs C l W1 delta: the same
inverse-variation stopping-time argument as PET4.3 applies to Z, since
|chi psi B_G|<=C l Z. All source drifts and the interior PDE source
term cost C l eta T<=C l delta. The z-Hessian Taylor remainder costs
C l delta by the original two-martingale bracket budget, just as in PET2.

## TPF3. The velocity gate and its jump cross term

The extra gate has exact decomposition

    d psi(W)=L_joint psi(W)dr+dM^psi.

TSU1 gives uniform bounds on both |L_joint psi| and its squared jump
rate. It uses the FULL even marginal kernels, including all correlated
common events, rather than assigning zero drift to individual channels.

The term chi B_G L_joint psi has expected absolute integral at most
C l integral_0^T E Z_r dr<=C l T delta. This estimate covers jumps into
the gate from outside; it is not restricted to the support of psi.

At a source velocity jump the interior receiving field and positions
are unchanged. Hence

    |Delta B_G|<=C l (|Delta z0|+|Delta z1|)

where chi is nonzero. The exact product jump cross term is
Delta psi(W) Delta B_G. Its total expected absolute value, after the
bounded chi and w weights, is at most

    C l [E integral_0^tau Gamma_joint(psi)dr]^(1/2)
        [E([M_0]_tau+[M_1]_tau)]^(1/2)
      <= C l sqrt(delta).                         (TPF3.1)

The whole jump Delta B_G is used here, so its Taylor remainder is not
discarded. The separate PET Taylor term remains accounted for in TPF2.
The corresponding stopped martingale integrals have zero expectations;
all primitive coefficients are bounded by C l. Summing these exact
product terms proves TPF1.1. The assertion here uses the original
pure-jump paths; no additional continuous-martingale extension is needed.

## TPF4. Normalized consequence and remaining obligation

For TSU's weighted original near-meeting record, m_l is comparable to l.
Thus the signed receiving collision flux of any smooth dynamic endpoint-
color entropy in this class differs from its frozen scalar entropy by
at most C sqrt(delta) AFTER normalization, uniformly in l.

This improves the width dependence of PET's original freezing estimate.
It does not cancel the scalar entropy's collision flux, bound arbitrary
small receiving increments, or improve the receiving-fiber deficit
delta/m_l merely from source-color sampling. Those remain distinct
obligations. No same-time target Holder conclusion is asserted.
