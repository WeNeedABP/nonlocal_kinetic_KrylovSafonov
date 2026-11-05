# The remaining mixed current is a finite-scale problem on the original law

Date: 2026-10-27. Author: `/root/physical_winners`.
Status: complete auxiliary reduction; independent reconstruction requested.
It uses NBM's actual microscopic RESIDUAL-current bound. It does not replace
an actual process by a truncated or binned process, and it does not apply a
finite-rank Hölder theorem to a different law.

## FMC1. Setting and exact reduction

Let `(rho_t^alpha,F_alpha,K_res^alpha)` be actual mixed families satisfying
the NBM/MRP hypotheses on 0<=t<=T, using the standard reflected free kinetic
copy k_h. All colors lie in [0,1], and the physical residual multipliers
are even and lie in one fixed interval `[lambda_*,Lambda_*]`. Fix a finite
upper copied horizon H. Use transport X'=V, after the spatial reflection
explicitly allowed in MRP1. Let

    p=P*k_h,     m=(F P)*k_h/p,
    psi_F(o)=2F(z)m(o)-m(o)^2,

where z is the original hidden phase point in the last expression. The
physical passive current is

    T_K(t,h)=int rho_t(dz) int K_res(t,z,w)
                   E_G[psi_F(z+G+(0,w))-psi_F(z+G)]dw.

For a predictable kernel, first average its multiplier conditionally on
the actual current (t,z); this preserves the current because F is a
single-valued state color. No Markov assertion about the path law follows
from this averaging.

For every zeta>0 there are fixed numbers

    0<epsilon<H,       0<r<R<infinity,

and finitely many even mark bins E_1,...,E_N partitioning the annulus
`r<=|w|<=R`, such that the following statement holds. Let a_j(t,z) be the
nu-weighted mean of the ORIGINAL multiplier over E_j, where
`nu(dw)=|w|^(-d-sigma)dw`. Define T_bin by replacing the multiplier on each
bin by a_j and retaining only that annulus. Then

    limsup_(alpha->0) int_0^T int_0^H
       |T_K(t,h)-1_(h>=epsilon) T_bin(t,h)|dh dt<=zeta.     (FMC1.1)

The number of bins, mark cutoffs, and positive lower horizon may depend
on zeta and the structural family constants, but do not depend on alpha
or the microscopic complexity of the actual kernels.

This is a reduction of the exact CURRENT FUNCTIONAL evaluated on the
same original actual prior and posterior. T_bin is a finite testing
operator, not the generator claimed to produce rho_t. Its absence below
epsilon is intentional; the actual NBM bound pays that region.

## FMC2. Uniform positive-horizon derivative bounds

The standard stable copy has relative first and second derivatives, as
checked in ISS. Quotient differentiation with 0<=F<=1 gives

    ||grad_v m||_infinity<=C h^(-1/sigma),
    ||D_v^2m||_infinity<=C h^(-2/sigma).

The same first and second derivative bounds hold for psi_F, up to a
structural constant, uniformly in the hidden z and its label F(z).
All these bounds are prior-uniform and require no density or compact
support for rho_t.

Evenness of the physical multiplier gives the exact centered formula

    T_K=(1/2)int rho_t(dz) int k(t,z,w)nu(dw)
             E_G[psi_F(o+w)+psi_F(o-w)-2psi_F(o)],
    o=z+G,

where w denotes a vertical phase increment. Hence for h>=epsilon,

    |T_(|w|<r)|<=C Lambda_* epsilon^(-2/sigma) r^(2-sigma),
    |T_(|w|>R)|<=C Lambda_* R^(-sigma).                  (FMC2.1)

The first uses the second derivative, the second boundedness of the
posterior and color. They include the infinite small-jump activity and
all large overshoots, respectively. After integration on a physical/copy
rectangle, multiply the right sides by at most T H.

## FMC3. Finite even bins preserve the correct first-variation testing

Partition half of the compact annulus into finitely many Borel cells
of diameter at most delta, then adjoin their negatives to form even
bins E_j. Choose a representative w_j in each positive cell. The
centered second difference is even in w, so its value changes by at
most `C delta epsilon^(-1/sigma)` within either half of a bin. Define

    a_j(t,z)=nu(E_j)^(-1) int_(E_j) k(t,z,w)nu(dw).

Bins of zero nu measure may be omitted. Each coefficient is measurable,
even-bin compatible, and lies in `[lambda_*,Lambda_*]` exactly.
For each hidden z, the mean of k-a_j over E_j is zero. Subtract the
centered test value at w_j before estimating the bin error. This gives

    |T_annulus(t,h)-T_bin(t,h)|
       <=C Lambda_* delta epsilon^(-1/sigma)
                                         nu{r<=|w|<=R}.              (FMC3.1)

No continuity of k in w or in the physical state is assumed. The
cancellation is with its actual stable-weighted bin mean, not with a
point-sampled multiplier or an unweighted average.

## FMC4. Choose the parameters in the noncircular order

First use NBM5 for the ORIGINAL residual current to choose epsilon so
that its microscopic absolute contribution has limsup below zeta/3.
That theorem controls the Gaussian-channel absolute integral, hence
also the absolute value of its summed physical current used here.
Then choose r small and R large to make the two explicit errors in
FMC2.1, integrated on the finite rectangle, below zeta/3. Finally choose
delta small enough in FMC3.1 to make its integrated error below zeta/3.
There are finitely many bins for those already fixed r,R,delta.
This proves FMC1.1.

Applying the same microscopic absolute estimate to T_bin would be
invalid: its prior is still generated by the original K. No such
application occurs in the proof. Likewise, this reduction gives no
uniform approximation of projected occupation laws by the binned
process. The saved VPO/OPO/ACB obstructions to naive law replacement
remain unaffected.

## FMC5. The exact fixed-horizon effective uncolored kernel

There is a related useful identity at each fixed h>0. For the original
full multiplier k, define its observed conditional average

    a_h(t,o,w)=E[k(t,Z_t,w)|Z_t+G_h=o].

It is even in w and retains lambda<=a_h<=Lambda. Its first and second
output derivatives are structurally bounded at the copy's natural
scales: quotient differentiation applies to the bounded label k(.,w),
uniformly in w. Thus the coarse coefficients are smooth in the observed
phase variables even when the hidden multiplier is only measurable.

For the standard reflected copy with additive amplitude A, the exact
uncolored equation at FIXED h is

    partial_t p_h+v_o.grad_x p_h
       =C_(a_h-A)[p_h]+L_(S_h)p_h,                      (FMC5.1)

where S_h=A(D_(-h))_#nu is the positive oblique stable measure, and C is
the outgoing adjoint current with its stated increment-even multiplier.
To verify it, combine the actual transport with the copy transport:
`v_noise.grad_x k_h=L_(S_h)k_h-A L_0k_h`. The convolved original jump
flux is exactly `p_h a_h`; the two remaining terms give (FMC5.1).
Both displayed generators are nonnegative when A<=lambda.

The colored flux is different. With m_h=E[F|O], define

    c_h(t,o,w)=E[F k|O]-m_h(o)a_h(o,w).

It is the conditional covariance, not an optional error. The colored
outgoing jump flux is `p_h(m_h a_h+c_h)`. There are also the original
live cross/source terms. The binary or near-binary condition can make
its conditional variance small, but does not identify c_h with zero.
This is the surviving macroscopic reveal mechanism in the smoothed
formulation.

Equation FMC5.1 is an exact equation for the observed UNCOLORED law.
It is not a proof that both colored laws solve one common observed
Markov equation. Dropping c_h would remove precisely the remaining
mixed-current contribution. Neither the smoothing derivatives, whose
constants deteriorate as h decreases, nor FMC1.1 pays that covariance
by a quantity tending to zero. The reduction therefore isolates a
finite-scale actual mixed-reveal inequality as the next obligation,
without silently solving it.
