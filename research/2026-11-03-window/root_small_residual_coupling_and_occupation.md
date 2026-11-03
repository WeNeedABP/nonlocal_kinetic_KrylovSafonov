# Direct full-stable coupling: singular endpoints and convergent occupations

Date: 3 November 2026. Author: `/root`.
Status: written auxiliary corollary and independent reconstruction of SRS;
not a resolution of the target. This uses the exact SRS construction,
`communication_small_residual_terminal_singularity.md`, frozen Git blob
`aa54c044fbf495b6b355afd07b5bd6f9cdceae55`.

## DFC1. A final layer can be prescribed arbitrarily

Fix sigma in (0,2), T>0 and eta in (0,1/4), as in SRS. Its frequency
sequence and its null set N depend on these fixed parameters, not on the
physical small-jump cutoff epsilon. SRS permits starting at ANY sufficiently
late index. Given epsilon>0 and delta in (0,T), increase that index further
until the first modulated physical time t_N satisfies T-t_N<delta.
The SRS field then has all of the following properties simultaneously:

* it is identically the full additive stable row until t_N;
* it differs from that row only for |w|<=epsilon afterward;
* its multiplier differs from one by at most eta/2; and
* its terminal position law is supported on the SAME null set N.

This is a choice of a finite starting index in the already proved induction,
not a change to the frequency sequence, tail Riesz support or original
kernel hypotheses. Starting the construction later does not remove its
infinite tail of stages before T.

## DFC2. Direct coupling to the full additive driver

For |z|<=epsilon, use SRS's odd map

    T_a(z)=sgn(z)[a^(-1)|z|^(-sigma)
                  +(1-a^(-1))epsilon^(-sigma)]^(-1/sigma).

For a in [1-eta/2,1+eta/2], the mean value theorem gives

    |T_a(z)-z| <= C_sigma |a-1| |z| <= C_sigma eta |z|.       (DFC1)

For example differentiating logarithmically gives

    partial_a log |T_a(z)|
       =(1/sigma) a^(-2)(|z|^(-sigma)-epsilon^(-sigma))
         /[a^(-1)|z|^(-sigma)+(1-a^(-1))epsilon^(-sigma)],

whose absolute value is uniformly bounded on this fixed a interval.
Together with |T_a(z)|<=C_sigma|z| this proves (DFC1), including marks
arbitrarily close to either endpoint of the truncated range.

Construct the actual law with this map on the small physical marks and
with unchanged marks outside epsilon, driven by one full stable Poisson
random measure. Construct the additive reference using the unchanged
marks of this SAME driver and the same initial phase. The stagewise
existence and identification arguments in SRS6 apply. No global derivative
bound on a is assumed at the accumulating stages.

All large jumps cancel in the difference. With canonical symmetric
compensation, the difference M=V-Vbar is a square-integrable martingale,
starts at zero, and is identically zero up to t_N. Its bracket satisfies

    E[M]_T <= C_sigma eta^2 delta epsilon^(2-sigma).         (DFC2)

This follows by integrating (DFC1)^2 against c_sigma|z|^(-1-sigma)dz
and the time interval of length at most delta. Each compensating drift
is zero by oddness; the usual localized Poisson-integral construction
justifies the difference even when neither velocity has a second moment.
The compensated difference is a single L2 martingale across the stage
accumulation, since its total bracket is finite.

Doob's inequality and X-Xbar=integral M give

    E sup_(t<=T)|V_t-Vbar_t|^2
           <= C_sigma eta^2 delta epsilon^(2-sigma),
    E sup_(t<=T)|X_t-Xbar_t|^2
           <= C_sigma eta^2 delta^3 epsilon^(2-sigma).      (DFC3)

The delta^3 bound uses M=0 before t_N; replacing it by T^2 delta is
unnecessarily weaker. The original phase may be random and need not
have any second moment; it is shared and disappears from the difference.

The additive endpoint position has an absolutely continuous law, since
its independent noise has characteristic function

    exp[-|xi|^sigma T^(1+sigma)/(1+sigma)],

up to the fixed normalization. Convolution with the initial projected law
preserves that property. SRS gives P(X_T in N)=1, whereas P(Xbar_T in N)=0.
Thus the fixed null set N witnesses terminal total variation distance one,
with TV defined as sup_A|mu(A)-nu(A)|. Arbitrarily small path error in (DFC3)
does not pay even this ONE fixed Borel terminal test.

## DFC3. The same coupling pays the full physical occupation comparison

For two PROBABILITY occupation measures on spacetime, define

    m(A)=T^(-1) E integral_0^T 1_A(t,X_t)dt,
    mbar(A)=T^(-1) E integral_0^T 1_A(t,Xbar_t)dt.

The paths coincide exactly before t_N. Therefore for every Borel A,

    |m(A)-mbar(A)| <= (T-t_N)/T < delta/T.                  (DFC4)

Consequently ||m-mbar||_TV<=delta/T. The same estimate holds for FULL
PHASE occupation, because both X and V agree before t_N. It is uniform
over ALL Borel occupation tests, not only continuous tests, and requires
no endpoint density bound. For a deterministic nonnegative time weight
w with integral w=1, the corresponding exact bound is

    ||m_w-mbar_w||_TV <= integral_(t_N)^T w(t)dt.           (DFC5)

Thus uniformly integrable time weights preserve occupation convergence
as delta tends to zero. A weight concentrating in the terminal layer
need not do so. In particular a normalized short-slab weight 1/h on
(T-h,T) has an upper bound min(1,delta/h), which need not vanish. This
explains why a macroscopic occupation conclusion and a normalized-clock
conclusion are genuinely different obligations.

DFC4 does not prove an occupation bound for arbitrary target rows.
It proves that this specific fixed-terminal singularity diagnostic is
compatible with even total-variation convergence of full physical
occupations to the additive reference.

## DFC4. Finite-variation refinement below order one

If 0<sigma<1, the difference of small-jump integrals is absolutely
summable. From (DFC1),

    E Var_[0,T](V-Vbar)
       <= C_sigma eta delta epsilon^(1-sigma).            (DFC6)

Indeed the expected sum of absolute difference marks is bounded by the
integral of C eta |z| over |z|<=epsilon and the final interval. The odd
finite first moment makes the compensation drift zero. Thus the same
terminal total-variation failure persists even when expected total
velocity variation of the perturbation vanishes. The separate occupation
conclusion DFC4 remains unchanged.

## Verification and exact limitation

Root independently derived the mark-map derivative, the martingale
bracket, the final-layer position exponent, and the occupation-TV bound.
SRS's moving truncated Fourier construction and fixed null set are used
with their exact stated scope and are separately audited. No theorem
about regularity of arbitrary target solutions follows from DFC1--6.
The next actual communication obligation concerns overlapping original
source-time/position laws under the SAME target row and original sharp
profile, not comparison to Lebesgue measure at a deterministic endpoint.
