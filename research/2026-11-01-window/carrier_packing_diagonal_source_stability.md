# Incoming source values approach the physical diagonal uniformly in observation

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete bounded-rate/positive-observation lemma for the RCI
retained-clock convention. It does not turn an incoming source into a
receiving source away from the diagonal and does not prove a strict
entropy estimate.

## DSS1. Conditional future-rate convergence costs no spatial modulus

Use the fresh A/B/REST convention of RSG and MPE, and retain ONE full
B clock C on a finite horizon. Let G_s contain that clock, full original
history through s, and A history through s. Let B_s be any bounded
adapted accepted A-source rate. It can depend measurably on the physical
history and a mark-dependent acceptance, but is invariant under a fresh
B/REST relabeling. For example

    B_s=(W_(s-)/2) integral a(w)g(s,Z_(s-),w)dw,
    0<=B_s<=C_B.

For fixed lag l, let the incoming terminal-rate value be

    b_(s,l)=E[B_(s+l) | G_s].                          (DSS1)

At time s, project the physical current-history measure weighted by
b_(s,l) through ANY common positive observation kernel O_(s,l,C).
Compare this with the SAME current-history measure weighted by B_s,
through the SAME kernel. Conditional expectation and Markov-kernel
contraction give the integrated total-variation bound

    integral ds E_C || O(b_(s,l) rho_s^C)-O(B_s rho_s^C) ||_TV
        <=integral ds E|B_(s+l)-B_s| =:omega_B(l).     (DSS2)

Here rho_s^C denotes the conditional current history law; projecting to
current phase can be included in O. The observation may depend on l,
the full clock, and a spatial blur tending to zero. No constant in DSS2
depends on those choices.

Extend B by zero outside its finite time horizon. Since B is a bounded
jointly measurable function on time times path probability, translation
is continuous in L1(dt dP). Therefore omega_B(l)->0 as l->0. This is an
integrated deterministic-time statement; it does not assert continuity
of the carrier indicator at actual jump times.

The same argument applies to the bounded old incoming source-rate O_s.
For the count weight W its modulus can also be bounded directly by the
finite A intensity. Conditional full-clock disintegration does not cost
an inverse clock probability: Jensen is used before averaging over C.

## DSS2. Uniform comparison of current and terminal-Doob entropy gradients

Fix h>0. At the current physical time s, write the old and recent weights
as g_0 and z_0, with

    1<=g_0<=2,  0<=z_0<=C/h.

For the terminal Doob family at t=s+l, the actual counting formulas give

    g_l=g_0+d_l,             0<=d_l<=C l,
    z_l=e^(-l/h) z_0+R_l,    0<=R_l<=C min(l/h,1).    (DSS3)

All these are weights on the SAME current history under the retained
clock. The old formula follows from the global finite A count; the
future recent remainder follows from its bounded accepted source rate.
These bounds also hold after conditioning from full history to phase.

Apply any common positive observation O to the two weighted pairs and
write (m_i,n_i)=O(g_i rho,z_i rho), r_i=n_i/m_i. Wherever m_0>0,

    m_l=(1+c)m_0,       0<=c<=C l,
    n_l=e^(-l/h)n_0+d m_0,  0<=d<=C l/h.             (DSS4)

Thus r_l=(e^(-l/h)r_0+d)/(1+c). For l<=h and h in a fixed bounded
range, elementary scalar inequalities imply

    |log(1+r_l)-log(1+r_0)|<=C(l/h+l),
    |[log(1+r_l)-r_l]-[log(1+r_0)-r_0]|
                         <=C(l/h+l)(1+r_0).         (DSS5)

The first inequality follows from the multiplicative lower bound
(1+r_l)>=[e^(-l/h)/(1+C l)](1+r_0) and the additive upper bound
1+r_l<=1+r_0+C l/h. The second also uses
|r_l-r_0|<=C(l/h+l)(1+r_0). The zero-density set contributes nothing,
since all displayed measures are dominated by the same observed rho.

For psi(r)=(1+r)log(1+r)-r, the recent gradient is log(1+r), while the
old gradient is log(1+r)-r. Thus DSS5 is precisely the gradient comparison
needed by the regularized perspective entropy. Its constants are
independent of spatial observation width and retained clock.

## DSS3. The complete incoming terminal-weight term has a diagonal limit

The terminal-weight contribution in this psi convention is

    T_l=integral { log(1+r_l) [S_l-n_l]/h
                   +[log(1+r_l)-r_l] O_l },         (DSS6)

where S_l and O_l are the observed incoming current-state projections
of the bounded rates B_(s+l) and O_(s+l). Let T_0^(O_l) denote the SAME
expression formed with the physical current weights (m_0,n_0) and the
physical incoming rates B_s,O_s, but still through the observation O_l.
Then on an interior finite time strip,

    integral |T_l-T_0^(O_l)| ds
        <=C_h [l+omega_B(l)+omega_O(l)] ->0.         (DSS7)

All expressions include expectation over the retained clock. To verify
DSS7, first replace the future projected rates by the current ones using
DSS2. Their gradient factors are bounded on r_l<=C_h by log(1+C_h)
and C_h. Next use DSS5 for the gradient changes. The current source
measures are bounded multiples of observed rho, hence of m_0; the old
gradient error integrates against m_0(1+r_0)=m_0+n_0. Finally use

    |n_l-n_0|<=C(l/h)n_0+C(l/h)m_0

for the death term. Old and recent total masses are bounded on the fixed
strip, so every constant is finite for the fixed h. This proves DSS7
uniformly over ANY chosen spatial blur, including a sequence tending
to zero before l. No rate for omega_B is required for this fixed-h limit.

The term on the right is a PHYSICAL INCOMING source term at the current
state. At the diagonal the separately exact finite-A postweight operator
must still be combined to obtain the receiving-source form. DSS7 does
not authorize replacing a future incoming rate by a receiving source
at positive lag, nor does it supply a bound uniform as h tends to zero.
It also does not subtract a second Gaussian heat loss after the RCI/RFS
cancellation. Its outcome is the exact uniform-in-observation source
passage that is needed before those remaining signed terms are assembled.
