# Relative-density coherence and the remaining posterior circulation

Author: `/root/compactness_rigidity`, 2026-10-25. These are exact
transport identities in the smooth, conservative, finite-first-moment
setting of NDP and SBN. They do not close the density estimate.

Dependencies: `normalized_density_pair_probe_20261025.md`, frozen
`356625aaa41416d3491ef8848f78f7bf795e50c7`; and
`secant_density_bony_20261025.md`, frozen
`ca851d4ec1113bdca884d75ad2d0ab932bb31d99`.
The relative-secant subtraction was developed by `kinetic_abp` in
`secant_endpoint_density_drop_20261025.md`. The present note supplies
its exact local-coherence counterpart, including a positive threshold.

## RCT1. General density normalization

Write `f=m pi`, `b=int v pi`, and, for the even coherence bump psi,

\[
 J=\iint\psi((v-w)/r)\pi(dv)\pi(dw),\qquad
 B=m^2J,\qquad \zeta=1-\psi.
\]

Let Phi be a C1 function on positive densities, with all integrals
below finite and spatial boundary terms vanishing. Set

\[
 I_\Phi=r^\sigma\int\Phi(m)J\,dx.
\]

Only the transport contribution is denoted by T below. Then

\[
 \begin{split}
 r^{-\sigma}T I_\Phi
 ={}&\int(3\Phi-m\Phi')J b_x\,dx\\
 &-2\int {\Phi\over m^2}
       \iint\psi((v-w)/r)(v-b)f_x(dv)f(dw)\,dx.
 \end{split}                                      \tag{RCT1.1}
\]

Proof: put `F(m)=Phi(m)/m^2`. Transport gives `m_t=-(mb)_x`
and `B_t=-2 int int psi v f_x f`. Separating v=b+(v-b),
integrating the b B_x term, and cancelling the b m_x terms gives
`(F-mF')B b_x`, which is `(3Phi-mPhi')J b_x`.

Since `int(v-b)f_x(dv)=m b_x`, the complementary form is

\[
 \begin{split}
 r^{-\sigma}T I_\Phi
 ={}&\int(\Phi-m\Phi')b_x\,dx\\
 &-\int(3\Phi-m\Phi')J_\zeta b_x\,dx\\
 &+2\int{\Phi\over m^2}
       \iint\zeta((v-w)/r)(v-b)f_x(dv)f(dw)\,dx,
 \end{split}                                      \tag{RCT1.2}
\]

where `J_zeta=1-J`. Collisions preserve m, so the collision part
only differentiates J. In particular for Phi>=0 the NDP collision
coercivity becomes

\[
 (I_\Phi)'_{\rm collision}
 \le-c\int\Phi(m)dx+C\int\Phi(m)E\chi((V-W)/r)dx.
                                                        \tag{RCT1.3}
\]

These formulas do not differentiate a velocity coefficient. Spatial
source smoothing and its source-conditioned kernel can therefore be
used exactly as in NDP. Arbitrary spatial boundary loss is not included.

## RCT2. Exact cancellation of the q=1 part on a density slab

Fix H>0, epsilon=q-1 in (0,1), and

\[
 \Phi_H(m)=m^q-H^\epsilon m.
\]

Then

\[
 \Phi_H-m\Phi_H'=-\epsilon m^q,\qquad
 3\Phi_H-m\Phi_H'=2\Phi_H-\epsilon m^q.       \tag{RCT2.1}
\]

Thus RCT1.2 has exactly the pure mass-compression term
`-epsilon int m^q b_x`. Its other terms have coefficients
Phi_H or `2Phi_H-epsilon m^q`. On any fixed ratio slab
`K^(-1)<=m/H<=K`,

\[
 |\Phi_H(m)|+|2\Phi_H(m)-\epsilon m^q|
       \le C_K\epsilon m^q.                       \tag{RCT2.2}
\]

This is the local coherence counterpart of subtracting
`H^(q-1) B_(h,r,1)` from the q-normalized secant functional.
It cancels the order-one q=1 circulation only where the density ratio
is controlled. The signed Phi_H cannot be inserted into the one-sided
collision bound RCT1.3 below H.

There is a positive version that needs no moving spatial endpoints:

\[
 \Phi_H^+(m)=m(m^\epsilon-H^\epsilon)_+.
\]

For this locally Lipschitz function, the first-order chain rule gives
RCT1.1--2 with almost-everywhere derivatives and

\[
 \Phi_H^+-m(\Phi_H^+)'=-\epsilon m^q1_{m>H},\qquad
 3\Phi_H^+-m(\Phi_H^+)'=2\Phi_H^+-\epsilon m^q1_{m>H}.
                                                        \tag{RCT2.3}
\]

One can equivalently approximate the positive part by smooth functions
and pass in the first-order terms. No derivative of a spatial indicator
is being discarded: the first-order Lipschitz chain rule already
accounts for this fixed density threshold. On a set where m=H with
positive measure the derivatives of m vanish almost everywhere, so the
choice of derivative of the positive part at zero is immaterial.
The collision bound RCT1.3 is valid for Phi_H^+.

However Phi_H^+ is not O(epsilon m^q) uniformly on m>H. As m/H tends
to infinity its ratio to m^q tends to one. Thus this positive threshold
does not by itself pay the tail circulation or the secant collision.
If H is made time dependent, the derivative divided by r^sigma gains a term
`-epsilon H^(epsilon-1) H' int_{m>H} m J` occurs; if H depends on x,
spatial integration by parts produces further terms. Neither change
is included above.

## RCT3. The q=1 transport is an actual posterior circulation

For clarity first take a spatially constant m on a periodic spatial
domain, and write

\[
 M_\psi=\iint\psi((v-w)/r){v+w\over2}\pi(dv)\pi(dw).
\]

Separating the symmetric and antisymmetric parts of v in RCT1.1,
and integrating the derivative of M_psi, gives at q=1

\[
 {T I_m\over r^\sigma m}
 =\int\left[J b_x-
   \iint\psi((v-w)/r)(v-w)\pi_x(dv)\pi(dw)\right]dx.
                                                        \tag{RCT3.1}
\]

For general m the corresponding formula is

\[
 {T I_m\over r^\sigma}
 =\int m\left[Jb_x-\iint\psi((v-w)/r)(v-w)
                  \pi_x(dv)\pi(dw)\right]dx
   +\int m_x(bJ-M_\psi)dx.                         \tag{RCT3.2}
\]

In particular the q=1 contribution need not vanish or have either
sign. A finite-dimensional test makes this explicit. Take velocities
0,1,2 with probabilities p0,p1,p2, and choose r so that psi vanishes
on the nonzero velocity differences. Then

\[
 J=p_0^2+p_1^2+p_2^2,\quad b=p_1+2p_2,
 \qquad T I_m/(r^\sigma m)=\oint J\,db.           \tag{RCT3.3}
\]

On the simplex p2=1-p0-p1, the exterior derivative of this one-form is

\[
 dJ\wedge db=2(3p_1-1)\,dp_0\wedge dp_1.        \tag{RCT3.4}
\]

For the positively oriented circle
`p0=P0+a cos x`, `p1=P1+a sin x`, with all probabilities positive,
Green's formula therefore gives exactly

\[
 \oint J\,db=2(3P_1-1)\pi a^2.                  \tag{RCT3.5}
\]

Choose P1 different from 1/3. Reversing the spatial parametrization
reverses the sign. Narrow smooth velocity packets give the same
nonzero sign by continuity. This is an instantaneous transport-algebra
diagnostic, not a solution counterexample. Constant m is used on a
periodic domain only to isolate the local circulation; it is not an
extra hypothesis on the target problem.

## RCT4. Why the small-interval limit is not the needed cancellation

At identical spatial bases, the averaged odd reciprocal collision in
SBN vanishes by exchanging the two copies. The same exchange makes
the diagonal average of its combined secant interior flux vanish.
Indeed the pointwise limiting brace is

\[
 b_x-{m_x\over2m}(v+w-2b),
\]

which is symmetric in v,w, whereas g_r(v-w) is odd. For fixed r and
smooth fields, the R and C integrals consequently vanish as h tends
to zero. Their rates may depend on the smooth fields. The fine
diagonal term and the outer-cutoff term have the same nonzero local
limit and cancel. This is consistent with B_(h,r,q) tending to zero.

RCT3 shows that the q=1 local-coherence transport need not share this
zero limit. Hence simply taking the small-h limit of the secant balance
does not cancel it. A finite-scale identity, a paid density-level
decomposition, or another signed mechanism is still needed. This note
provides no uniform Lq bound and no resolution of the target estimate.
