# A full even-row Gaussian Brier clock with the true killing debit

Date: 2026-11-17 UTC. Author: `/root/alternative_route`.
Identifier: **GBC27**, version 1.
Status: exact auxiliary current inequality; independent audit requested.
The unrestricted target is not resolved.

The positive quadratic in the paired Gaussian likelihood pays the
backward-copy Fisher term directly. No conditional coefficient
gradient, Taylor remainder, or matrix-potential monotonicity is used.
The result is a linear 1/(T-s) Brier clock. Its true exit debit is
bounded, but the resulting fine-width power lower bound is too weak
to absorb GGF's presently available gray-exit mass.

## 1. Actual law, covariance, and original bit

Let an ACTUAL kinetic law on a finite strip have X'=V, no continuous
velocity martingale, zero canonical velocity drift, and predictable
increment-even multiplier

    q_s(w)=q_s(-w),       0<lambda<=q_s(w)<=Lambda,
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.                 (GBC1)

The multiplier may retain its actual latent history. A common Borel
state row is a special case; no new law or projected-law identification
is made. Keep an immutable original bit I. An alive submeasure may be
formed by an actual stop, including all true receiving exits, without
conditioning on future survival.

Use free-transport coordinates Z_s=(X_s-sV_s,V_s) and L_s=(-s Id,Id)^T.
Put a=(2-sigma)/sigma, r=T-s, R=r^(1/sigma), and use the weighted GSP
covariance

    K_(s,T)=int_s^T (T-u)^a L_u L_u^T du,
    C_(s,T)=2 theta K_(s,T),                              (GBC2)

where theta>0 will be chosen structurally below. C is the ACTUAL
Gaussian covariance. Consequently

    partial_s C=-2theta r^a L_sL_s^T,
    L_s^T C^(-1)L_s=(a+2)theta^(-1)R^(-2) Id.             (GBC3)

Observe Y=Z_s+C^(1/2)xi with independent standard Gaussian xi. Let
P_i=mu_s^i*p_C, P=P_0+P_1, u=P_1/P and

    B(s,T)=int P u(1-u).                                 (GBC4)

These are homogeneous finite-measure quantities. Original birth S may
be retained as an observed coordinate and the whole argument applied
fiberwise before integrating its original positive weights.

## 2. The exact paired Gaussian likelihood supplies a positive square

For z a latent free-transport state and y an output define

    zeta=L_s^T C^(-1)(y-z),
    h_w=C^(-1/2)L_s w.

The exact even pair is

    [p_C(y-z-L_sw)+p_C(y-z+L_sw)]/[2p_C(y-z)]-1
           =exp(-|h_w|^2/2) cosh(zeta.w)-1.                (GBC5)

Split this into
exp(-|h_w|^2/2)[cosh(zeta.w)-1] minus
1-exp(-|h_w|^2/2). The first term is nonnegative for EVERY mark.
On |w|<=bR it is at least

    (1/2) exp[-(a+2)b^2/(2theta)] (zeta.w)^2.

Since

    int_(|w|<=bR) ww^T nu(dw)
       =c_(d,sigma)(bR)^(2-sigma) Id,
    c_(d,sigma)=|S^(d-1)|/[d(2-sigma)],

the complete physical observed collision source F_i obeys pointwise

    F_i(y)>=c_+ r^a int p_C(y-z)|zeta|^2 dmu_s^i(z)
                         -C_- r^(-1)P_i(y),              (GBC6)

where

    c_+=(lambda c_(d,sigma)/2)b^(2-sigma)
                      exp[-(a+2)b^2/(2theta)],
    C_-=C_(d,sigma) Lambda[(a+2)/theta]^(sigma/2).          (GBC7)

The negative term integrates the ENTIRE receiving tail:

    int [1-exp(-|h_w|^2/2)] nu(dw)
                   =C_(d,sigma)[(a+2)/theta]^(sigma/2)/r.

Thus no large-mark deletion or receiver cutoff occurs in GBC6.
At a finite annular truncation this is direct algebra; monotone bounds
for the nonnegative square and the integrable negative part give the
stated full-mark inequality. At a positive observation floor all
subsequent Gaussian pairings are legitimate. No density of mu_s is
required.

## 3. Positive Brier first variation and exact copy cancellation

The Brier differential in a colored source F is

    D B[F]=int[u^2 F_0+(1-u)^2 F_1].                      (GBC8)

Its coefficients are nonnegative. Writing e=I-u(Y), GBC6 therefore
gives the complete physical bound

    partial_s B|physical
        >=c_+ r^a E[e^2|zeta|^2]-C_- B/r.                 (GBC9)

The Gaussian covariance is simultaneously shrinking by GBC3. Its
exact contribution is

    partial_s B|copy
        =-2theta r^a int P |D_su|^2,
    D_s=L_s^T grad_y.                                    (GBC10)

Gaussian posterior differentiation gives
D_su=-E[e zeta|Y]. Conditional Cauchy--Schwarz, with NO division by
the posterior ambiguity, yields

    int P|D_su|^2 <=E[e^2|zeta|^2].                       (GBC11)

Choose first a sufficiently small structural b>0 and set

    theta=(lambda c_(d,sigma)/16)b^(2-sigma),
    (a+2)b^2/(2theta)<=log 2.                             (GBC12)

The second condition can be met because b^2/theta is a structural
constant times b^sigma. Then c_+>=4theta, and GBC9--11 leave a
nonnegative residual square. In particular

    partial_s B(s,T)>=-C_- B(s,T)/(T-s)                   (GBC13)

for the complete original even law with no killing. All contrast is
allowed; b,theta,C_- depend only on the declared structural tuple.
The same argument would work with any choice c_+>=2theta.

This is a first-variation calculation for a concave homogeneous risk,
not a subtraction of two absolute-density estimates. It specifically
uses the Gaussian likelihood's POSITIVE quadratic before discarding
the rest. Bounding the whole physical collision from below only by
its negative rate would lose the cancellation in GBC10.

## 4. True exits have a bounded Brier debit

Let kappa^i(dt,dz) be the actual exit measure of an alive law. Its
linear forward equation is dmu^i=A_s^*mu^i ds-dkappa^i, with a
separately declared source if relevant. Let k_i denote its Gaussian
observed measure. On the nonatomic part, its exact Brier loss is

    dB|exit=-int u^2 dk_0-int(1-u)^2 dk_1.

Thus its absolute debit is at most dk_0+dk_1 integrated in y, namely
the TRUE killed mass. At a time atom apply the same formula integrated
along P_i^v=P_i^- -v h_i, 0<=v<=1, where h_i is the observed mass
removed. The derivative is still between zero and one, so the same
bound holds. This is the secant convention of GGF v2.

Let K(ds)=sum_i kappa^i(ds,all phase). Combining this with GBC13 gives
the distributional/BV inequality

    dB(s,T)>=-C_- B(s,T)/(T-s) ds-dK(s).                   (GBC14)

A positive colored birth source has a nonnegative Brier first
variation and may be retained or discarded with its favorable sign.
If a source and an immediate receiving kill share an atom, apply
the linear source and removal in their actual order. A killed source
receiver is not replaced by an unrestricted product draw.

For a jump exit, the receiver gain in the full physical source and
the receiver sink cancel exactly at the linear level. GBC14 remains
valid without pretending these are two different physical events.
The estimate intentionally gives the whole sink its bounded debit;
an improved native joint estimate could be stronger.

## 5. The exact integrated consequence, and its present limitation

For s_0<s<T, multiplying GBC14 by (T-s)^(-C_-) gives

    B(s,T)>=((T-s)/(T-s_0))^(C_-) B(s_0,T)
       -int_(s_0,s] ((T-s)/(T-v))^(C_-) dK(v).              (GBC15)

The endpoint convention includes any initial removal in the initial
measure. With K=0 this is an explicit power lower bound at a shrinking
kinetic Gaussian width, on the actual full row. With killing the
integral is bounded by the total killed mass, but that bound can be
much larger than the power term.

In GGF's concrete scale choice, delta_alpha=alpha loglog(1/alpha)
and R_f=log(1/alpha)^(-K_f), the surviving fine risk is O(alpha).
However the present gray mass estimate is O(1/loglog(1/alpha)), while
the positive term in GBC15 is only a fixed negative power of
log(1/alpha). The available killing estimate is therefore insufficient
to contradict the fine face. More generally, separation forces a
Gaussian floor exponentially small in delta_alpha/alpha, whereas the
available gray mass is only its reciprocal first power. No improved
communication theorem follows from this particular Gronwall estimate.

The precise next obligation is an estimate for the joint killed
collision/current stronger than the total-mass sink bound, or a signed
potential mechanism replacing the power clock by a one-fine-edge
bound. GGF's stopped-endpoint own-color fidelity is an additional
native input for that task; it is not discarded here.

## Sources and scope

- GSP27 v2, `alternative_gaussian_small_mark_power_remainder_and_scale_potential.md`,
  `094d26f47151a5b4b26024487a78dfb04cc01000`, for the exact weighted
  covariance and leverage. Its Taylor theorem is not needed in GBC6.
- GGF27 v2, `alternative_expanded_gray_gaussian_fine_faces_and_exit_current.md`,
  `1586efce4a48fbcfa1844ca5ee67918e88cb2065`, for the actual gray stop,
  original flips, and atomic removal convention.
- BGR27 v2, `alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
  `bd492bf2be595774ac9e6634a668012f8a67462c`, for the posterior derivative
  convention and direct full-phase native budget.
- GLG27, `root_localized_reciprocal_ground_change_and_gaussian_path_tails.md`,
  uses the same elementary Gaussian even-pair lower bound for a
  different purpose, namely the natural-ground potential. GBC applies
  that pairing to a whole observed binary population and keeps its
  positive quadratic to pay the backward-copy term.

The theorem above concerns the ORIGINAL increment-even law. The full
natural row is generally noneven and has its canonical drift; GBC13
is not asserted for it without a separate complete ground calculation.
