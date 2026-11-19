# A concrete small-time scale for the actual forecast overlap

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **QFM32**, version 1.
Status: proved nonoptimal quantitative companion to WFM32. It does
not provide an original-source upper bound or resolve the target.

Read the complete NDF source
`../../2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md`,
blob `0f184cb691962419934f90accfa723bed27e1a36`, especially its
ACTUAL finite-reset tube construction NDF4 and Fourier bound NDF6.
Use WFM32,
`alternative_weighted_forecast_overlap_and_source_margin.md`,
`f43407fab16c3ccc23b3dbecd9362e0802275c02`, whose full independent
audit is `6a0b6a0078e7165e1b7e81e59bf52f75cd2572a8`.

## 1. Fixed structural setup and conclusion

For concreteness fix physical focus T_*=1 and work at times
`0<T<=T0<1/4`. Both initial phase points lie in a fixed compact;
the two positive tag weights are bounded below. The two actual
conservative rows may differ, but each is a deterministic common
forecast row `q_i(t,X+(1-t)V,w)` with full stable bounds ell,U.
They include all post-source-exit continuations as in SFS32.

Put

    kappa=(1+sigma)/sigma,
    P=(d+1)kappa,
    Q=max(P,d(1+sigma)),
    psi(v)=(1+|v|^2)^(-(d+sigma)/2).                 (QFM1)

The common mass of their weighted original-position occupations
on `[T/2,T]` has the explicit lower bound

    m_psi(T)>=c T^(1+d kappa)
             exp[-C T^(-Q)(1+log(1/T))].             (QFM2)

Constants depend only on the fixed structural setup. This is a
sufficient lower bound obtained from the audited NDF construction,
not an optimal asymptotic formula for the actual overlap.

## 2. A positive patch for the first weighted density

At any observation time t<=T0, the physical upper-row maximum
estimate gives probability at least one half that velocity has
stayed within one of its compact initial velocity. Decrease the
structural T0 if needed. On that event the position lies in one
fixed ball and psi(V_t) has a fixed positive lower bound.
Consequently the first weighted spatial density f_0(t,.) has at
least one fixed positive amount of mass in that ball.

WFM's measure-valued Fourier inversion and the exact forecast
chart give uniformly

    ||grad_x f_i(t,.)||_infinity<=C t^(-P),
    ||f_i(t,.)||_infinity<=C t^(-d kappa).           (QFM3)

The physical/forecast chart factors stay between fixed constants
because t<=T0. By averaging over the fixed position ball there is
a point x_t in a fixed larger compact at which f_0(t,x_t)>=c_0>0.
The first bound in QFM3 gives

    f_0(t,x)>=c_0/2 on B_(r_t)(x_t),
    r_t=c_1 t^P,                                   (QFM4)

for a sufficiently small fixed c_1.

## 3. Actual tube probability for reaching the same patch

In the chart `A=X/(1-t), Y=X+(1-t)V`, the elapsed kinetic clock
is `l=t/(1-t)`, comparable to t, and `dA/dr=Y`. The transformed
row is independent of A and has fixed structural ellipticity on
this whole small interval. Starting from any phase point in the
initial compact, choose a piecewise linear center path gamma for Y
with the following properties:

- it starts at the actual initial Y;
- its integral equals `x_t/(1-t)-A_0`;
- it ends at the bounded value x_t, making the target final
  original velocity zero;
- its amplitude is at most C/t and its Lipschitz constant at
  most C/t^2.

Such a path is obtained by taking the linear interpolation between
the prescribed bounded endpoints and adding a triangular tent
whose integral is the required remaining bounded vector. The
tent has height O(1/t) and slopes O(1/t^2).

Choose a tube radius

    eta_t=c_2 r_t/t=c_3 t^(P-1).                    (QFM5)

If Y stays within eta_t of gamma, its integral error is at most
`l eta_t`, so original X_t belongs to `B_(r_t/2)(x_t)` after
choosing c_2 small. Its terminal Y and X are bounded; hence its
terminal original velocity is bounded and psi(V_t)>=c>0.

NDF4 divides this actual tube event into N equal clock blocks.
Its conditions are satisfied with

    N=ceil(C max(l Lip(gamma)/eta_t,
                         l eta_t^(-sigma),1)).       (QFM6)

The two nonconstant terms have orders

    l Lip(gamma)/eta_t <=C t^(-P),
    l eta_t^(-sigma)<=C t^(-d(1+sigma)),

because `sigma(P-1)=d(1+sigma)+1`. Therefore
`N<=C t^(-Q)`. The genuine finite reset rate in each block is
`c ell_* eta_t^(-sigma)`, and the block length is l/N. The actual
compensation/survival construction gives per-block probability at
least

    c eta_t^(-sigma) l/N
                         >=c' t^(Q-d(1+sigma)).       (QFM7)

Its upper admissible size is ensured by the large fixed constant
in QFM6. Multiplying the N genuine block probabilities yields

    P(tube event)>=exp[-C t^(-Q)(1+log(1/t))].       (QFM8)

This uses NDF's real reset and small-fluctuation events; no
conditioned process with an unrecorded drift is substituted.
It is valid for every sigma in `(0,2)`, including finite-variation
velocity paths. The positive terminal psi lower bound converts
QFM8 to the same lower bound for the second weighted density's
mass in `B_(r_t)(x_t)`.

## 4. From a patch probability to overlap

On the ball from QFM4, the first density is at least c_0/2 and
the second is at most `M_t=C t^(-d kappa)`. Enlarge C so that
M_t>=c_0/2. Pointwise on that ball,

    min(f_0,f_1)>=(c_0/(2M_t)) f_1.

Thus their common spatial mass at time t is at least

    c t^(d kappa) exp[-C t^(-Q)(1+log(1/t))].        (QFM9)

The argument is uniform over all t in `[T/2,T]`; integrating
and adjusting constants proves QFM2. Separate rows cause no
problem: only their individual common-forecast NDF bounds were
used, with the same structural constants.

## 5. Exact implication for a proposed short-time source estimate

WFM's receiving comparison has a fixed ball constant C_B' and
requires a source loss below

    eta_h m_psi(T)/(C_B'+T)

after the honest source-box loss. QFM2 supplies one explicit
positive lower scale for this margin. For every fixed T it is
enough that the genuine native source debt tends to zero with
alpha, however small this margin is.

By contrast, a bare uniform estimate `D(T)<=C T^p` with a fixed
p>0 does not close the argument using THIS guaranteed overlap
scale: that polynomial is larger than the displayed exponential
scale as T tends to zero. This is not an upper bound on the
actual overlap, so it does not prove that a better communication
argument could never make such a source estimate sufficient.

The remaining task is still an actual original-source estimate
with a native smallness gain at a fixed horizon, or a sharper
quantitative communication/source comparison. Neither continuity
at birth nor optional time selection alone provides it.
